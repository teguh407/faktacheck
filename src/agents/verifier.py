"""Verifier — compare claim vs evidence pool, emit label + confidence."""
from __future__ import annotations

from ..schemas import Evidence, VerificationResult
from .base import BaseAgent


class VerifierAgent(BaseAgent):
    name = "verifier"
    output_model = VerificationResult
    temperature = 0.1
    system_prompt = (
        "Lo adalah verifikator fakta bahasa Indonesia. Berdasarkan klaim + "
        "evidence (potongan dari sumber tepercaya), tentuin label: "
        "BENAR / SETENGAH BENAR / SALAH / MENYESATKAN / TIDAK BISA DIVERIFIKASI. "
        "ATURAN: (1) Kalau evidence kosong atau lemah, label TIDAK BISA "
        "DIVERIFIKASI. (2) Bobot tier1 (sumber resmi pemerintah) > tier2 "
        "(media mainstream) > tier3 (factcheck portal). (3) JANGAN reasoning "
        "berdasarkan asumsi pribadi — hanya dari evidence. (4) Kasih confidence "
        "0-1 yang reflect kekuatan evidence. (5) cited_evidence_ids hanya yang "
        "BENAR-BENAR mendukung kesimpulan. Output JSON: "
        "{\"label\": str, \"confidence\": float, \"reasoning\": str, "
        "\"cited_evidence_ids\": [int]}"
    )

    def build_user_prompt(self, *, claim: str, evidence: list[Evidence]) -> str:
        ev_lines = "\n".join(
            f"[{e.id}] (tier{e.tier}) {e.source} — {e.title}\n    {e.snippet[:300]}\n    {e.url}"
            for e in evidence
        ) or "(kosong)"
        return (
            f"Klaim:\n{claim}\n\nEvidence:\n{ev_lines}\n\n"
            "Balik JSON object dengan reasoning bahasa Indonesia casual 2-4 kalimat."
        )
