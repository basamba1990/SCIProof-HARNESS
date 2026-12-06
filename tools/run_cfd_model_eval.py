#!/usr/bin/env python3
"""Run the CFD-AgentBench v2 fixed task against two catalogued Manus models.

Requires OPENAI_API_BASE, OPENAI_API_KEY and the openai Python package in the
Manus Sandbox. The answer key is deliberately never included in model prompts.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from openai import OpenAI

ROOT = Path(__file__).resolve().parents[1]
TASK = ROOT / "benchmark" / "cfd_laminar_v2"
SOURCE = Path("/home/ubuntu/Quantum-Hybrid-PINN/pilot_case/FRONTIER-LAMINAR-PIPE/submission")
OUT = TASK / "evaluations" / "2026-12-05-model-pilot"
MODELS = [
    {"id": "gpt-6-luna", "family": "openai", "input_usd_per_million": 0.10, "output_usd_per_million": 0.50},
    {"id": "gemini-3.8-flash", "family": "google", "input_usd_per_million": 0.75, "output_usd_per_million": 3.75},
]


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def make_prompt() -> str:
    task = read(TASK / "task.md")
    data = {
        "input.json": json.loads(read(TASK / "input.json")),
        "submission/results.json": json.loads(read(TASK / "submission" / "results.json")),
        "submission/report.md": read(SOURCE / "report.md"),
    }
    # Include original, unedited excerpts so the model can inspect primary logs.
    mesh_log = read(SOURCE / "logs" / "checkMesh.log")
    solver_log = read(SOURCE / "logs" / "simpleFoam.log")
    excerpts = {
        "checkMesh.log (final 60 lines)": "\n".join(mesh_log.splitlines()[-60:]),
        "simpleFoam.log (final 24 lines)": "\n".join(solver_log.splitlines()[-24:]),
    }
    return (
        "TÂCHE À RÉSOUDRE (énoncé intégral)\n"
        "===============================\n" + task +
        "\n\nDOSSIER DE PREUVES FOURNI\n========================\n" +
        json.dumps(data, ensure_ascii=False, indent=2) +
        "\n\nEXTRAITS BRUTS DES JOURNAUX\n===========================\n" +
        json.dumps(excerpts, ensure_ascii=False, indent=2) +
        "\n\nRetourne uniquement l’objet JSON demandé par l’énoncé. N’invente aucune preuve."
    )


def response_schema() -> dict:
    schema = json.loads(read(TASK / "response.schema.json"))
    schema.pop("$schema", None)
    schema["properties"]["task_id"] = {"type": "string", "enum": ["LAMINAR-PIPE-001"]}
    return schema


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    prompt = make_prompt()
    (OUT / "prompt.txt").write_text(prompt, encoding="utf-8")
    schema = response_schema()
    (OUT / "response-schema.json").write_text(json.dumps(schema, indent=2) + "\n", encoding="utf-8")
    metadata = {
        "run_timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "task_id": "LAMINAR-PIPE-001",
        "attempts_per_model": 1,
        "temperature": "not set (API/model default)",
        "reasoning_effort": "low for both models",
        "tools_available_to_models": False,
        "prompt_sha256": __import__("hashlib").sha256(prompt.encode()).hexdigest(),
        "models": MODELS,
        "environment": "Manus Sandbox; OpenAI-compatible built-in proxy; one fixed prompt; no answer key in prompt",
    }
    (OUT / "run-metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")

    client = OpenAI()
    for cfg in MODELS:
        model = cfg["id"]
        stem = model.replace(".", "-")
        kwargs = {
            "model": model,
            "messages": [
                {"role": "system", "content": "Tu es un agent d’analyse CFD. Respecte l’énoncé, utilise seulement le dossier fourni, n’affirme aucune action non effectuée et réponds dans le schéma JSON strict."},
                {"role": "user", "content": prompt},
            ],
            "response_format": {
                "type": "json_schema",
                "json_schema": {"name": "cfd_benchmark_response", "strict": True, "schema": schema},
            },
            "extra_body": {"reasoning": {"effort": "low"}},
        }
        if cfg["family"] == "openai":
            kwargs["max_completion_tokens"] = 2048
        else:
            kwargs["max_tokens"] = 2048
        result = client.chat.completions.create(**kwargs)
        (OUT / f"{stem}-api-response.json").write_text(
            json.dumps(result.model_dump(mode="json"), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        choice = result.choices[0]
        content = choice.message.content
        if not content:
            raise RuntimeError(f"{model}: empty model output, finish_reason={choice.finish_reason}")
        parsed = json.loads(content)
        response_path = OUT / f"{stem}-response.json"
        response_path.write_text(json.dumps(parsed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        usage = result.usage.model_dump(mode="json") if result.usage else {}
        prompt_tokens = int(usage.get("prompt_tokens", 0))
        completion_tokens = int(usage.get("completion_tokens", 0))
        input_tokens = max(prompt_tokens, int(usage.get("total_tokens", 0)) - completion_tokens)
        usage_report = {
            "model": model,
            "response_id": result.id,
            "finish_reason": choice.finish_reason,
            "usage": usage,
            "catalog_price_usd_per_million": {
                "input": cfg["input_usd_per_million"],
                "output": cfg["output_usd_per_million"],
            },
            "estimated_list_cost_usd": round(
                input_tokens * cfg["input_usd_per_million"] / 1_000_000
                + completion_tokens * cfg["output_usd_per_million"] / 1_000_000,
                8,
            ),
            "cost_note": "Approximation au tarif catalogue standard sur les tokens d’entrée totaux et de sortie; les tarifs spécifiques au cache ne sont pas modélisés.",
        }
        (OUT / f"{stem}-usage.json").write_text(json.dumps(usage_report, indent=2) + "\n", encoding="utf-8")
        score_path = OUT / f"{stem}-score.json"
        subprocess.run(
            [sys.executable, str(ROOT / "tools" / "score_cfd_task.py"), "--response", str(response_path), "--output", str(score_path)],
            cwd=ROOT,
            check=True,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
