"""Validate this repository's local distribution profile and build a preview ZIP.

Offline repository checks only, not a general schema validator or host runtime test.
No install, agent invocation, submission, telemetry, upload or publication.
"""
import argparse
import json
import re
from pathlib import Path

from package_skill import FILES, ROOT, read_entries, write_archive
from validation import check_skill

SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
MANIFEST_FIELDS = {"name", "description", "version", "author", "repository", "license"}
PLUGIN_FILES = ("plugin.json", ".claude-plugin/plugin.json", "LICENSE") + tuple(
    "skills/technical-author/" + name for name in FILES
)


def load_object(root, name):
    data = read_entries(root, (name,))[0][1].decode("utf-8")
    result = json.loads(data)
    if not isinstance(result, dict):
        raise ValueError(f"{name}: expected an object")
    return result


def validate(root=ROOT):
    """Enforce the deliberately minimal skills-only profile documented in DISTRIBUTION.md."""
    root = Path(root)
    portable = load_object(root, "plugin.json")
    claude = load_object(root, ".claude-plugin/plugin.json")
    for label, manifest, fields in (
        ("plugin.json", portable, MANIFEST_FIELDS | {"$schema"}),
        (".claude-plugin/plugin.json", claude, MANIFEST_FIELDS),
    ):
        if set(manifest) != fields:
            raise ValueError(f"{label}: fields differ from the local skills-only profile")
        for field in MANIFEST_FIELDS - {"author"}:
            if not isinstance(manifest[field], str) or not manifest[field].strip():
                raise ValueError(f"{label}: invalid {field}")
        author = manifest["author"]
        if not isinstance(author, dict) or set(author) != {"name"} or not isinstance(author["name"], str) or not author["name"].strip():
            raise ValueError(f"{label}: expected author.name only")
    if portable["$schema"] != SCHEMA:
        raise ValueError("Unsupported portable schema identifier")
    if any(portable[key] != claude[key] for key in MANIFEST_FIELDS):
        raise ValueError("Portable and Claude metadata differ")
    if portable["name"] != "technical-author" or portable["license"] != "MIT":
        raise ValueError("Expected technical-author identity and MIT license")
    if not re.fullmatch(r"\d+\.\d+\.\d+", portable["version"]):
        raise ValueError("Expected the existing numeric preview version")

    # Read the complete allowlist before check_skill follows Markdown links.
    entries = dict(read_entries(root, PLUGIN_FILES))
    errors = check_skill(root / "skills" / "technical-author")
    if errors:
        raise ValueError("; ".join(errors))
    header = entries["skills/technical-author/SKILL.md"].decode("utf-8").replace("\r\n", "\n").split("---", 2)[1]
    version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', header, re.M)
    if not version or version.group(1) != portable["version"]:
        raise ValueError("Skill and plugin preview versions differ")
    if not entries["LICENSE"].startswith(b"MIT License\n"):
        # read_bytes preserves CRLF on Windows checkouts.
        if not entries["LICENSE"].startswith(b"MIT License\r\n"):
            raise ValueError("Missing MIT license heading")

    catalog = load_object(root, ".claude-plugin/marketplace.json")
    if set(catalog) != {"name", "owner", "description", "plugins"}:
        raise ValueError("Marketplace fields differ from the local catalog profile")
    if catalog["name"] != "technical-author-marketplace" or catalog["owner"] != portable["author"]:
        raise ValueError("Marketplace identity or owner mismatch")
    if not isinstance(catalog["description"], str) or not catalog["description"].strip():
        raise ValueError("Missing marketplace description")
    # Only the repository root is an authorized source; no duplicate components.
    if catalog["plugins"] != [{"name": portable["name"], "source": "./"}]:
        raise ValueError("Expected one plugin sourced from ./, relative to marketplace root")
    return portable


def build(root, destination):
    root, destination = Path(root), Path(destination)
    if (root / "skills").resolve() in destination.resolve().parents:
        raise ValueError("Output must be outside the canonical skills directory")
    validate(root)
    return write_archive(read_entries(root, PLUGIN_FILES), destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("validate", "package"))
    parser.add_argument("--output", type=Path, default=ROOT / "dist" / "technical-author-plugin-preview.zip")
    args = parser.parse_args()
    try:
        if args.operation == "validate":
            manifest = validate()
            print(f"Local distribution profile passed: {manifest['name']} {manifest['version']}")
        else:
            digest = build(ROOT, args.output)
            print(f"Local plugin preview: {args.output}\nSHA256: {digest}\nFiles: {len(PLUGIN_FILES)}")
        print("Release hold remains. Host runtime and marketplace acceptance are unverified.")
    except (OSError, ValueError, UnicodeError) as exc:
        parser.exit(1, f"Distribution check failed: {exc}\n")


if __name__ == "__main__":
    main()
