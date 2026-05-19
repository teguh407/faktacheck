"""Smoke test — schemas + reporter render."""
from __future__ import annotations

from src.agents.reporter import render_markdown
from src.schemas import (
    AtomicClaim,
    Evidence,
    FactCheckReport,
    FactCheckRequest,
    VerificationResult,
)


def test_request_schema() -> None:
    req = FactCheckRequest(claim="BBM naik")
    assert req.claim == "BBM naik"
    assert req.context is None


def test_render_markdown_with_citations() -> None:
    ev = [
        Evidence(id=1, source="kominfo.go.id", url="https://k", title="Rilis", snippet="...", tier=1),
        Evidence(id=2, source="tempo.co", url="https://t", title="Berita", snippet="...", tier=2),
    ]
    verdict = VerificationResult(
        label="SALAH", confidence=0.9, reasoning="Tidak ada rilis resmi.", cited_evidence_ids=[1]
    )
    md = render_markdown(
        claim="BBM naik 50% besok",
        atomic=[AtomicClaim(claim="BBM naik 50%", verdict="SALAH")],
        evidence=ev,
        verdict=verdict,
    )
    assert "❌ SALAH" in md
    assert "[1] ⭐" in md
    assert "kominfo.go.id" in md


def test_report_roundtrip() -> None:
    report = FactCheckReport(
        claim="X",
        label="BENAR",
        confidence=0.7,
        atomic_claims=[],
        evidence=[],
        reasoning="r",
        markdown="m",
    )
    again = FactCheckReport.model_validate(report.model_dump())
    assert again.label == "BENAR"
