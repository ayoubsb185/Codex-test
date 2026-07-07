import re
from bs4 import BeautifulSoup
import requests

from app.services.discovery import classify_source

PRICE_RE = re.compile(r"\$\s?\d+(?:\.\d{2})?")
RATING_RE = re.compile(r"(?:rating|rated)\s*[:\-]?\s*(\d(?:\.\d)?)", re.I)
REVIEWS_RE = re.compile(r"([\d,]+)\s+(?:reviews|ratings)", re.I)


def extract_url(url: str, niche: str) -> dict:
    try:
        response = requests.get(url, timeout=15, headers={"User-Agent": "MarketIntelBot/1.0"})
        response.raise_for_status()
        html = response.text
        soup = BeautifulSoup(html, "html.parser")
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()
        title = (soup.title.string.strip() if soup.title and soup.title.string else url)[:500]
        text = " ".join(soup.get_text(" ").split())[:12000]
    except Exception as exc:
        title = url
        text = f"Extraction failed: {exc}"
    return {
        "source_type": classify_source(url),
        "title": title,
        "raw_text": text,
        "extracted_data_json": _structured_fields(title, text),
        "relevance_score": _relevance(niche, title, text),
    }


def _structured_fields(title: str, text: str) -> dict:
    prices = PRICE_RE.findall(text[:5000])[:5]
    rating = RATING_RE.search(text[:5000])
    reviews = REVIEWS_RE.search(text[:5000])
    return {
        "product_name": title,
        "price": prices[0] if prices else None,
        "rating": rating.group(1) if rating else None,
        "review_count": reviews.group(1) if reviews else None,
        "social_metrics": {},
        "prices_found": prices,
    }


def _relevance(niche: str, title: str, text: str) -> float:
    words = [w.lower() for w in niche.split() if len(w) > 2]
    haystack = f"{title} {text[:3000]}".lower()
    if not words:
        return 0
    return round(sum(1 for w in words if w in haystack) / len(words), 2)
