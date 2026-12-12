#!/usr/bin/env python3
"""Valida o contrato estrutural de Agent Skills (somente leitura).

Cobre o Gate 1 (Structural Compliance) por inteiro e a parte determinística
dos Gates 2 (Language) e 4 (Context Efficiency). O resto desses gates exige
revisão do conteúdo, que fica com o agente ou com uma pessoa.

Uso:
    python validate_structure.py <caminho> [--format text|json] [--strict]
                                 [--desc-warn N] [--max-lines N] [--max-tokens N]

<caminho> aceita três formas:
    - pasta de uma Skill (contém SKILL.md);
    - pacote .zip de uma Skill (com a pasta da Skill na raiz do ZIP);
    - qualquer outra pasta, varrida recursivamente atrás de Skills.

Exit codes:
    0  nenhuma Skill com erro (alertas permitidos, exceto com --strict)
    1  ao menos uma Skill com erro (ou alerta, com --strict)
    2  erro de uso: caminho inexistente, ZIP inválido, nenhuma Skill encontrada

Usa apenas a biblioteca padrão do Python (3.9+). Não altera nenhum arquivo.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import stat
import sys
import tempfile
import zipfile
from dataclasses import asdict, dataclass, field

VERSION = "1.0.0"

ALLOW_ROOT_FILES = {"SKILL.md", "README.md"}
ALLOW_ROOT_DIRS = {"scripts", "templates", "references", "assets"}
SPEC_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
# Campos aceitos pelo Claude Code, mas fora da especificação Agent Skills.
CLAUDE_CODE_KEYS = {
    "when_to_use", "argument-hint", "disable-model-invocation", "user-invocable",
    "model", "context", "agent", "hooks", "paths", "effort", "shell", "version",
}
JUNK_NAMES = {"__pycache__", ".DS_Store", "Thumbs.db", "desktop.ini", ".pytest_cache", "node_modules"}
JUNK_SUFFIXES = (".pyc", ".pyo", ".log", ".tmp", ".swp", ".bak")
SCRIPT_SUFFIXES = (".py", ".sh", ".bash", ".ps1", ".js", ".mjs", ".ts", ".rb", ".go", ".pl")
SKIP_SCAN_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv"}

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
CODE_SPAN_RE = re.compile(r"`([^`\n]+)`")
LOCAL_RESOURCE_RE = re.compile(r"^(scripts|templates|references|assets)/[A-Za-z0-9._/-]+$")
FENCE_RE = re.compile(r"^\s{0,3}(```|~~~)")
XML_TAG_RE = re.compile(r"</?[A-Za-z][^>]*>")
PT_HINT = re.compile(
    r"\b(use|utilize)\s+quando\b|\b(quando|para|com|não|uma|um|que|revisão|código|"
    r"projeto|antes|após|cria|avalia|gera|valida|ao|dos|das|pelo|pela)\b", re.I)
EN_HINT = re.compile(
    r"\buse\s+when\b|\b(the|and|for|with|this|when|before|after|creates?|reviews?|"
    r"generates?|validates?|should|your|of)\b", re.I)
PT_NAME_WORDS = {
    "analise", "codigo", "revisao", "produto", "teste", "testes", "projeto", "documentacao",
    "arquitetura", "seguranca", "qualidade", "entrega", "implementacao", "mensagem", "descricao",
}


@dataclass
class Finding:
    code: str
    severity: str  # error | warning
    gate: int
    message: str
    file: str = ""
    line: int = 0


@dataclass
class SkillResult:
    path: str
    name: str = ""
    findings: list = field(default_factory=list)
    metrics: dict = field(default_factory=dict)
    tree: list = field(default_factory=list)
    gates: dict = field(default_factory=dict)

    def add(self, code, severity, gate, message, file="", line=0):
        self.findings.append(Finding(code, severity, gate, message, file, line))


# --------------------------------------------------------------------------- frontmatter

def parse_frontmatter(text):
    """Subconjunto de YAML suficiente para o frontmatter de uma Skill.

    Devolve (dados, linha_final_do_frontmatter, erro). Suporta chave: valor,
    blocos dobrados/literais (>, >-, |, |-), continuação indentada e um nível de
    mapa aninhado (usado por `metadata`).
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, 0, "SKILL.md não começa com frontmatter YAML (---)"
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return None, 0, "frontmatter YAML não foi fechado com ---"
    data, key, nested = {}, None, False
    for raw in lines[1:end]:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", raw)
        if m and not raw[0].isspace():
            key, val = m.group(1), m.group(2).strip()
            if key in data:
                return None, end, f"chave duplicada no frontmatter: {key}"
            nested = val == ""
            if val in ("|", "|-", ">", ">-", "|+", ">+"):
                data[key], nested = "", False
            else:
                data[key] = {} if nested else _unquote(val)
            continue
        if key is None:
            return None, end, f"linha inválida no frontmatter: {raw.strip()[:60]}"
        sub = re.match(r"^\s+([A-Za-z0-9_.-]+):\s*(.*)$", raw)
        if nested and isinstance(data[key], dict) and sub:
            data[key][sub.group(1)] = _unquote(sub.group(2).strip())
        elif isinstance(data[key], dict) and not data[key]:
            data[key] = raw.strip()  # valor escalar em linha seguinte
            nested = False
        elif isinstance(data[key], str):
            data[key] = (data[key] + " " + raw.strip()).strip()
    return data, end + 1, None


