"""Search backends — Serper.dev (Google) + light HTML scrape fallback."""
from __future__ import annotations

import httpx

from ..config import TRUSTED_DOMAINS, settings
from ..schemas import Evidence


def _classify_tier(url: str) -> int:
    for tier_name, domains in TRUSTED_DOMAINS.items():
        if any(d in url for d in domains):
            if "tier1" in tier_name:
                return 1
            if "tier2" in tier_name:
                return 2
            if "tier3" in tier_name:
                return 3
    return 4


def serper_search(query: str, *, gl: str = "id", hl: str = "id", num: int = 10) -> list[Evidence]:
    """Run a Google search via Serper.dev. Returns list of Evidence."""
    if not settings.serper_api_key:
        return []
    url = f"{settings.serper_base_url}/search"
    headers = {"X-API-KEY": settings.serper_api_key, "Content-Type": "application/json"}
    payload = {"q": query, "gl": gl, "hl": hl, "num": num}
    try:
        with httpx.Client(timeout=15.0) as client:
            resp = client.post(url, headers=headers, json=payload)
            resp.raise_for_status()
            data = resp.json()
    except (httpx.HTTPError, ValueError):
        return []

    out: list[Evidence] = []
    for idx, hit in enumerate(data.get("organic", []), start=1):
        u = hit.get("link", "")
        out.append(
            Evidence(
                id=idx,
                source=hit.get("source") or u.split("/")[2] if "://" in u else u,
                url=u,
                title=hit.get("title", ""),
                snippet=hit.get("snippet", ""),
                tier=_classify_tier(u),
            )
        )
    return out


def site_restricted_query(query: str, sites: list[str]) -> str:
    sites_q = " OR ".join(f"site:{s}" for s in sites)
    return f"{query} ({sites_q})"
