#!/usr/bin/env python3
"""Calcula o Skill Quality Score a partir de notas por dimensão (somente leitura).

As notas são atribuídas pelo avaliador, com evidências. Este script aplica os
pesos, trata NOT_APPLICABLE e NOT_VERIFIED e devolve score, faixa, cobertura e
classificação. Isso deixa a aritmética fora do LLM.

Uso:
    python quality_score.py <avaliacao.json> [--format text|json]
    python quality_score.py - < avaliacao.json

Formato de entrada (cada dimensão é obrigatória):
    {
      "skill": "skill-name",
      "gate1_structural": "PASS",            # opcional: PASS | FAIL
      "dimensions": {
        "single_responsibility": {"score": 8, "evidence": "SKILL.md:10-24 ..."},
        "reliability": {"status": "NOT_VERIFIED", "missing": "evals de borda"},
        "portability": {"status": "NOT_APPLICABLE", "justification": "..."},
        ...
      }
    }

Exit codes: 0 cálculo concluído; 2 entrada inválida.
"""
from __future__ import annotations

import argparse
import json
import sys

WEIGHTS = {
    "single_responsibility": 10,
    "discoverability": 10,
    "instruction_quality": 10,
    "determinism": 10,
    "reliability": 15,
    "context_efficiency": 10,
    "security": 10,
    "testability": 15,
    "maintainability": 5,
    "portability": 5,
}
LABELS = [(95, "Excellent"), (85, "Advanced"), (70, "Good"), (50, "Regular"), (0, "Insufficient")]


class InputError(Exception):
    pass


def classify(score):
    return next(label for floor, label in LABELS if score >= floor)


def compute(doc):
    dims = doc.get("dimensions")
    if not isinstance(dims, dict):
        raise InputError("campo `dimensions` ausente ou não é um objeto")
    unknown = set(dims) - set(WEIGHTS)
    if unknown:
        raise InputError(f"dimensões desconhecidas: {sorted(unknown)}")
    missing = set(WEIGHTS) - set(dims)
    if missing:
        raise InputError(f"dimensões ausentes (use status NOT_VERIFIED ou NOT_APPLICABLE): {sorted(missing)}")

    rows, verified_sum, verified_w, nv_w, applicable_w = [], 0.0, 0, 0, 0
    for key, weight in WEIGHTS.items():
        d = dims[key]
        if not isinstance(d, dict):
            raise InputError(f"dimensão `{key}` deve ser um objeto")
        status = d.get("status", "VERIFIED").upper()
        if status == "NOT_APPLICABLE":
            if not str(d.get("justification", "")).strip():
                raise InputError(f"`{key}` NOT_APPLICABLE exige `justification`")
            rows.append({"dimension": key, "weight": weight, "status": status, "score": None, "weighted": None})
            continue
        applicable_w += weight
        if status == "NOT_VERIFIED":
            nv_w += weight
            rows.append({"dimension": key, "weight": weight, "status": status, "score": None, "weighted": None,
                         "missing": d.get("missing", "")})
            continue
        if status != "VERIFIED":
            raise InputError(f"`{key}`: status inválido {status!r}")
        score = d.get("score")
        if not isinstance(score, (int, float)) or isinstance(score, bool) or not 0 <= score <= 10:
            raise InputError(f"`{key}`: `score` deve ser número entre 0 e 10")
        if not str(d.get("evidence", "")).strip():
            raise InputError(f"`{key}`: nota sem `evidence` (evidência é obrigatória)")
        if score == 10 and not d.get("fully_proven"):
            raise InputError(f"`{key}`: nota 10 exige `fully_proven: true` (excelente e integralmente comprovado)")
        verified_sum += score * weight
        verified_w += weight
        rows.append({"dimension": key, "weight": weight, "status": status, "score": score,
                     "weighted": round(score * weight / 10, 2)})

    if applicable_w == 0:
        raise InputError("nenhuma dimensão aplicável")
    low = verified_sum / applicable_w * 10
    high = (verified_sum + 10 * nv_w) / applicable_w * 10
    coverage = verified_w / applicable_w * 100
    final = nv_w == 0
    result = {
        "skill": doc.get("skill", ""),
        "dimensions": rows,
        "coverage_percent": round(coverage, 1),
        "provisional": not final,
        "score": round(low, 1) if final else None,
        "range": [round(low, 1), round(high, 1)],
        "classification": classify(low) if final else f"{classify(low)}–{classify(high)} (provisório)",
    }
    if verified_w:
        result["score_on_verified"] = round(verified_sum / verified_w * 10, 1)
    gate1 = str(doc.get("gate1_structural", "")).upper()
    if gate1 == "FAIL":
        result["maturity_note"] = "Non-compliant: Gate 1 em FAIL bloqueia aprovação, independentemente do score"
    return result


def render_text(r):
    lines = [f"Skill: {r['skill'] or '(sem nome)'}"]
    for row in r["dimensions"]:
        val = "—" if row["score"] is None else f"{row['score']:>4}"
        lines.append(f"  {row['dimension']:<22} peso {row['weight']:>2}  nota {val}  {row['status']}")
    if r["provisional"]:
        lines.append(f"Score provisório: faixa {r['range'][0]}–{r['range'][1]} | cobertura {r['coverage_percent']}%")
    else:
        lines.append(f"Score: {r['score']} | cobertura {r['coverage_percent']}%")
    lines.append(f"Classificação: {r['classification']}")
    if "maturity_note" in r:
        lines.append(r["maturity_note"])
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Calcula o Skill Quality Score (pesos do framework).")
    ap.add_argument("input", help="arquivo JSON de avaliação, ou - para stdin")
    ap.add_argument("--format", choices=("text", "json"), default="text")
    opts = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    try:
        src = sys.stdin if opts.input == "-" else open(opts.input, encoding="utf-8")
        with src:
            doc = json.load(src)
        result = compute(doc)
    except (OSError, json.JSONDecodeError, InputError) as exc:
        print(f"erro: {exc}", file=sys.stderr)
        return 2
    if opts.format == "json":
        json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
        print()
    else:
        print(render_text(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