def _unquote(val):
    if len(val) >= 2 and val[0] == val[-1] and val[0] in "'\"":
        return val[1:-1]
    return val


# --------------------------------------------------------------------------- helpers

def lang_of(text):
    pt, en = len(PT_HINT.findall(text)), len(EN_HINT.findall(text))
    if re.search(r"[ãõçáéíóúâêô]", text, re.I):
        pt += 2
    if pt == en == 0:
        return "indeterminado"
    if pt > en * 1.2:
        return "pt-BR"
    if en > pt * 1.2:
        return "en"
    return "misto"


def is_link(path):
    return os.path.islink(path) or (hasattr(os.path, "isjunction") and os.path.isjunction(path))


def inside(base, target):
    base, target = os.path.normcase(os.path.abspath(base)), os.path.normcase(os.path.abspath(target))
    return target == base or target.startswith(base.rstrip(os.sep) + os.sep)


def prose_lines(text):
    """(número_da_linha, linha) fora de blocos de código cercados."""
    in_fence, marker = False, ""
    for no, line in enumerate(text.splitlines(), 1):
        m = FENCE_RE.match(line)
        if m:
            if not in_fence:
                in_fence, marker = True, m.group(1)
            elif m.group(1) == marker:
                in_fence = False
            continue
        if not in_fence:
            yield no, line


# --------------------------------------------------------------------------- checks

