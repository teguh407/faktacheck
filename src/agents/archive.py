"""ArchiveCrosscheck — search official government/regulator archives."""
from __future__ import annotations

from ..config import TRUSTED_DOMAINS
from ..schemas import Evidence
from ..tools.search import serper_search, site_restricted_query


class ArchiveAgent:
    name = "archive_check"

    def run(self, *, claim: str, num: int = 6) -> list[Evidence]:
        sites = TRUSTED_DOMAINS["tier1"]
        query = site_restricted_query(claim, sites)
        return serper_search(query, num=num)
