#!/usr/bin/env python3
"""Static text-pattern scanner for common AI-slop UI issues."""

import argparse
import json
import re
import sys
from pathlib import Path

TEXT_EXTENSIONS = {".html", ".htm", ".css", ".scss", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte", ".astro"}

RULES = [
    {
        "id": "dead-href-hash",
        "severity": "FAIL",
        "pattern": r'href\s*=\s*["\']#["\']',
        "message": "Dead placeholder link href='#'. Wire a real destination or remove it.",
    },
    {
        "id": "lorem-ipsum",
        "severity": "FAIL",
        "pattern": r"\blorem ipsum\b",
        "message": "Lorem ipsum placeholder text found.",
    },
    {
        "id": "fake-brand-acme",
        "severity": "WARN",
        "pattern": r"\b(?:Acme Corp|John Doe|Jane Doe)\b",
        "message": "Generic placeholder name found.",
    },
    {
        "id": "buzzword-copy",
        "severity": "WARN",
        "pattern": r"\b(?:Revolutionize|Unleash|Supercharge|Next-gen)\b",
        "message": "Generic AI marketing buzzword found.",
    },
    {
        "id": "transition-all",
        "severity": "WARN",
        "pattern": r"transition\s*:\s*all\b",
        "message": "Avoid 'transition: all'; animate specific properties like transform/opacity.",
    },
    {
        "id": "leaked-internal-identifier",
        "severity": "WARN",
        "pattern": r">\s*[^<]*\b[A-Z]{2,}_(?:CONFIG|STATE|STORE|DATA|MOCK|FIXTURE)\b[^<]*<",
        "message": "Possible raw internal identifier exposed in user-facing copy.",
    },
    {
        "id": "empty-media-placeholder",
        "severity": "WARN",
        "pattern": r'class(?:Name)?=["\'][^"\']*(?:placeholder|empty-card|media-frame|skeleton-box)[^"\']*["\'][^>]*>\s*</',
        "message": "Empty placeholder container with no visible label/status (e.g. 'Screenshot pending').",
    },
    {
        "id": "purple-pink-gradient",
        "severity": "WARN",
        "pattern": r"linear-gradient\([^)]*(?:purple|violet|fuchsia|#8b5cf6|#a855f7)[^)]*(?:pink|magenta|#ec4899)[^)]*\)",
        "message": "Purple-to-pink gradient detected; confirm it comes from the brand.",
    },
    {
        "id": "emoji-ui-icon",
        "severity": "WARN",
        "pattern": r">\s*[\U0001F680\U0001F525\u2728\u2699\u2705\U0001F4A1\U0001F389]\s*<",
        "message": "Emoji used as a standalone UI icon; replace with a crisp inline SVG.",
    },
    {
        "id": "wireframe-only-3d",
        "severity": "WARN",
        "pattern": r"\bwireframe\s*:\s*true\b",
        "message": "Wireframe-only material detected; prefer shaded PBR multi-part 3D geometry.",
    },
]

COMPILED_RULES = [
    (r, re.compile(r["pattern"], re.IGNORECASE if r["id"] not in ("leaked-internal-identifier", "emoji-ui-icon") else 0))
    for r in RULES
]


def collect_files(target: Path) -> list[Path]:
    if target.is_file():
        return [target]
    if target.is_dir():
        return [
            p for p in sorted(target.rglob("*"))
            if p.is_file() and p.suffix.lower() in TEXT_EXTENSIONS
            and not any(part in {"node_modules", ".git", "dist", "build", ".next"} for part in p.parts)
        ]
    return []


def scan_file(path: Path) -> list[dict]:
    findings = []
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return findings

    for idx, line in enumerate(lines, start=1):
        if "slop-ignore" in line:
            continue
        for rule, regex in COMPILED_RULES:
            if regex.search(line):
                findings.append({
                    "file": str(path),
                    "line": idx,
                    "id": rule["id"],
                    "severity": rule["severity"],
                    "message": rule["message"],
                })
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan UI files for AI-slop text patterns.")
    parser.add_argument("path", help="File or directory to scan")
    parser.add_argument("--strict", action="store_true", help="Treat WARN as failure (exit 1)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    target = Path(args.path)
    if not target.exists():
        print(f"Error: path does not exist: {target}", file=sys.stderr)
        return 2

    files = collect_files(target)
    if not files:
        print(f"Error: no scannable UI files found in {target}", file=sys.stderr)
        return 2

    all_findings = []
    for f in files:
        all_findings.extend(scan_file(f))

    has_fail = any(item["severity"] == "FAIL" for item in all_findings)
    has_warn = any(item["severity"] == "WARN" for item in all_findings)

    if args.json:
        print(json.dumps({"files_scanned": len(files), "findings": all_findings}, indent=2))
    else:
        for item in all_findings:
            print(f"[{item['severity']}] {item['file']}:{item['line']} ({item['id']}) {item['message']}")
        print(f"\nScanned {len(files)} file(s). Findings: {len(all_findings)}")

    if has_fail or (args.strict and has_warn):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