def check_tree(res, skill_dir):
    for entry in sorted(os.listdir(skill_dir)):
        full = os.path.join(skill_dir, entry)
        if is_link(full):
            res.add("STRUCT-SYMLINK", "error", 1, f"link simbólico na raiz: {entry}", entry)
        elif os.path.isfile(full):
            if entry not in ALLOW_ROOT_FILES:
                hint = " (capitalização exata é exigida)" if entry.lower() in {f.lower() for f in ALLOW_ROOT_FILES} else ""
                res.add("STRUCT-ROOT-FILE", "error", 1, f"arquivo fora da allowlist na raiz: {entry}{hint}", entry)
        elif os.path.isdir(full):
            if entry not in ALLOW_ROOT_DIRS:
                hint = " (capitalização exata é exigida)" if entry.lower() in ALLOW_ROOT_DIRS else ""
                res.add("STRUCT-ROOT-DIR", "error", 1, f"diretório fora da allowlist na raiz: {entry}/{hint}", entry)
        else:
            res.add("STRUCT-ROOT-TYPE", "error", 1, f"entrada de tipo não suportado na raiz: {entry}", entry)

    for dirpath, dirnames, filenames in os.walk(skill_dir):
        rel_dir = os.path.relpath(dirpath, skill_dir).replace(os.sep, "/")
        for d in list(dirnames):
            full = os.path.join(dirpath, d)
            rel = f"{d}" if rel_dir == "." else f"{rel_dir}/{d}"
            if is_link(full):
                res.add("STRUCT-SYMLINK", "error", 1, f"link simbólico: {rel}/", rel)
                dirnames.remove(d)
            elif d in JUNK_NAMES or d.startswith("."):
                if rel_dir != ".":
                    res.add("STRUCT-ARTIFACT", "error", 1, f"diretório oculto ou artefato de desenvolvimento: {rel}/", rel)
                dirnames.remove(d)
        if rel_dir != "." and not dirnames and not filenames:
            res.add("STRUCT-EMPTY-DIR", "error", 1, f"diretório vazio: {rel_dir}/", rel_dir)
        for f in filenames:
            full = os.path.join(dirpath, f)
            rel = f if rel_dir == "." else f"{rel_dir}/{f}"
            res.tree.append(rel)
            if rel_dir == ".":
                continue  # raiz já verificada
            if is_link(full):
                res.add("STRUCT-SYMLINK", "error", 1, f"link simbólico: {rel}", rel)
            elif f in JUNK_NAMES or f.startswith(".") or f.endswith(JUNK_SUFFIXES):
                res.add("STRUCT-ARTIFACT", "error", 1, f"arquivo oculto ou artefato de desenvolvimento: {rel}", rel)
        for part in [os.path.basename(dirpath)] if rel_dir != "." else []:
            if not part.isascii():
                res.add("LANG-PATH", "error", 2, f"nome de diretório fora do padrão (não ASCII): {rel_dir}/", rel_dir)
        for f in filenames:
            if not f.isascii():
                rel = f if rel_dir == "." else f"{rel_dir}/{f}"
                res.add("LANG-PATH", "error", 2, f"nome de arquivo fora do padrão (não ASCII): {rel}", rel)
    res.tree.sort()

    scripts = [t for t in res.tree if t.startswith("scripts/")]
    if scripts and not any(t.endswith(SCRIPT_SUFFIXES) for t in scripts):
        res.add("STRUCT-COHERENCE", "warning", 1, "scripts/ não contém nenhum arquivo executável reconhecido", "scripts")
    for t in res.tree:
        if t.startswith(("references/", "templates/", "assets/")) and t.endswith(SCRIPT_SUFFIXES):
            res.add("STRUCT-COHERENCE", "warning", 1, f"script fora de scripts/ (verificar responsabilidade): {t}", t)


def check_frontmatter(res, skill_dir, text, desc_warn):
    dirname = os.path.basename(os.path.normpath(skill_dir))
    fm, body_start, err = parse_frontmatter(text)
    if err:
        res.add("FM-INVALID", "error", 1, err, "SKILL.md", 1)
        return None, 0
    name = fm.get("name", "")
    res.name = name if isinstance(name, str) else ""
    if not isinstance(name, str) or not name:
        res.add("FM-NAME-MISSING", "error", 1, "campo obrigatório `name` ausente", "SKILL.md")
    else:
        if len(name) > 64 or not NAME_RE.match(name):
            res.add("FM-NAME-FORMAT", "error", 1,
                    f"`name` fora da especificação (1–64, a-z0-9 e hífen, sem hífen no início/fim nem duplo): {name}", "SKILL.md")
        if name != dirname:
            res.add("FM-NAME-DIR", "error", 1, f"`name` ({name}) difere do diretório ({dirname})", "SKILL.md")
        if any(w in PT_NAME_WORDS for w in name.split("-")):
            res.add("LANG-NAME", "warning", 2, f"`name` parece conter palavra em português: {name}", "SKILL.md")
        if "anthropic" in name or "claude" in name:
            res.add("PORT-NAME-RESERVED", "warning", 1, "`name` contém palavra reservada no claude.ai (anthropic/claude)", "SKILL.md")
    desc = fm.get("description", "")
    if not isinstance(desc, str) or not desc.strip():
        res.add("FM-DESC-MISSING", "error", 1, "campo obrigatório `description` ausente ou vazio", "SKILL.md")
        desc = ""
    else:
        if len(desc) > 1024:
            res.add("FM-DESC-LENGTH", "error", 1, f"`description` com {len(desc)} caracteres (máximo 1024)", "SKILL.md")
        elif len(desc) > desc_warn:
            res.add("CTX-DESC-LENGTH", "warning", 4,
                    f"`description` com {len(desc)} caracteres (alerta acima de {desc_warn}; custo em toda sessão)", "SKILL.md")
        if XML_TAG_RE.search(desc):
            res.add("PORT-DESC-XML", "warning", 1, "`description` contém tag XML (recusada no claude.ai)", "SKILL.md")
        lang = lang_of(desc)
        if lang == "en":
            res.add("LANG-DESC", "warning", 2, "`description` parece estar em inglês (padrão: pt-BR; heurística)", "SKILL.md")
        res.metrics["description_language"] = lang
    res.metrics["description_chars"] = len(desc)
    compat = fm.get("compatibility")
    if isinstance(compat, str) and len(compat) > 500:
        res.add("FM-COMPAT-LENGTH", "error", 1, f"`compatibility` com {len(compat)} caracteres (máximo 500)", "SKILL.md")
    meta = fm.get("metadata")
    if meta is not None and not isinstance(meta, dict):
        res.add("FM-METADATA", "error", 1, "`metadata` deve ser um mapa string → string", "SKILL.md")
    for key in fm:
        if key in SPEC_KEYS:
            continue
        if key in CLAUDE_CODE_KEYS:
            res.add("PORT-EXTENSION", "warning", 1, f"campo `{key}` é extensão do Claude Code (não portável)", "SKILL.md")
        else:
            res.add("FM-UNKNOWN-KEY", "warning", 1, f"campo `{key}` não pertence à especificação", "SKILL.md")
    return fm, body_start


