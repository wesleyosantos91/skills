#!/usr/bin/env python3
"""Valida mensagem de commit semântico (Conventional Commits) com texto em pt-BR.

Uso:
  check_commit_msg.py --message "feat(pedidos): adiciona cancelamento"
  check_commit_msg.py --file .git/COMMIT_EDITMSG
  check_commit_msg.py --file - < mensagem.txt

Exit: 0 válida, 1 inválida, 2 uso incorreto. Somente biblioteca padrão.
"""
from __future__ import annotations

import argparse
import re
import sys

TYPES = ("feat", "fix", "perf", "refactor", "test", "docs", "style", "build", "ci", "chore", "revert")
HEADER = re.compile(r"^(?P<type>[a-z]+)(?:\((?P<scope>[^()\s]+)\))?(?P<bang>!)?: (?P<desc>.+)$")
MAX_HEADER = 72
MAX_BODY_LINE = 100  # tolerância para URLs; o recomendado é 72

# Palavras frequentes em mensagens em inglês; heurística, não dicionário.
EN_WORDS = {
    "add", "adds", "added", "adding", "fix", "fixes", "fixed", "fixing", "update", "updates", "updated",
    "removes", "removed", "delete", "deleted", "change", "changes", "changed", "create", "created",
    "implement", "implemented", "improve", "improved", "refactor", "refactored", "rename", "renamed",
    "moved", "bump", "bumped", "use", "make", "set", "allow", "prevent", "support", "handle",
    "the", "and", "with", "for", "from", "when", "should", "new", "of", "to", "in", "on", "into", "by",
}
PT_PARTICIPLE_START = re.compile(r"^(adicionad|corrigid|atualizad|removid|criad|alterad|implementad|ajustad)[oa]s?\b")
TRAILER = re.compile(r"^[A-Za-z][A-Za-z-]*(?: #|: )")
COMMENT = re.compile(r"^#")


def _words(text: str) -> list[str]:
    text = re.sub(r"`[^`]*`", " ", text)  # identificadores entre crases não contam
    return re.findall(r"[A-Za-zÀ-ÿ]+", text)


def looks_english(text: str) -> bool:
    words = [w for w in _words(text) if not any(c.isupper() for c in w[1:])]  # ignora CamelCase
    if not words:
        return False
    lower = [w.lower() for w in words]
    if lower[0] in EN_WORDS:
        return True
    hits = sum(1 for w in lower if w in EN_WORDS)
    return len(lower) >= 3 and hits / len(lower) >= 0.4


def validate(message: str) -> list[tuple[str, str]]:
    lines = [ln for ln in message.replace("\r\n", "\n").split("\n") if not COMMENT.match(ln)]
    while lines and not lines[-1].strip():
        lines.pop()
    errors: list[tuple[str, str]] = []
    if not lines or not lines[0].strip():
        return [("MSG-EMPTY", "mensagem vazia")]
    header = lines[0]
    if header.startswith(("Merge ", "Revert \"")):
        return []  # mensagens geradas pelo Git
    m = HEADER.match(header)
    if not m:
        return [("HDR-FORMAT", "cabeçalho fora do formato '<tipo>(<escopo>): <descrição>'")]
    if m["type"] not in TYPES:
        errors.append(("HDR-TYPE", f"tipo '{m['type']}' inválido; use um de: {', '.join(TYPES)}"))
    if m["scope"] and m["scope"] != m["scope"].lower():
        errors.append(("HDR-SCOPE", "escopo deve ser minúsculo"))
    desc = m["desc"]
    if len(header) > MAX_HEADER:
        errors.append(("HDR-LENGTH", f"cabeçalho com {len(header)} caracteres; máximo {MAX_HEADER}"))
    if desc.endswith("."):
        errors.append(("DESC-PERIOD", "descrição não deve terminar com ponto"))
    if desc[:1].isupper() and not (len(desc) > 1 and desc[1].isupper()):
        errors.append(("DESC-CASE", "descrição deve começar com letra minúscula"))
    if desc != desc.strip() or "  " in desc:
        errors.append(("DESC-SPACE", "espaços extras na descrição"))
    if looks_english(desc):
        errors.append(("LANG-DESC", "descrição parece estar em inglês; escreva em português do Brasil"))
    if PT_PARTICIPLE_START.match(desc.lower()):
        errors.append(("DESC-VERB", "use o presente ('adiciona', 'corrige'), não o particípio"))

    rest = lines[1:]
    if rest and rest[0].strip():
        errors.append(("BODY-BLANK", "deixe uma linha em branco entre cabeçalho e corpo"))
    body_lines = [ln for ln in rest if ln.strip()]
    breaking_footer = False
    prose: list[str] = []
    for ln in body_lines:
        if ln.startswith(("BREAKING CHANGE: ", "BREAKING-CHANGE: ")):
            breaking_footer = True
            prose.append(ln.split(": ", 1)[1])
        elif TRAILER.match(ln):
            continue
        else:
            prose.append(ln)
        if len(ln) > MAX_BODY_LINE and "://" not in ln:
            errors.append(("BODY-LENGTH", f"linha do corpo com {len(ln)} caracteres; quebre em ~72"))
    if prose and looks_english(" ".join(prose)):
        errors.append(("LANG-BODY", "corpo parece estar em inglês; escreva em português do Brasil"))
    if m["bang"] and not breaking_footer:
        errors.append(("BREAKING-FOOTER", "'!' exige rodapé 'BREAKING CHANGE: <impacto e migração>'"))
    return errors


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    parser = argparse.ArgumentParser(description="Valida mensagem de commit semântico em pt-BR")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--message", help="mensagem completa")
    group.add_argument("--file", help="arquivo com a mensagem ('-' para stdin)")
    args = parser.parse_args(argv)
    if args.message is not None:
        message = args.message
    elif args.file == "-":
        message = sys.stdin.read()
    else:
        try:
            with open(args.file, encoding="utf-8") as fh:
                message = fh.read()
        except OSError as exc:
            print(f"erro: não foi possível ler {args.file}: {exc}", file=sys.stderr)
            return 2
    errors = validate(message)
    if not errors:
        print("OK")
        return 0
    for code, reason in errors:
        print(f"{code}: {reason}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
