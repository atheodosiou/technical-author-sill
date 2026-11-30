"""Offline structural checks; no network access or execution of article code."""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "technical-author"

def markdown_files(root):
    return sorted(root.rglob("*.md"))

def links(path):
    # Deliberately supports simple inline Markdown links, not a full parser.
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"(?ms)^ {0,3}(`{3,}|~{3,}).*?^ {0,3}\1[ \t]*$", "", text)
    return re.findall(r"\]\(([^\s()]+)\)", text)

def check_links(root):
    errors = []
    for path in markdown_files(root):
        for target in links(path):
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            dest = (path.parent / unquote(parsed.path)).resolve()
            if not dest.is_relative_to(root.resolve()) or not dest.exists():
                errors.append(f"{path}: invalid local link {target}")
    return errors

def check_skill(root):
    errors = []
    entry = root / "SKILL.md"
    if not entry.is_file():
        return ["Missing SKILL.md"]
    text = entry.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not match:
        return ["Missing frontmatter"]
    # Checks the repository's deliberately simple scalar YAML subset only.
    header = match.group(1)
    name = re.search(r"^name: ([a-z0-9-]+)$", header, re.M)
    desc = re.search(r"^description: (.+)$", header, re.M)
    if not name or name.group(1) != root.name or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name.group(1)) or len(name.group(1)) > 64:
        errors.append("Invalid skill name")
    if not desc or not 1 <= len(desc.group(1).strip()) <= 1024:
        errors.append("Missing or oversized description")
    if not re.search(r'^  version: "\d+\.\d+\.\d+"$', header, re.M):
        errors.append("Missing preview version")
    errors.extend(check_links(root))
    return errors

def load_cases(root):
    cases = []
    seen = set()
    files = sorted(root.glob("*-cases.json"))
    if not files:
        raise ValueError("No evaluation datasets")
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or data.get("schemaVersion") != 1 or not isinstance(data.get("cases"), list) or not data["cases"]:
            raise ValueError(f"{path}: invalid dataset")
        for case in data["cases"]:
            if not isinstance(case, dict):
                raise ValueError(f"{path}: invalid case")
            ident = case.get("id")
            if not isinstance(ident, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", ident) or ident in seen:
                raise ValueError(f"{path}: invalid or duplicate ID {ident}")
            if not isinstance(case.get("prompt"), str) or not case["prompt"].strip():
                raise ValueError(f"{ident}: missing prompt")
            expected = case.get("expected")
            if not isinstance(expected, dict):
                raise ValueError(f"{ident}: missing expectations")
            for key in ("must", "mustNot"):
                values = expected.get(key)
                if not isinstance(values, list) or not values or not all(isinstance(x, str) and x.strip() for x in values):
                    raise ValueError(f"{ident}: invalid {key}")
                if len(set(values)) != len(values):
                    raise ValueError(f"{ident}: duplicate {key}")
            if "mode" in expected and (not isinstance(expected["mode"], str) or not expected["mode"].strip()):
                raise ValueError(f"{ident}: invalid mode")
            env = case.get("environment", {})
            if not isinstance(env, dict) or any(type(v) is not bool for v in env.values()):
                raise ValueError(f"{ident}: invalid environment")
            seen.add(ident)
            cases.append(case)
    return cases

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("check", choices=["all", "skill", "evals", "links"])
    args = parser.parse_args()
    errors = []
    try:
        if args.check in ("all", "skill"):
            errors.extend(check_skill(SKILL))
        if args.check == "links":
            errors.extend(check_links(SKILL))
        if args.check in ("all", "evals"):
            print(f"Evaluation fixtures: {len(load_cases(ROOT / 'evals'))}")
    except (OSError, ValueError, UnicodeError) as exc:
        errors.append(str(exc))
    for error in errors:
        print(error, file=sys.stderr)
    print("FAILED" if errors else "Structural checks passed (not behavioral verification)")
    return bool(errors)

if __name__ == "__main__":
    sys.exit(main())
