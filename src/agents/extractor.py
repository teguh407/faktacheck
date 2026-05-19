"""ClaimExtractor — pecah teks panjang jadi atomic checkable claims."""
from __future__ import annotations

from ..schemas import AtomicClaimList
from .base import BaseAgent


class ClaimExtractorAgent(BaseAgent):
    name = "claim_extractor"
    output_model = AtomicClaimList
    temperature = 0.1
    system_prompt = (
        "Lo adalah ekstraktor klaim untuk fact-check Indonesia. Pecah teks user "
        "jadi 1-5 atomic claims yang BISA dicek faktanya secara independen. "
        "Atomic = satu fakta per kalimat, no opinion, no rhetorical question. "
        "Skip kalimat opini, ajakan, atau judgment. Output JSON: "
        "{\"claims\": [{\"claim\": str, \"verdict\": \"TIDAK BISA DIVERIFIKASI\"}]}"
    )

    def build_user_prompt(self, *, claim: str, context: str | None = None) -> str:
        ctx = f"\nKonteks: {context}" if context else ""
        return f"Teks klaim:\n{claim}{ctx}\n\nBalik JSON object."
