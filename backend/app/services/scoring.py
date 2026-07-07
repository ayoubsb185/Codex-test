WEIGHTS = {
    "proven_demand": 0.20,
    "purchase_intent": 0.15,
    "social_media_potential": 0.15,
    "digital_product_fit": 0.15,
    "evergreen_potential": 0.10,
    "product_expansion": 0.10,
    "competition_gap": 0.10,
    "ease_of_entry": 0.05,
}


def calculate_opportunity(signal) -> int:
    return round(sum(getattr(signal, key) * weight for key, weight in WEIGHTS.items()))


def heuristic_signal(project, sources):
    usable = [s for s in sources if s.raw_text and not s.raw_text.startswith("Extraction failed")]
    types = {s.source_type for s in sources}
    text = " ".join((s.raw_text or "")[:2000].lower() for s in usable)
    marketplace = sum(1 for s in sources if s.source_type == "marketplace")
    social = sum(1 for s in sources if s.source_type == "social")
    community = sum(1 for s in sources if s.source_type == "community")
    prices = sum(1 for s in sources if (s.extracted_data_json or {}).get("price"))
    saturation = text.count("best seller") + text.count("sponsored") + max(0, marketplace - 8)

    scores = {
        "proven_demand": clamp(35 + marketplace * 7 + prices * 8 + community * 4),
        "purchase_intent": clamp(30 + prices * 12 + marketplace * 6),
        "social_media_potential": clamp(35 + social * 10 + community * 5 + keyword_hits(text, ["tiktok", "youtube", "pinterest", "viral"])),
        "digital_product_fit": clamp(55 + keyword_hits(text, ["planner", "template", "printable", "workbook", "checklist", "ebook", "guide"]) * 5),
        "evergreen_potential": clamp(45 + keyword_hits(text, ["routine", "wedding", "training", "study", "adhd", "travel", "habit"]) * 4),
        "product_expansion": clamp(40 + keyword_hits(text, ["bundle", "kit", "pack", "journal", "tracker", "worksheet"]) * 6),
        "competition_gap": clamp(70 - saturation * 7 + keyword_hits(text, ["missing", "wish", "hard to find", "overwhelmed"]) * 5),
        "ease_of_entry": clamp(65 - max(0, marketplace - 10) * 4),
        "ai_advantage": clamp(55 + keyword_hits(text, ["personalized", "custom", "prompts", "plan", "ideas"]) * 4),
    }
    scores["confidence_score"] = clamp(20 + len(sources) * 2 + len(usable) * 2 + len(types) * 8)
    scores["explanation_json"] = {
        "method": "heuristic_v1",
        "source_count": len(sources),
        "usable_source_count": len(usable),
        "source_types": sorted(types),
        "note": "Scores reward buyer evidence, pain/desire, product fit, content potential, and penalize saturation.",
    }
    return scores


def keyword_hits(text: str, keywords: list[str]) -> int:
    return sum(1 for keyword in keywords if keyword in text)


def clamp(value: int) -> int:
    return max(0, min(100, int(value)))
