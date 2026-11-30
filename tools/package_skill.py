"""Build a local preview ZIP from an explicit allowlist. Never publish or upload."""
import argparse
import hashlib
import stat
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "technical-author"
FILES = (
    "SKILL.md",
    "references/modes.md", "references/workflow.md", "references/outputs.md",
    "references/voice.md", "references/voice-calibration.md", "references/voice-feedback.md",
    "references/writing.md", "references/humanization.md", "references/anti-patterns.md",
    "references/research.md", "references/fact-checking.md", "references/citation-integrity.md",
    "references/code-validation.md", "references/argumentation.md", "references/editorial.md",
    "references/publishing.md",
    "assets/templates/article-brief.md", "assets/templates/verification-report.md",
    "assets/templates/author-profile.md", "assets/templates/tutorial.md",
    "assets/templates/architecture.md", "assets/templates/comparison.md",
    "assets/templates/opinion.md", "assets/templates/editorial-report.md",
    "assets/templates/publishing-checklist.md",
)

def read_entries(source, names):
    """Read an allowlist, rejecting links/reparse points before opening files."""
    source = Path(source).absolute()
    entries = []
    for name in sorted(names):
        if Path(name).is_absolute() or ".." in Path(name).parts:
            raise ValueError(f"Unsafe package entry: {name}")
        path = source / name
        components = [source, path, *[source / parent for parent in Path(name).parents]]
        for component in components:
            try:
                attrs = component.lstat()
            except FileNotFoundError as exc:
                raise ValueError(f"Missing package entry: {name}") from exc
            if stat.S_ISLNK(attrs.st_mode) or getattr(attrs, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
                raise ValueError(f"Link/reparse point not permitted: {name}")
        if not path.is_file() or not path.resolve().is_relative_to(source.resolve()):
            raise ValueError(f"Missing or unsafe package entry: {name}")
        entries.append((name, path.read_bytes()))
    return entries


def write_archive(entries, destination):
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(destination, "x") as archive:
        for name, data in sorted(entries):
            info = ZipInfo(f"technical-author/{name}", date_time=(1980,1,1,0,0,0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    return hashlib.sha256(destination.read_bytes()).hexdigest()


def build(source, destination, license_path=ROOT / "LICENSE"):
    source = Path(source)
    destination = Path(destination)
    if source.resolve() in destination.resolve().parents:
        raise ValueError("Unsafe source or output location")
    entries = read_entries(source, FILES)
    license_path = Path(license_path)
    license_data = read_entries(license_path.parent, (license_path.name,))[0][1]
    entries.append(("LICENSE", license_data))
    return write_archive(entries, destination)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist" / "technical-author-preview.zip")
    args = parser.parse_args()
    digest = build(SKILL, args.output)
    print(f"Local preview: {args.output}\nSHA256: {digest}\nFiles: {len(FILES) + 1} (including LICENSE)")
    print("Inspect all contents before sharing. No upload or publication performed.")

if __name__ == "__main__":
    main()
