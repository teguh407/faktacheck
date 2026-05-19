"""FastAPI surface: POST /verify with claim → fact-check report."""
from __future__ import annotations

from fastapi import FastAPI

from .orchestrator import run_pipeline
from .schemas import FactCheckRequest, FactCheckReport

app = FastAPI(title="FaktaCheck API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/verify", response_model=FactCheckReport)
def verify(req: FactCheckRequest) -> FactCheckReport:
    return run_pipeline(req)
