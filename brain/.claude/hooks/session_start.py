import glob
import json
import os
import re

import _branch

PLACEHOLDER_PATTERN = re.compile(r"\[[^\[\]\n]+\](?!\()")
EMPTY_STACK_FIELDS = ("Linguagem(ns):", "Framework(s):", "Banco de dados:")
SUMMARY_MAX_LEN = 140


def read(path):
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    return None


def add_full(parts, path):
    content = read(path)
    if content is not None:
        parts.append(f"--- {path} ---\n{content}")


def summarize_file(path):
    content = read(path) or ""
    title = None
    description = None
    for line in content.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("<!--"):
            continue
        if stripped.startswith("#"):
            if title is None:
                title = stripped.lstrip("#").strip()
            continue
        if description is None:
            description = stripped
        if title and description:
            break

    label = title or os.path.basename(path)
    if description:
        if len(description) > SUMMARY_MAX_LEN:
            description = description[: SUMMARY_MAX_LEN - 3] + "..."
        return f"- {path} -- {label}: {description}"
    return f"- {path} -- {label} (sem conteudo preenchido ainda)"


def build_index(directory):
    entries = []
    for path in sorted(glob.glob(f"{directory}/*.md")):
        path = path.replace(os.sep, "/")
        if os.path.basename(path) == "README.md":
            continue
        entries.append(summarize_file(path))
    return entries


def add_index(parts, directory, label):
    entries = build_index(directory)
    if entries:
        parts.append(
            f"--- Indice: {directory}/ ---\n"
            + "\n".join(entries)
            + f"\n(isto e um indice; leia o arquivo completo se o {label} tocar nesse tema)"
        )


def check_context_incomplete(content):
    if content is None:
        return ["CONTEXT.md nao encontrado"]
    issues = []
    if PLACEHOLDER_PATTERN.search(content):
        issues.append("ainda contem placeholders entre colchetes ([...]) nao preenchidos")
    for field in EMPTY_STACK_FIELDS:
        if re.search(re.escape(field) + r"[ \t]*$", content, re.MULTILINE):
            issues.append(f"campo '{field}' esta vazio")
    return issues


def main():
    parts = []
    context_content = read("CONTEXT.md")
    add_full(parts, "CONTEXT.md")
    add_index(parts, "notas/00-contexto", "escopo da sessao")
    add_index(parts, "notas/02-aprendizado", "trabalho de hoje")
    add_full(parts, "notas/03-pendencias/pendencias.md")
    add_full(parts, _branch.session_file_name())

    output = {}
    if parts:
        output["hookSpecificOutput"] = {
            "hookEventName": "SessionStart",
            "additionalContext": "\n\n".join(parts),
        }

    issues = check_context_incomplete(context_content)
    if issues:
        output["systemMessage"] = (
            "CONTEXT.md incompleto: "
            + "; ".join(issues)
            + ". Segundo brain/.claude/CLAUDE.md, a sessao nao deveria comecar "
            + "ate isso ser corrigido -- preencha antes de definir o escopo."
        )

    print(json.dumps(output) if output else "{}")


if __name__ == "__main__":
    main()
