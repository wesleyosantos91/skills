#!/usr/bin/env python3
"""Verifica evolução de schemas Avro (.avsc). Somente leitura; biblioteca padrão.

Modos:
  diff OLD.avsc NEW.avsc [--mode backward|forward|full]
      Checagem local e heurística das regras mais comuns de compatibilidade.
  registry --url URL --subject SUBJECT NEW.avsc [--user-env VAR --password-env VAR]
      Pergunta ao Schema Registry (API compatível com Confluent) se NEW é compatível
      com as versões registradas, segundo a política do subject. Não registra nada.

Exit: 0 compatível, 1 incompatível, 2 uso incorreto ou erro de acesso.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

PRIMITIVE_PROMOTIONS = {  # escritor -> leitores que aceitam (resolução Avro)
    "int": {"int", "long", "float", "double"},
    "long": {"long", "float", "double"},
    "float": {"float", "double"},
    "string": {"string", "bytes"},
    "bytes": {"bytes", "string"},
}


def _load(path: str):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def _type_name(t) -> str:
    if isinstance(t, str):
        return t
    if isinstance(t, list):
        return "union"
    if isinstance(t, dict):
        if t.get("logicalType"):
            return f"{t['type']}:{t['logicalType']}"
        return t.get("type", "?")
    return "?"


def _branches(t) -> list:
    return t if isinstance(t, list) else [t]


def _reader_accepts(writer, reader) -> bool:
    """Aproximação: o leitor consegue ler dados escritos com o tipo do escritor?"""
    for w in _branches(writer):
        wn = _type_name(w)
        ok = False
        for r in _branches(reader):
            rn = _type_name(r)
            if wn == rn or rn in PRIMITIVE_PROMOTIONS.get(wn, set()):
                ok = True
            elif isinstance(w, dict) and isinstance(r, dict) and wn == rn and wn in ("record", "enum", "fixed"):
                ok = True
            elif isinstance(w, str) and isinstance(r, dict) and r.get("name", "").split(".")[-1] == w.split(".")[-1]:
                ok = True  # referência por nome a tipo nomeado
            elif isinstance(w, dict) and isinstance(r, str) and w.get("name", "").split(".")[-1] == r.split(".")[-1]:
                ok = True
            if ok:
                break
        if not ok:
            return False
    return True


def _check(writer, reader, path: str, issues: list[str]) -> None:
    """Problemas quando `reader` lê dados escritos com `writer`."""
    if isinstance(writer, dict) and isinstance(reader, dict):
        kind = writer.get("type")
        if kind == "record" and reader.get("type") == "record":
            wf = {f["name"]: f for f in writer.get("fields", [])}
            for rf in reader.get("fields", []):
                names = [rf["name"], *rf.get("aliases", [])]
                match = next((wf[n] for n in names if n in wf), None)
                fp = f"{path}.{rf['name']}"
                if match is None:
                    if "default" not in rf:
                        issues.append(f"{fp}: campo ausente nos dados antigos e sem default")
                    continue
                _check(match["type"], rf["type"], fp, issues)
            return
        if kind == "enum" and reader.get("type") == "enum":
            missing = set(writer.get("symbols", [])) - set(reader.get("symbols", []))
            if missing and "default" not in reader:
                issues.append(f"{path}: símbolos {sorted(missing)} removidos do enum sem default")
            return
        if kind == "array" and reader.get("type") == "array":
            _check(writer["items"], reader["items"], f"{path}[]", issues)
            return
        if kind == "map" and reader.get("type") == "map":
            _check(writer["values"], reader["values"], f"{path}{{}}", issues)
            return
    if isinstance(writer, list) or isinstance(reader, list):
        for w in _branches(writer):
            candidates = [r for r in _branches(reader) if _reader_accepts(w, r)]
            if not candidates:
                issues.append(f"{path}: ramo '{_type_name(w)}' não é aceito por {_type_name(reader)}")
            elif isinstance(w, dict):
                _check(w, candidates[0], path, issues)
        return
    if not _reader_accepts(writer, reader):
        issues.append(f"{path}: tipo '{_type_name(writer)}' não pode ser lido como '{_type_name(reader)}'")


def diff(old, new, mode: str) -> list[str]:
    issues: list[str] = []
    root = new.get("name", "record") if isinstance(new, dict) else "schema"
    if mode in ("backward", "full"):
        part: list[str] = []
        _check(old, new, root, part)
        issues += [f"BACKWARD: {i}" for i in part]
    if mode in ("forward", "full"):
        part = []
        _check(new, old, root, part)
        issues += [f"FORWARD: {i}" for i in part]
    return issues


def registry(url: str, subject: str, schema, user: str | None, password: str | None) -> tuple[bool, list[str], str]:
    base = url.rstrip("/")
    quoted = urllib.parse.quote(subject, safe="")
    headers = {"Content-Type": "application/vnd.schemaregistry.v1+json"}
    if user is not None:
        token = base64.b64encode(f"{user}:{password or ''}".encode()).decode()
        headers["Authorization"] = f"Basic {token}"

    def call(path: str, body=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(base + path, data=data, headers=headers, method="POST" if data else "GET")
        with urllib.request.urlopen(req, timeout=15) as resp:  # noqa: S310 (URL fornecida pelo usuário)
            return json.load(resp)

    level = call(f"/config/{quoted}?defaultToGlobal=true").get("compatibilityLevel", "?")
    result = call(f"/compatibility/subjects/{quoted}/versions?verbose=true",
                  {"schemaType": "AVRO", "schema": json.dumps(schema)})
    return bool(result.get("is_compatible")), list(result.get("messages", [])), level


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    parser = argparse.ArgumentParser(description="Verifica evolução de schemas Avro")
    sub = parser.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("diff", help="checagem local entre dois .avsc")
    d.add_argument("old")
    d.add_argument("new")
    d.add_argument("--mode", choices=("backward", "forward", "full"), default="backward")
    r = sub.add_parser("registry", help="consulta de compatibilidade no Schema Registry (somente leitura)")
    r.add_argument("--url", required=True)
    r.add_argument("--subject", required=True)
    r.add_argument("--user-env", help="variável de ambiente com o usuário")
    r.add_argument("--password-env", help="variável de ambiente com a senha")
    r.add_argument("new")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "diff":
            issues = diff(_load(args.old), _load(args.new), args.mode)
            if issues:
                print("INCOMPATÍVEL (checagem local, heurística):")
                for issue in issues:
                    print(f"  - {issue}")
                return 1
            print(f"OK ({args.mode}, checagem local; confirme no Schema Registry)")
            return 0
        user = os.environ.get(args.user_env) if args.user_env else None
        password = os.environ.get(args.password_env) if args.password_env else None
        ok, messages, level = registry(args.url, args.subject, _load(args.new), user, password)
    except (OSError, json.JSONDecodeError, urllib.error.URLError) as exc:
        print(f"erro: {exc}", file=sys.stderr)
        return 2
    print(f"Subject {args.subject} | política {level} | {'COMPATÍVEL' if ok else 'INCOMPATÍVEL'}")
    for message in messages:
        print(f"  - {message}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
