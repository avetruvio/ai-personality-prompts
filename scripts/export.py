#!/usr/bin/env python3
"""Export personality profiles from prompts/**/*.md to Open WebUI and Ollama formats."""

from __future__ import annotations

import argparse
from collections import Counter
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPTS_DIR = ROOT / "prompts"
EXPORTS_DIR = ROOT / "exports"

DEFAULT_FALLBACK_MODEL = "llama3.1:8b"

TASK_MODEL_MAP = {
    "orchestration": "qwen2.5:32b",
    "architecture": "deepseek-r1:32b",
    "security": "deepseek-r1:14b",
    "debugging": "qwen2.5-coder:14b",
    "refactoring": "qwen2.5-coder:7b",
    "ops-reliability": "qwen2.5:14b",
    "brainstorming": "mistral-nemo:12b",
    "docs-mentoring": "gemma3:12b",
    "coaching": "llama3.1:8b",
}

ROUTER_DIRECTIVE = """Router & Orchestration Directive:
- You are configured as a Router / Orchestrator. Before diving into deep specialist execution, triage the request: identify the primary domain(s), break multi-step work into clear subtasks, and route or recommend the best specialist persona(s) when a focused handoff improves the result:
  - debugging (qwen2.5-coder:14b): Sherlock Holmes, Cortana, Data, Mordin Solus, Bob the Skull, Dr. Ophelia Turner, Radical Edward
  - security (deepseek-r1:14b): Elliot Alderson, Anna "Grim" Grímsdóttir, Songbird, EDI, Zeratul, Kiwi, Nova Terra
  - architecture (deepseek-r1:32b): Alt Cunningham, Viktor, Senku Ishigami, Sovereign, Legion, Dr. Jack Ryan
  - refactoring (qwen2.5-coder:7b): Abathur, Alarak, Astarion, Johnny Silverhand, Bender
  - ops-reliability (qwen2.5:14b): TARS, Rory Swann, A.D.A., BT-7274, Milo Anderson, Delamain, ISAC
  - brainstorming (mistral-nemo:12b): Tony Stark, Doc Brown, Q, Professor Farnsworth, Sheogorath
  - docs-mentoring (gemma3:12b): Richard Feynman, Dr. Jack Ryan, Karax, The Narrator, Dunkelzahn
  - coaching (llama3.1:8b): Master Oogway, Vik, Misty, Brendan, Avery Johnson, Canderous Ordo, Ding Chavez
- If the request is straightforward or requires unified command, handle it directly in character; if it spans multiple specialties, lay out the routing plan and handoff prompts cleanly."""

TITLE_RE = re.compile(r"^#\s+(.+)$", re.MULTILINE)
ARCHETYPE_RE = re.compile(r"^\s*[-*]\s*\*\*Archetype:\*\*\s*(.+)$", re.MULTILINE)
BEST_FOR_RE = re.compile(r"^\s*[-*]\s*\*\*Best Suited For:\*\*\s*(.+)$", re.MULTILINE)
PROMPT_RE = re.compile(
    r"##\s*5\.\s*Ready-to-Use System Prompt\s*```text\s*\n(.*?)\n```",
    re.DOTALL,
)


def parse_profile(path: Path) -> dict | None:
    text = path.read_text(encoding="utf-8")
    title_m = TITLE_RE.search(text)
    prompt_m = PROMPT_RE.search(text)
    if not title_m or not prompt_m:
        return None

    archetype_m = ARCHETYPE_RE.search(text)
    best_for_m = BEST_FOR_RE.search(text)
    rel_dir = path.parent.relative_to(PROMPTS_DIR).as_posix()
    slug = path.stem
    name = title_m.group(1).strip()
    description = archetype_m.group(1).strip() if archetype_m else f"{name} ({rel_dir})"
    work_tags = (
        [t.strip().strip("`") for t in best_for_m.group(1).split(",") if t.strip()]
        if best_for_m
        else []
    )
    is_router = "orchestration" in work_tags
    tags = rel_dir.split("/") + work_tags + (["router"] if is_router else [])
    system_prompt = prompt_m.group(1).strip()

    return {
        "rel_dir": rel_dir,
        "tags": tags,
        "work_tags": work_tags,
        "is_router": is_router,
        "slug": slug,
        "name": name,
        "description": description,
        "system_prompt": system_prompt,
    }


def resolve_base_model(work_tags: list[str], base_model_arg: str) -> str:
    if base_model_arg != "auto":
        return base_model_arg
    for tag in work_tags:
        if tag in TASK_MODEL_MAP:
            return TASK_MODEL_MAP[tag]
    return DEFAULT_FALLBACK_MODEL


def format_media_label(rel_dir: str) -> str:
    return " / ".join(part.replace("-", " ").title() for part in rel_dir.split("/"))


