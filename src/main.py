"""CLI entrypoint: python -m src.main "Klaim yang mau dicek"."""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

import typer
from rich.console import Console
from rich.panel import Panel

from .orchestrator import run_pipeline
from .schemas import FactCheckRequest

app = typer.Typer(add_completion=False, no_args_is_help=True)
console = Console()


@app.command()
def check(
    claim: str = typer.Argument(..., help="Klaim yang mau dicek"),
    context: str = typer.Option("", "--context", "-c"),
    out_dir: Path = typer.Option(Path("out"), "--out", "-o"),
) -> None:
    console.print(Panel.fit(f"🔍 [bold]FaktaCheck[/bold]  ·  {claim}", border_style="cyan"))

    report = run_pipeline(FactCheckRequest(claim=claim, context=context or None))

    console.print(
        f"\n[bold]Verdict:[/bold] {report.label}  "
        f"[dim](confidence {report.confidence:.2f})[/dim]\n"
    )
    console.print(f"[bold]Reasoning:[/bold] {report.reasoning}\n")
    console.print(f"[bold]Sumber:[/bold] {len(report.evidence)} referensi")

    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M")
    json_path = out_dir / f"faktacheck-{stamp}.json"
    md_path = out_dir / f"faktacheck-{stamp}.md"
    json_path.write_text(json.dumps(report.model_dump(), indent=2, ensure_ascii=False))
    md_path.write_text(report.markdown)
    console.print(f"\n📦 Laporan → [green]{md_path}[/green]")


if __name__ == "__main__":
    app()
