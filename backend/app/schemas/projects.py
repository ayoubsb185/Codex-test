from datetime import datetime
from pydantic import BaseModel, ConfigDict


class ProjectCreate(BaseModel):
    niche_name: str
    description: str | None = None
    seed_keywords: str | None = None


class SourceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    url: str
    source_type: str
    title: str | None
    raw_text: str | None
    extracted_data_json: dict | None
    relevance_score: float
    created_at: datetime


class SignalOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    proven_demand: int
    purchase_intent: int
    social_media_potential: int
    digital_product_fit: int
    evergreen_potential: int
    product_expansion: int
    competition_gap: int
    ease_of_entry: int
    ai_advantage: int
    confidence_score: int
    explanation_json: dict | None


class ReportOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    opportunity_score: int
    confidence_score: int
    report_markdown: str
    created_at: datetime


class ProjectOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    niche_name: str
    description: str | None
    seed_keywords: str | None
    status: str
    created_at: datetime
    updated_at: datetime
    sources: list[SourceOut] = []
    signal: SignalOut | None = None
    reports: list[ReportOut] = []
