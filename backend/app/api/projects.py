from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, selectinload

from app.core.database import get_db
from app.models import Project, Report, Signal, Source
from app.schemas.projects import ProjectCreate, ProjectOut
from app.services.discovery import discover_urls
from app.services.extraction import extract_url
from app.services.ai import extract_signals, generate_ai_report
from app.services.scoring import calculate_opportunity

router = APIRouter(prefix="/projects", tags=["projects"])


def _project(db: Session, project_id: int) -> Project:
    project = db.query(Project).options(selectinload(Project.sources), selectinload(Project.signal), selectinload(Project.reports)).get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.post("", response_model=ProjectOut)
def create_project(payload: ProjectCreate, db: Session = Depends(get_db)):
    project = Project(**payload.model_dump(), status="created")
    db.add(project)
    db.commit()
    return _project(db, project.id)


@router.get("", response_model=list[ProjectOut])
def list_projects(db: Session = Depends(get_db)):
    return db.query(Project).options(selectinload(Project.sources), selectinload(Project.signal), selectinload(Project.reports)).order_by(Project.created_at.desc()).all()


@router.get("/{project_id}", response_model=ProjectOut)
def get_project(project_id: int, db: Session = Depends(get_db)):
    return _project(db, project_id)


@router.post("/{project_id}/discover", response_model=ProjectOut)
def discover(project_id: int, db: Session = Depends(get_db)):
    project = _project(db, project_id)
    existing = {s.url for s in project.sources}
    for item in discover_urls(project.niche_name, project.seed_keywords):
        if item["url"] not in existing:
            db.add(Source(project_id=project.id, **item))
    project.status = "discovered"
    db.commit()
    return _project(db, project.id)


@router.post("/{project_id}/extract", response_model=ProjectOut)
def extract(project_id: int, db: Session = Depends(get_db)):
    project = _project(db, project_id)
    for source in project.sources:
        data = extract_url(source.url, project.niche_name)
        for key, value in data.items():
            setattr(source, key, value)
    project.status = "extracted"
    db.commit()
    return _project(db, project.id)


@router.post("/{project_id}/score", response_model=ProjectOut)
def score(project_id: int, db: Session = Depends(get_db)):
    project = _project(db, project_id)
    scores = extract_signals(project, project.sources)
    if project.signal:
        for key, value in scores.items():
            setattr(project.signal, key, value)
    else:
        db.add(Signal(project_id=project.id, **scores))
    project.status = "scored"
    db.commit()
    return _project(db, project.id)


@router.post("/{project_id}/report", response_model=ProjectOut)
def report(project_id: int, db: Session = Depends(get_db)):
    project = _project(db, project_id)
    if not project.signal:
        raise HTTPException(status_code=400, detail="Score project before generating a report")
    markdown = generate_ai_report(project, project.sources, project.signal)
    db.add(Report(project_id=project.id, opportunity_score=calculate_opportunity(project.signal), confidence_score=project.signal.confidence_score, report_markdown=markdown))
    project.status = "reported"
    db.commit()
    return _project(db, project.id)


@router.post("/{project_id}/run-full-research", response_model=ProjectOut)
def run_full_research(project_id: int, db: Session = Depends(get_db)):
    discover(project_id, db)
    extract(project_id, db)
    score(project_id, db)
    return report(project_id, db)
