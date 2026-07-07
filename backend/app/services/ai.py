import json
from openai import OpenAI

from app.core.config import settings
from app.services.scoring import heuristic_signal
from app.services.reporting import generate_report as heuristic_report

SIGNAL_KEYS = [
    "proven_demand", "purchase_intent", "social_media_potential", "digital_product_fit",
    "evergreen_potential", "product_expansion", "competition_gap", "ease_of_entry",
    "ai_advantage", "confidence_score",
]


def extract_signals(project, sources) -> dict:
    fallback = heuristic_signal(project, sources)
    if not settings.openai_api_key:
        return fallback
    client = OpenAI(api_key=settings.openai_api_key)
    evidence = _evidence(project, sources)
    prompt = f"""Score this digital product niche opportunity for a beginner using faceless social media.
Return strict JSON with integer 0-100 keys {SIGNAL_KEYS} and explanation_json.
Do not reward popularity alone; penalize extreme saturation and require traceable buyer evidence.
Niche: {project.niche_name}
Evidence:\n{evidence}"""
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"},
            temperature=0.2,
        )
        data = json.loads(response.choices[0].message.content or "{}")
        return {**fallback, **{key: int(data.get(key, fallback[key])) for key in SIGNAL_KEYS}, "explanation_json": data.get("explanation_json", fallback["explanation_json"])}
    except Exception:
        return fallback


def generate_ai_report(project, sources, signal) -> str:
    fallback = heuristic_report(project, sources, signal)
    if not settings.openai_api_key:
        return fallback
    client = OpenAI(api_key=settings.openai_api_key)
    prompt = f"""Create a concise evidence-based market intelligence report in Markdown.
Sections: Executive summary, Evidence found, Competitor/product examples, Audience pain points, Product ideas, Content opportunities, Risks, Score breakdown, Confidence level, Final recommendation.
Every conclusion should refer to source URLs from the evidence.
Niche: {project.niche_name}
Scores: {signal.__dict__}
Evidence:\n{_evidence(project, sources)}"""
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
        )
        return response.choices[0].message.content or fallback
    except Exception:
        return fallback


def _evidence(project, sources) -> str:
    lines = []
    for source in sources[:25]:
        lines.append(f"URL: {source.url}\nType: {source.source_type}\nTitle: {source.title}\nData: {source.extracted_data_json}\nText: {(source.raw_text or '')[:900]}")
    return "\n\n".join(lines)
