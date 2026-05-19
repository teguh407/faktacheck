"""Pydantic message contracts shared between agents."""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

Verdict = Literal[
    "BENAR",
    "SETENGAH BENAR",
    "SALAH",
    "MENYESATKAN",
    "TIDAK BISA DIVERIFIKASI",
]


class FactCheckRequest(BaseModel):
    claim: str = Field(..., description="Klaim yang mau dicek")
    context: str | None = Field(None, description="Konteks tambahan optional")


class AtomicClaim(BaseModel):
    claim: str
    verdict: Verdict | Literal["TIDAK ADA SUMBER"] = "TIDAK BISA DIVERIFIKASI"


class AtomicClaimList(BaseModel):
    claims: list[AtomicClaim]


class Evidence(BaseModel):
    id: int
    source: str
    url: str
    title: str
    snippet: str
    tier: int = 3  # 1 = official, 2 = mainstream news, 3 = factcheck/other


class EvidencePool(BaseModel):
    items: list[Evidence]


class VerificationResult(BaseModel):
    label: Verdict
    confidence: float = Field(ge=0, le=1)
    reasoning: str
    cited_evidence_ids: list[int] = []


class FactCheckReport(BaseModel):
    claim: str
    label: Verdict
    confidence: float
    atomic_claims: list[AtomicClaim]
    evidence: list[Evidence]
    reasoning: str
    markdown: str
