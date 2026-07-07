from urllib.parse import urlparse
import requests

from app.core.config import settings

QUERY_SUFFIXES = [
    "digital product", "planner", "printable", "template", "workbook", "checklist",
    "guide", "Etsy", "Gumroad", "Reddit", "TikTok", "YouTube",
]


def build_queries(niche: str, seed_keywords: str | None = None) -> list[str]:
    seeds = [s.strip() for s in (seed_keywords or "").split(",") if s.strip()]
    return [f'"{niche}" {suffix}' for suffix in QUERY_SUFFIXES] + [f'"{niche}" {seed}' for seed in seeds]


def classify_source(url: str) -> str:
    host = urlparse(url).netloc.lower()
    if any(x in host for x in ["etsy", "gumroad", "amazon", "shopify", "creativefabrica"]):
        return "marketplace"
    if any(x in host for x in ["reddit", "quora", "forum"]):
        return "community"
    if any(x in host for x in ["youtube", "tiktok", "instagram", "pinterest", "facebook"]):
        return "social"
    if any(x in host for x in ["trustpilot", "g2", "reviews"]):
        return "review"
    if any(x in host for x in ["blog", "medium", "substack"]):
        return "blog"
    return "competitor" if host else "unknown"


def discover_urls(niche: str, seed_keywords: str | None = None, limit: int = 30) -> list[dict]:
    urls: dict[str, dict] = {}
    for query in build_queries(niche, seed_keywords):
        for result in _search(query)[:10]:
            url = result.get("link") or result.get("url")
            if url and url not in urls:
                urls[url] = {"url": url, "title": result.get("title"), "source_type": classify_source(url)}
            if len(urls) >= limit:
                return list(urls.values())
    return list(urls.values()) or _fallback_urls(niche)


def _search(query: str) -> list[dict]:
    if settings.serpapi_api_key:
        response = requests.get("https://serpapi.com/search.json", params={"q": query, "api_key": settings.serpapi_api_key}, timeout=15)
        response.raise_for_status()
        return response.json().get("organic_results", [])
    if settings.google_api_key and settings.google_cse_id:
        response = requests.get("https://www.googleapis.com/customsearch/v1", params={"q": query, "key": settings.google_api_key, "cx": settings.google_cse_id}, timeout=15)
        response.raise_for_status()
        return response.json().get("items", [])
    return []


def _fallback_urls(niche: str) -> list[dict]:
    slug = niche.replace(" ", "+")
    domains = ["etsy.com/search?q=", "reddit.com/search/?q=", "youtube.com/results?search_query=", "gumroad.com/discover?query="]
    return [{"url": f"https://www.{domain}{slug}", "title": f"{niche} research seed", "source_type": classify_source(f"https://www.{domain}{slug}")} for domain in domains]
