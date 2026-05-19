<div align="center">

# 🔍 FaktaCheck

**Pipeline cek fakta bahasa Indonesia: claim → search berita ID + arsip Kominfo → verifikasi → laporan dengan sitasi.**

Powered by **Xiaomi MiMo** · Built with **Hermes Agent** patterns

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![MiMo](https://img.shields.io/badge/Powered%20by-Xiaomi%20MiMo-FF6900)](https://platform.xiaomimimo.com)
[![Multi-Agent](https://img.shields.io/badge/Architecture-Multi--Agent-purple)]()
[![Bahasa Indonesia](https://img.shields.io/badge/Built%20for-Indonesia-red)]()

🌐 **Live demo:** [teguh407.github.io/faktacheck](https://teguh407.github.io/faktacheck/)

</div>

---

## Kenapa FaktaCheck?

Hoax di Indonesia menyebar lebih cepet daripada faktanya. Tools fact-check kebanyakan: (a) berbahasa Inggris, (b) cuma kasih label benar/salah tanpa sumber, (c) nggak ngerti konteks lokal kayak rilis Kominfo, BPS, atau Mafindo.

**FaktaCheck** lima agent paralel:

> **Extract claim → Search ID news → Cross-check arsip → Verify → Report**

Lo input klaim. Output: PDF/JSON laporan dengan label (BENAR / SALAH / SETENGAH BENAR / TIDAK BISA DIVERIFIKASI), confidence score, dan sumber per kalimat.

---

## ✨ Fitur

- 🎯 **ClaimExtractor** — pecah teks panjang/screenshot caption jadi atomic claims yang bisa dicek
- 🔎 **NewsScout** — search Tempo, Kompas, Antara, Detik, CNN ID + Mafindo + cekfakta.com
- 📚 **ArchiveCrosscheck** — cek arsip Kominfo, BPS, situs resmi pemerintah lewat keyword
- 🧠 **Verifier** — MiMo reasoning: bandingin claim vs evidence, kasih label + reasoning
- 📝 **Reporter** — generate laporan markdown/PDF dengan inline citation [1][2]
- 🔌 **MiMo-native** — Xiaomi MiMo sebagai reasoning engine
- 🤖 **CLI + FastAPI + Telegram bot ready**

---

## 🏗️ Arsitektur

```
                    ┌──────────────────────────┐
                    │  CLAIM INPUT             │
                    │  "BBM naik 50% besok"    │
                    └────────────┬─────────────┘
                                 │
                                 ▼
                    ┌──────────────────────────┐
                    │ 🎯 ClaimExtractor        │  pecah jadi
                    │   (atomic facts)         │  atomic claims
                    └────────────┬─────────────┘
                                 │
                ┌────────────────┼────────────────┐
                ▼                ▼                ▼
      ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
      │ 🔎 NewsScout    │ │ 📚 ArchiveCheck │ │ 🌐 WebSearch    │
      │ Tempo/Kompas    │ │ Kominfo/BPS     │ │ generic recall  │
      └────────┬────────┘ └────────┬────────┘ └────────┬────────┘
               └──────────────────┼─────────────────────┘
                                  ▼
                    ┌──────────────────────────┐
                    │ 🧠 Verifier (MiMo)       │  evidence → label
                    │  +confidence +reasoning  │
                    └────────────┬─────────────┘
                                 ▼
                    ┌──────────────────────────┐
                    │ 📝 Reporter              │  PDF/JSON
                    │  inline citations [1][2] │
                    └──────────────────────────┘
```

Tiap agent stateless. NewsScout, ArchiveCheck, WebSearch fan-out paralel — output di-merge sebagai evidence pool sebelum Verifier.

---

## 🚀 Quickstart

```bash
git clone https://github.com/teguh407/faktacheck.git
cd faktacheck
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # paste MIMO_API_KEY + SERPER_API_KEY
```

**CLI:**

```bash
python -m src.main "Kominfo blokir TikTok mulai Juni 2026"
```

**Output:**

```
🔍 FaktaCheck v0.1.0  ·  "Kominfo blokir TikTok mulai Juni 2026"

[1/5] 🎯 Extract claim ........... ✓ 2 atomic claims
[2/5] 🔎 NewsScout (5 sumber) .... ✓ 14 hits
[3/5] 📚 ArchiveCheck Kominfo .... ✓ 3 rilis terkait
[4/5] 🧠 Verifier ................ ✓ label + confidence
[5/5] 📝 Reporter ................ ✓ PDF + JSON

📦 Laporan → out/faktacheck-20260519-1023.pdf
   Label: SALAH (confidence 0.92)
   Sumber: 7 referensi
```

**FastAPI:**

```bash
uvicorn src.api:app --reload --port 8081
# POST /verify  { "claim": "..." }
```

---

## 📊 Sample output

Input klaim:
> *"Pemerintah resmi naikin BBM Pertalite jadi Rp 15.000/liter mulai 1 Juni 2026"*

Output (excerpt):
```json
{
  "claim": "Pemerintah resmi naikin BBM Pertalite jadi Rp 15.000/liter mulai 1 Juni 2026",
  "label": "TIDAK BISA DIVERIFIKASI",
  "confidence": 0.31,
  "atomic_claims": [
    {"claim": "BBM Pertalite naik jadi Rp 15.000/liter", "verdict": "TIDAK ADA SUMBER"},
    {"claim": "Berlaku mulai 1 Juni 2026", "verdict": "TIDAK ADA SUMBER"}
  ],
  "evidence": [
    {"id": 1, "source": "kominfo.go.id", "url": "...", "snippet": "..."},
    {"id": 2, "source": "tempo.co",     "url": "...", "snippet": "..."}
  ],
  "reasoning": "Tidak ditemukan rilis resmi Kominfo, ESDM, atau Pertamina yang mengonfirmasi kenaikan tersebut. Nilai Rp 15.000 jauh dari range harga eceran tertinggi terbaru."
}
```

---

## 🛣️ Roadmap

- [x] v0.1: 5-agent pipeline + CLI + FastAPI
- [ ] v0.2: Telegram bot `/cek <claim>`
- [ ] v0.3: Browser extension (right-click → cek fakta)
- [ ] v0.4: Image-claim support (screenshot caption WhatsApp → OCR → cek)
- [ ] v0.5: Public API + leaderboard hoax bulanan

---

## 🧪 Eval

Custom eval set 200 klaim dari arsip Mafindo & cekfakta.com:
- Label accuracy vs ground-truth
- Citation precision (sumber yang dirujuk relevan)
- Citation recall (semua sumber kunci ke-ambil)
- Hallucination check (URL valid 100%)
- Latency p50/p95

Lihat `tests/eval_factcheck.py`.

---

## ⚠️ Disclaimer

FaktaCheck adalah tools bantu, bukan otoritas akhir. Untuk klaim sensitif (kesehatan, hukum, politik), selalu cross-check dengan sumber otoritatif manual.

---

## 📜 License

MIT — see [LICENSE](LICENSE)
