"""Extract fenced code and inspect simple explicit citation markers offline."""
import argparse
import json
import re
from pathlib import Path

def extract_code(text):
    snippets = []
    fence = None
    for line_no, line in enumerate(text.splitlines(), 1):
        if fence is None:
            match = re.match(r"^ {0,3}(`{3,}|~{3,})\s*(.*?)$", line)
            if match:
                marker, info = match.groups()
                fence = (marker, info, line_no, [])
        else:
            marker, info, start, body = fence
            if re.fullmatch(r" {0,3}" + re.escape(marker[0]) + "{" + str(len(marker)) + r",}[ \t]*", line):
                snippets.append({"id": f"snippet-{len(snippets)+1}", "language": info.split()[0] if info else "", "start_line": start, "end_line": line_no, "code": "\n".join(body), "closed": True})
                fence = None
            else:
                body.append(line)
    if fence:
        marker, info, start, body = fence
        snippets.append({"id": f"snippet-{len(snippets)+1}", "language": info.split()[0] if info else "", "start_line": start, "end_line": len(text.splitlines()), "code": "\n".join(body), "closed": False})
    return snippets

def check_citations(text):
    # Explicit optional convention: [cite:S1] and [source:S1]: URL.
    # This is not a general Markdown citation parser or an entailment check.
    lines = text.splitlines()
    for snippet in extract_code(text):
        for i in range(snippet["start_line"]-1, snippet["end_line"]):
            lines[i] = ""
    clean = "\n".join(lines)
    used = set(re.findall(r"\[cite:([A-Za-z0-9_-]+)\]", clean))
    definitions = re.findall(r"^\[source:([A-Za-z0-9_-]+)\]:\s+(\S+)", clean, re.M)
    ids = [ident for ident, _ in definitions]
    defined = set(ids)
    return {"missing": sorted(used-defined), "unused": sorted(defined-used), "duplicate": sorted({x for x in ids if ids.count(x)>1}), "citation_count": len(used), "scope": "explicit marker structure only; links and source meaning not verified"}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["extract-code", "check-citations"])
    parser.add_argument("article", type=Path)
    args = parser.parse_args()
    text = args.article.read_text(encoding="utf-8")
    result = extract_code(text) if args.operation == "extract-code" else check_citations(text)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if args.operation == "check-citations":
        return int(bool(result["missing"] or result["duplicate"]))
    return int(any(not item["closed"] for item in result))

if __name__ == "__main__":
    raise SystemExit(main())