SKILL_REF_RE = re.compile(r"\bSkills?\s+`([a-z0-9]+(?:-[a-z0-9]+)*)`")


def check_references(res, skill_dir):
    for rel in res.tree:
        if not rel.endswith(".md"):
            continue
        full = os.path.join(skill_dir, rel)
        file_dir = os.path.dirname(full)
        try:
            with open(full, encoding="utf-8") as fh:
                text = fh.read()
        except UnicodeDecodeError:
            res.add("LANG-ENCODING", "error", 2, "arquivo Markdown não está em UTF-8", rel)
            continue
        if "�" in text:
            res.add("LANG-ENCODING", "warning", 2, "arquivo contém caractere de substituição U+FFFD (encoding corrompido)", rel)
        own_name = os.path.basename(os.path.normpath(skill_dir))
        for no, line in prose_lines(text):
            for other in SKILL_REF_RE.findall(line):
                if other != own_name:
                    res.add("DEP-SKILL-REF", "error", 1,
                            f"depende de outra Skill ({other}); a Skill deve ser autossuficiente", rel, no)
            for target in LINK_RE.findall(line):
                if re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target) and not re.match(r"^[A-Za-z]:[\\/]", target):
                    continue  # URL (http:, mailto: ...)
                if target.startswith("#"):
                    continue
                path = target.split("#", 1)[0]
                if "/" not in path and "." not in path:
                    res.add("REF-PLACEHOLDER", "warning", 1, f"link com destino que parece placeholder: {target}", rel, no)
                    continue
                if os.path.isabs(path) or re.match(r"^[A-Za-z]:[\\/]", path) or path.startswith(("/", "\\", "~")):
                    res.add("REF-ABSOLUTE", "error", 1, f"referência com caminho absoluto: {target}", rel, no)
                    continue
                resolved = os.path.normpath(os.path.join(file_dir, path))
                if not inside(skill_dir, resolved):
                    res.add("REF-ESCAPE", "error", 1, f"referência escapa da pasta da Skill: {target}", rel, no)
                elif not os.path.exists(resolved):
                    res.add("REF-BROKEN", "error", 1, f"referência para arquivo inexistente: {target}", rel, no)
                elif rel.startswith("references/") and os.path.relpath(resolved, skill_dir).replace(os.sep, "/").startswith("references/"):
                    res.add("CTX-REF-DEPTH", "warning", 4, f"referência encadeada (references → references): {target}", rel, no)
            for span in CODE_SPAN_RE.findall(line):
                span = span.strip()
                if span.startswith("../") or span.startswith("..\\"):
                    res.add("REF-ESCAPE-MENTION", "warning", 1,
                            f"caminho citado escapa da pasta da Skill (revisar se é dependência): {span}", rel, no)
                elif LOCAL_RESOURCE_RE.match(span) and not os.path.exists(os.path.join(skill_dir, span)):
                    top = span.split("/", 1)[0]
                    if top == "scripts" and not os.path.isdir(os.path.join(skill_dir, "scripts")):
                        # Sem scripts/ própria, o caminho provavelmente é do projeto do usuário.
                        res.add("REF-PROJECT-DEPENDENCY", "warning", 1,
                                f"script citado não existe na Skill; se for do projeto, declare-o como entrada: {span}", rel, no)
                    else:
                        res.add("REF-BROKEN", "error", 1, f"recurso citado não existe na Skill: {span}", rel, no)


