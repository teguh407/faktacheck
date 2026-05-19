"""Reporter — render the final markdown report with inline citations."""
from __future__ import annotations

from ..schemas import AtomicClaim, Evidence, FactCheckReport, VerificationResult


def _badge(label: str) -> str:
    palette = {
        "BENAR": "✅",
        "SETENGAH BENAR": "🟡",
        "SALAH": "❌",
        "MENYESATKAN": "⚠️",
        "TIDAK BISA DIVERIFIKASI": "❓",
    }
    return f"{palette.get(label, '❓')} {label}"


def render_markdown(
    *,
    claim: str,
    atomic: list[AtomicClaim],
    evidence: list[Evidence],
    verdict: VerificationResult,
) -> str:
    cited = set(verdict.cited_evidence_ids)
    lines: list[str] = []
    lines.append(f"# 🔍 FaktaCheck — Laporan\n")
    lines.append(f"**Klaim:** {claim}\n")
    lines.append(f"**Verdict:** {_badge(verdict.label)}  ·  confidence `{verdict.confidence:.2f}`\n")
    lines.append("\n## Reasoning\n")
    lines.append(verdict.reasoning + "\n")

    if atomic:
        lines.append("\n## Atomic claims\n")
        for ac in atomic:
            lines.append(f"- {ac.claim}")
        lines.append("")

    if evidence:
        lines.append("\n## Evidence\n")
        for e in evidence:
            star = " ⭐" if e.id in cited else ""
            lines.append(f"[{e.id}]{star} **{e.source}** (tier{e.tier}) — [{e.title}]({e.url})")
            if e.snippet:
                snippet = e.snippet.replace("\n", " ")
                lines.append(f"    > {snippet[:240]}")
        lines.append("")
    return "\n".join(lines)


def build_report(
    *,
    claim: str,
    atomic: list[AtomicClaim],
    evidence: list[Evidence],
    verdict: VerificationResult,
) -> FactCheckReport:
    md = render_markdown(claim=claim, atomic=atomic, evidence=evidence, verdict=verdict)
    return FactCheckReport(
        claim=claim,
        label=verdict.label,
        confidence=verdict.confidence,
        atomic_claims=atomic,
        evidence=evidence,
        reasoning=verdict.reasoning,
        markdown=md,
    )
