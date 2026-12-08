#!/usr/bin/env python3
"""Valida a skill ztalk e os manifestos de distribuição.

Checa: frontmatter do SKILL.md (nome, descrição, limites), links para references,
JSON dos manifestos, versões iguais em todos os arquivos e casos de avaliação.
Uso: python3 scripts/validate.py [raiz-do-repo]
Plataformas: Linux, macOS, Windows e WSL. Requer Python 3.9+ e PyYAML.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REF_RE = re.compile(r"`(references/[A-Za-z0-9_\-./]+\.md)`")
MAX_DESCRIPTION = 1024
MAX_LINES = 300
TEXT_SUFFIXES = {".md", ".json", ".py", ".sh", ".yml", ".yaml", ".txt"}
SKIP_DIRS = {".git", "dist", "plans", "node_modules"}
PRIVACY_PATTERNS = {
    "e-mail": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "caminho pessoal": re.compile(r"/(?:home|Users)/[a-z][a-z0-9_-]+/"),
    "token": re.compile(r"\b(?:ghp|gho|github_pat|sk|xox[bp])[-_][A-Za-z0-9_]{16,}|Bearer [A-Za-z0-9._-]{20,}"),
    "telefone": re.compile(r"\b55\d{10,11}\b"),
}
PRIVACY_ALLOW = {
    "henriqueatila@users.noreply.github.com",
    "5511999990001", "5511999990002", "5511999990003",
}


def parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md precisa começar com frontmatter YAML (---)")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("frontmatter sem fechamento (---)")
    data = yaml.safe_load(text[4:end]) or {}
    if not isinstance(data, dict):
        raise ValueError("frontmatter não é um mapa YAML")
    return data, text[end + 4:]


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    skill_dir = root / "skills" / "ztalk"
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"não encontrado: {skill_md}"]

    try:
        meta, body = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
    except (ValueError, yaml.YAMLError) as exc:
        return [f"SKILL.md: {exc}"]

    name = meta.get("name")
    if not isinstance(name, str) or not NAME_RE.match(name) or len(name) > 64:
        errors.append("SKILL.md: 'name' deve ser kebab-case minúsculo com até 64 caracteres")
    elif name != skill_dir.name:
        errors.append(f"SKILL.md: 'name' ({name}) diferente da pasta ({skill_dir.name})")

    description = meta.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append("SKILL.md: 'description' ausente")
    else:
        if len(description) > MAX_DESCRIPTION:
            errors.append(f"SKILL.md: 'description' com {len(description)} caracteres (máximo {MAX_DESCRIPTION})")
        if "<" in description or ">" in description:
            errors.append("SKILL.md: 'description' não pode ter < ou >")

    skill_version = str((meta.get("metadata") or {}).get("version", ""))
    if not skill_version:
        errors.append("SKILL.md: metadata.version ausente")

    for ref in sorted(set(REF_RE.findall(body))):
        if not (skill_dir / ref).is_file():
            errors.append(f"SKILL.md: referência quebrada {ref}")

    for md in [skill_md, *sorted((skill_dir / "references").glob("*.md"))]:
        lines = md.read_text(encoding="utf-8").count("\n") + 1
        if lines > MAX_LINES:
            errors.append(f"{md.relative_to(root)}: {lines} linhas (limite {MAX_LINES})")

    versions = {"SKILL.md": skill_version}
    manifests = {
        ".claude-plugin/plugin.json": lambda d: d.get("version"),
        ".claude-plugin/marketplace.json": lambda d: next(
            (p.get("version") for p in d.get("plugins", []) if p.get("name") == "ztalk"), None),
        ".codex-plugin/plugin.json": lambda d: d.get("version"),
    }
    for rel, get_version in manifests.items():
        path = root / rel
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{rel}: JSON inválido ou ausente ({exc})")
            continue
        versions[rel] = str(get_version(data) or "")

    if len(set(versions.values())) != 1:
        detail = ", ".join(f"{k}={v or '?'}" for k, v in versions.items())
        errors.append(f"versões divergentes: {detail}")

    evals = root / "evals" / "evals.json"
    try:
        cases = json.loads(evals.read_text(encoding="utf-8"))
        ids = [c["id"] for c in cases["evals"]]
        if len(ids) != len(set(ids)):
            errors.append("evals/evals.json: ids de caso repetidos")
        for case in cases["evals"]:
            if not case.get("prompt") or not case.get("assertions"):
                errors.append(f"evals/evals.json: caso {case.get('id')} sem prompt ou assertions")
    except (OSError, json.JSONDecodeError, KeyError, TypeError) as exc:
        errors.append(f"evals/evals.json: inválido ({exc})")

    errors.extend(privacy_scan(root))
    return errors


def privacy_scan(root: Path) -> list[str]:
    """Procura dados pessoais e segredos em arquivos de texto publicados."""
    found = []
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
            continue
        if any(part in SKIP_DIRS for part in rel.parts) or rel == Path("scripts/validate.py") or rel.parts[:2] == ("scripts", "tests"):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for label, pattern in PRIVACY_PATTERNS.items():
            for match in pattern.findall(text):
                if match not in PRIVACY_ALLOW:
                    found.append(f"{rel}: possível {label} publicado ({match[:6]}...)")
    return found


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
    errors = validate(root)
    for err in errors:
        print(f"ERRO: {err}")
    if errors:
        return 1
    print("OK: skill e manifestos válidos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