def check_context(res, raw, body, max_lines, max_tokens):
    lines = raw.count(b"\n") + 1
    body_tokens = len(body.encode("utf-8")) // 4
    res.metrics.update(skill_md_lines=lines, skill_md_bytes=len(raw), body_tokens_est=body_tokens)
    if lines > max_lines:
        res.add("CTX-LINES", "warning", 4, f"SKILL.md com {lines} linhas (recomendação: até {max_lines})", "SKILL.md")
    if body_tokens > max_tokens:
        res.add("CTX-TOKENS", "warning", 4,
                f"corpo do SKILL.md com ~{body_tokens} tokens estimados (recomendação: até {max_tokens})", "SKILL.md")
    if len([ln for ln in body.splitlines() if ln.strip()]) < 3:
        res.add("INSTR-EMPTY", "error", 1, "SKILL.md sem instruções no corpo", "SKILL.md")


def validate_skill(skill_dir, opts, display_path=None):
    res = SkillResult(path=display_path or skill_dir)
    if not os.path.isfile(os.path.join(skill_dir, "SKILL.md")):
        res.add("STRUCT-SKILL-MISSING", "error", 1, "SKILL.md ausente na raiz (nome exato, maiúsculo)")
    check_tree(res, skill_dir)
    skill_md = os.path.join(skill_dir, "SKILL.md")
    if os.path.isfile(skill_md) and not is_link(skill_md):
        with open(skill_md, "rb") as fh:
            raw = fh.read()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            res.add("LANG-ENCODING", "error", 1, "SKILL.md não está em UTF-8", "SKILL.md")
            text = raw.decode("utf-8", "replace")
        text = text.lstrip("﻿")
        _fm, body_start = check_frontmatter(res, skill_dir, text, opts.desc_warn)
        body = "\n".join(text.splitlines()[body_start:])
        check_context(res, raw, body, opts.max_lines, opts.max_tokens)
        check_references(res, skill_dir)
    summarize(res)
    return res


def summarize(res):
    def status(gate, warn_status):
        errs = [f for f in res.findings if f.gate == gate and f.severity == "error"]
        warns = [f for f in res.findings if f.gate == gate and f.severity == "warning"]
        return "FAIL" if errs else (warn_status if warns else "PASS")
    res.gates = {
        "gate1_structural": status(1, "PASS"),
        "gate2_language_automated": status(2, "REVIEW"),
        "gate4_context_automated": status(4, "REVIEW"),
    }


# --------------------------------------------------------------------------- packages

def validate_zip(path, opts):
    try:
        zf = zipfile.ZipFile(path)
    except (zipfile.BadZipFile, OSError) as exc:
        raise UsageError(f"ZIP inválido: {exc}") from exc
    res_pkg = SkillResult(path=path)
    with zf:
        infos = zf.infolist()
        tops, total = set(), 0
        for info in infos:
            name = info.filename.replace("\\", "/")
            parts = [p for p in name.split("/") if p]
            total += info.file_size
            if name.startswith("/") or re.match(r"^[A-Za-z]:", name) or ".." in parts:
                res_pkg.add("PKG-TRAVERSAL", "error", 1, f"entrada com caminho inseguro no pacote: {info.filename}")
            if stat.S_ISLNK(info.external_attr >> 16):
                res_pkg.add("STRUCT-SYMLINK", "error", 1, f"link simbólico no pacote: {info.filename}")
            if parts:
                tops.add(parts[0])
        if total > 100 * 1024 * 1024:
            res_pkg.add("PKG-SIZE", "error", 1, f"pacote descompactado com {total} bytes (limite de segurança: 100 MiB)")
        if len(tops) != 1:
            res_pkg.add("PKG-LAYOUT", "error", 1,
                        f"o ZIP deve conter exatamente uma pasta de Skill na raiz; encontrado: {sorted(tops)}")
        if any(f.severity == "error" for f in res_pkg.findings):
            summarize(res_pkg)
            return [res_pkg]
        top = tops.pop()
        with tempfile.TemporaryDirectory(prefix="skill-pkg-") as tmp:
            zf.extractall(tmp)
            res = validate_skill(os.path.join(tmp, top), opts, display_path=f"{path}!/{top}")
    return [res]


