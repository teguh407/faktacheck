"""Runtime configuration loaded from environment."""
from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    mimo_api_key: str = os.getenv("MIMO_API_KEY", "")
    mimo_base_url: str = os.getenv("MIMO_BASE_URL", "https://platform.xiaomimimo.com/v1")
    mimo_model: str = os.getenv("MIMO_MODEL", "mimo-7b-instruct")
    serper_api_key: str = os.getenv("SERPER_API_KEY", "")
    serper_base_url: str = os.getenv("SERPER_BASE_URL", "https://google.serper.dev")
    max_parallel: int = int(os.getenv("FAKTACHECK_MAX_PARALLEL", "4"))


settings = Settings()


# Trusted Indonesian source allow-list — used to weight evidence
TRUSTED_DOMAINS = {
    "tier1": [
        "kominfo.go.id",
        "bps.go.id",
        "presidenri.go.id",
        "kemenkeu.go.id",
        "esdm.go.id",
        "kemkes.go.id",
        "kpu.go.id",
        "ojk.go.id",
    ],
    "tier2": [
        "tempo.co",
        "kompas.com",
        "antaranews.com",
        "cnnindonesia.com",
        "detik.com",
        "tirto.id",
        "katadata.co.id",
    ],
    "tier3_factcheck": [
        "cekfakta.com",
        "turnbackhoax.id",
        "mafindo.or.id",
    ],
}