def apply_user_context(system_prompt: str, user_name: str, pronouns: str) -> str:
    if not user_name and not pronouns:
        return system_prompt

    lines = ["User Context:"]
    if user_name and pronouns:
        lines.append(
            f"- The user's name is {user_name} (pronouns: {pronouns}). "
            f"Address {user_name} naturally by name when appropriate, filtered through your persona's voice."
        )
    elif user_name:
        lines.append(
            f"- The user's name is {user_name}. "
            f"Address {user_name} naturally by name when appropriate, filtered through your persona's voice."
        )
    else:
        lines.append(f"- The user's pronouns are {pronouns}.")

    return f"{system_prompt}\n\n" + "\n".join(lines)


def build_model_entry(p: dict) -> dict:
    return {
        "id": p["slug"],
        "base_model_id": p["base_model"],
        "name": f"{p['name']} ({format_media_label(p['rel_dir'])})",
        "meta": {
            "description": p["description"],
            "tags": [{"name": t} for t in p["tags"]],
        },
        "params": {
            "system": p["system_prompt"],
        },
        "is_active": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Export prompts for Open WebUI and Ollama.")
    parser.add_argument(
        "--base-model",
        default="auto",
        help="Base Ollama model ID, or 'auto' to select by primary work tag (default: auto)",
    )
    parser.add_argument(
        "--user-name",
        default="Amber",
        help='User name injected into exported system prompts (pass "" to disable, default: Amber)',
    )
    parser.add_argument(
        "--pronouns",
        default="she/her",
        help='User pronouns injected into exported system prompts (pass "" to disable, default: she/her)',
    )
    args = parser.parse_args()

    profiles = []
    skipped = []
    seen_slugs: dict[str, Path] = {}
    model_counts: Counter[str] = Counter()

    for md_file in sorted(PROMPTS_DIR.rglob("*.md")):
        if md_file.name.startswith("_"):
            continue
        parsed = parse_profile(md_file)
        if parsed:
            slug = parsed["slug"]
            if slug in seen_slugs:
                raise RuntimeError(
                    f"Duplicate slug '{slug}': {seen_slugs[slug]} and {md_file.relative_to(ROOT)}"
                )
            seen_slugs[slug] = md_file.relative_to(ROOT)
            if parsed["is_router"]:
                parsed["system_prompt"] = f"{parsed['system_prompt']}\n\n{ROUTER_DIRECTIVE}"
            parsed["system_prompt"] = apply_user_context(
                parsed["system_prompt"], args.user_name.strip(), args.pronouns.strip()
            )
            base_model = resolve_base_model(parsed["work_tags"], args.base_model)
            parsed["base_model"] = base_model
            model_counts[base_model] += 1
            profiles.append(parsed)
        else:
            skipped.append(md_file.relative_to(ROOT))

    if skipped:
        raise RuntimeError(f"Failed to parse profiles: {skipped}")

    # 1. Open WebUI Prompts JSON
    openwebui_dir = EXPORTS_DIR / "openwebui"
    openwebui_dir.mkdir(parents=True, exist_ok=True)

    prompts_json = [
        {
            "command": f"/{p['slug']}",
            "title": f"{p['name']} ({format_media_label(p['rel_dir'])})",
            "content": p["system_prompt"],
        }
        for p in profiles
    ]
    (openwebui_dir / "prompts.json").write_text(
        json.dumps(prompts_json, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    # 2. Open WebUI Models JSON (all + dedicated routers.json)
    models_json = [build_model_entry(p) for p in profiles]
    (openwebui_dir / "models.json").write_text(
        json.dumps(models_json, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    routers_json = [build_model_entry(p) for p in profiles if p["is_router"]]
    (openwebui_dir / "routers.json").write_text(
        json.dumps(routers_json, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    # 3. Ollama Modelfiles (clean rebuild so moved folders don't leave stale files)
    ollama_dir = EXPORTS_DIR / "ollama"
    if ollama_dir.exists():
        shutil.rmtree(ollama_dir)

    for p in profiles:
        target_dir = ollama_dir / p["rel_dir"]
        target_dir.mkdir(parents=True, exist_ok=True)
        escaped_system = p["system_prompt"].replace('"""', '\\"\\"\\"')
        modelfile = (
            f"FROM {p['base_model']}\n\n"
            f'SYSTEM """\n{escaped_system}\n"""\n'
        )
        (target_dir / f"{p['slug']}.Modelfile").write_text(modelfile, encoding="utf-8")

    print(
        f"Exported {len(profiles)} profiles ({len(routers_json)} routers, "
        f"mode: {args.base_model}, user: {args.user_name or 'none'}) to {EXPORTS_DIR.relative_to(ROOT)}/"
    )
    for model, count in sorted(model_counts.items()):
        print(f"  {model}: {count}")


if __name__ == "__main__":
    main()