# --------------------------------------------------------------------------- discovery & output

class UsageError(Exception):
    pass


def discover(root):
    if os.path.isfile(os.path.join(root, "SKILL.md")):
        return [root]
    found = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_SCAN_DIRS]
        if any(f.lower() == "skill.md" for f in filenames):
            found.append(dirpath)
            dirnames[:] = []  # subpastas pertencem à Skill encontrada
    return sorted(found)


def render_text(results):
    out = []
    for r in results:
        g = r.gates
        out.append(f"\n== {r.name or '(sem name)'} — {r.path}")
        out.append(f"   Gate 1: {g.get('gate1_structural')} | Gate 2 (auto): {g.get('gate2_language_automated')}"
                   f" | Gate 4 (auto): {g.get('gate4_context_automated')}")
        if r.metrics:
            m = r.metrics
            out.append(f"   SKILL.md: {m.get('skill_md_lines', '?')} linhas, ~{m.get('body_tokens_est', '?')} tokens no corpo;"
                       f" description: {m.get('description_chars', '?')} caracteres ({m.get('description_language', '?')})")
        for f in r.findings:
            loc = f" [{f.file}{':' + str(f.line) if f.line else ''}]" if f.file else ""
            out.append(f"   {f.severity.upper():7} {f.code}: {f.message}{loc}")
    failed = sum(1 for r in results if r.gates.get("gate1_structural") == "FAIL")
    out.append(f"\nSkills validadas: {len(results)} | Gate 1 FAIL: {failed} | Gate 1 PASS: {len(results) - failed}")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Valida o contrato estrutural de Agent Skills (somente leitura).")
    ap.add_argument("path", help="pasta de Skill, pacote .zip ou pasta a varrer")
    ap.add_argument("--format", choices=("text", "json"), default="text")
    ap.add_argument("--strict", action="store_true", help="alertas também reprovam (exit 1)")
    ap.add_argument("--desc-warn", type=int, default=700, help="alerta para description acima de N caracteres")
    ap.add_argument("--max-lines", type=int, default=500)
    ap.add_argument("--max-tokens", type=int, default=5000)
    opts = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    try:
        if not os.path.exists(opts.path):
            raise UsageError(f"caminho inexistente: {opts.path}")
        if os.path.isfile(opts.path):
            if not opts.path.lower().endswith(".zip"):
                raise UsageError("arquivo informado não é um pacote .zip")
            results = validate_zip(opts.path, opts)
        else:
            dirs = discover(opts.path)
            if not dirs:
                raise UsageError(f"nenhuma Skill (SKILL.md) encontrada em {opts.path}")
            results = [validate_skill(d, opts) for d in dirs]
    except UsageError as exc:
        print(f"erro: {exc}", file=sys.stderr)
        return 2
    if opts.format == "json":
        payload = {
            "tool": "validate_structure", "version": VERSION,
            "skills": [{**asdict(r), "findings": [asdict(f) for f in r.findings]} for r in results],
        }
        json.dump(payload, sys.stdout, ensure_ascii=False, indent=2)
        print()
    else:
        print(render_text(results))
    has_error = any(f.severity == "error" for r in results for f in r.findings)
    has_warn = any(f.severity == "warning" for r in results for f in r.findings)
    return 1 if has_error or (opts.strict and has_warn) else 0


if __name__ == "__main__":
    sys.exit(main())
