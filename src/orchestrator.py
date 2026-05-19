"""Orchestrator — wires the 5-stage pipeline."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor

from .agents.archive import ArchiveAgent
from .agents.extractor import ClaimExtractorAgent
from .agents.reporter import build_report
from .agents.scout import NewsScout
from .agents.verifier import VerifierAgent
from .config import settings
from .schemas import Evidence, FactCheckReport, FactCheckRequest


def _renumber(items: list[Evidence]) -> list[Evidence]:
    return [Evidence(**{**e.model_dump(), "id": i}) for i, e in enumerate(items, start=1)]


def run_pipeline(req: FactCheckRequest) -> FactCheckReport:
    extractor = ClaimExtractorAgent()
    scout = NewsScout()
    archive = ArchiveAgent()
    verifier = VerifierAgent()

    atomic_bundle = extractor.run(claim=req.claim, context=req.context)

    with ThreadPoolExecutor(max_workers=settings.max_parallel) as pool:
        f_news = pool.submit(scout.run, claim=req.claim)
        f_arch = pool.submit(archive.run, claim=req.claim)
        news_evidence = f_news.result()
        archive_evidence = f_arch.result()

    pool_items = _renumber(archive_evidence + news_evidence)
    verdict = verifier.run(claim=req.claim, evidence=pool_items)

    return build_report(
        claim=req.claim,
        atomic=atomic_bundle.claims,
        evidence=pool_items,
        verdict=verdict,
    )
