"""NewsScout — search mainstream Indonesian news."""
from __future__ import annotations

from ..config import TRUSTED_DOMAINS
from ..schemas import Evidence
from ..tools.search import serper_search, site_restricted_query


class NewsScout:
    name = "news_scout"

    def run(self, *, claim: str, num: int = 8) -> list[Evidence]:
        sites = TRUSTED_DOMAINS["tier2"] + TRUSTED_DOMAINS["tier3_factcheck"]
        query = site_restricted_query(claim, sites)
        return serper_search(query, num=num)
