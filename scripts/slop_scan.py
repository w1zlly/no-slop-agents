#!/usr/bin/env python3
"""Heuristic scan of UI source files for generic or broken interface patterns.

Usage: slop_scan.py [--strict] [--json] PATH [PATH ...]

Exit code: 0 clean enough, 1 FAIL found (with --strict: WARN too),
2 wrong arguments, missing path or nothing to scan.
A comment containing "slop-ignore" on a line silences that line.
Standard library only, Python 3.8+.
"""
import argparse
import bisect
import colorsys
import json
import os
import re
import sys

EXTS = {".html", ".htm", ".css", ".scss", ".less", ".js", ".jsx", ".ts",
        ".tsx", ".vue", ".svelte", ".astro"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", "out", ".next", ".nuxt",
             ".svelte-kit", "coverage", "vendor", ".agents", ".claude"}
FIXTURE = re.compile(
    r"\.(test|spec|stories)\.|(^|[/\\])(__tests__|__mocks__|fixtures?)[/\\]")

# Attribute area of a tag: quoted strings and {expressions} may contain ">".
ATTRS = r"""(?:"[^"]*"|'[^']*'|\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}|[^<>{}"'])*"""


def rx(pattern, flags=re.I):
    return re.compile(pattern, flags)


# (level, rule, regex, skipped in test fixtures)
LINE_RULES = [
    ("FAIL", "lorem-ipsum", rx(r"lorem\s+ipsum"), True),
    ("FAIL", "placeholder-identity",
     rx(r"""\b(John|Jane)\s+Doe\b|\bAcme\b|Иван\s+Иванов|ООО\s*[«"]?Ромашка"""), True),
    ("FAIL", "dead-link",
     rx(r"""(?<![\w-])href\s*=\s*\{?\s*["'](#|javascript:[^"']*)["']"""), True),
    ("FAIL", "zoom-disabled",
     rx(r"user-scalable\s*=\s*(no|0)\b|maximum-scale\s*=\s*1(\.0)?(?![\d.])"), False),
    ("WARN", "unproven-metric",
     rx(r"\b\d{1,3}(,\d{3})+\+|\b\d+[KM]\+(?!\w)|\b99\.9+%"), True),
    ("WARN", "hype-copy",
     rx(r"\b(revolutioni[sz]e|unleash|supercharge|seamless(ly)?|next[- ]gen(eration)?"
        r"|game[- ]chang\w+)\b|революционн|нового поколения|бесшовн"), True),
    ("WARN", "transition-all", rx(r"\btransition-all\b|transition\s*:\s*all\b"), False),
    ("WARN", "default-gradient",
     rx(r"\b(from|via|to)-(purple|violet|indigo|fuchsia|pink)-\d{2,3}\b"), False),
    ("WARN", "gradient-text", rx(r"\bbg-clip-text\b|background-clip\s*:\s*text"), False),
    ("WARN", "heavy-shadow", rx(r"\bshadow-2xl\b"), False),
]
OUTLINE = rx(r"outline\s*:\s*(none|0)(?![\w.])|\boutline-none\b")
REPLACEMENT = rx(r"focus-visible:|focus:ring")

EMPTY_HANDLER = rx(
    r"(?<![\w-])on[A-Z]\w*\s*=\s*\{\s*(?:(?:\([^()]*\)|\w+)\s*=>\s*"
    r"(?:\{\s*\}|null\b|undefined\b)|function\s*\([^()]*\)\s*\{\s*\})\s*\}"
    r"""|(?<![\w-])(?i:onclick|onsubmit|@click|@submit)\s*=\s*(?:""|'')""", 0)
IMG = rx(r"<img\b" + ATTRS + ">")
ALT = rx(r"(?<![\w-])alt(?![\w-])|\{\s*\.\.\.|v-bind\s*=")
DIV = rx(r"<(?:div|span)\b" + ATTRS + ">")
CLICK = rx(r"(?<![\w-])(onClick|@click|on:click)\b")
BUTTONISH = rx(r"""(?<![\w-])role\s*=\s*["']button["']""")
GRADIENT = rx(r"(?:linear|radial|conic)-gradient\((?:[^()]|\([^()]*\))*\)")
HEX = rx(r"#(?:[0-9a-f]{6}|[0-9a-f]{3})\b")
NAMED = rx(r"\b(purple|violet|indigo|fuchsia|magenta|deeppink|hotpink)\b")


def is_purple(code):
    digits = code[1:]
    if len(digits) == 3:
        digits = "".join(c * 2 for c in digits)
    r, g, b = (int(digits[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hue, light, sat = colorsys.rgb_to_hls(r, g, b)
    return 240 <= hue * 360 <= 340 and sat >= 0.4 and 0.2 <= light <= 0.85


def scan_text(path, text):
    """Return findings as (line_number, level, rule, snippet)."""
    lines = text.split("\n")
    starts = [0]
    for line in lines:
        starts.append(starts[-1] + len(line) + 1)
    fixture = bool(FIXTURE.search(path))
    found = []

    def line_of(offset):
        return bisect.bisect_right(starts, offset)

    def add(level, rule, first, last=None):
        if any("slop-ignore" in ln for ln in lines[first - 1:last or first]):
            return
        found.append((first, level, rule, lines[first - 1].strip()[:100]))

    for number, line in enumerate(lines, 1):
        if len(line) > 2000:  # most likely minified
            continue
        for level, rule, pattern, skip in LINE_RULES:
            if not (skip and fixture) and pattern.search(line):
                add(level, rule, number)
        if OUTLINE.search(line) and not REPLACEMENT.search(line):
            add("WARN", "focus-outline-removed", number)

    def add_match(level, rule, match):
        add(level, rule, line_of(match.start()), line_of(match.end() - 1))

    if not fixture:
        for match in EMPTY_HANDLER.finditer(text):
            add_match("FAIL", "empty-handler", match)
    for match in IMG.finditer(text):
        if not ALT.search(match.group(0)):
            add_match("WARN", "img-without-alt", match)
    for match in DIV.finditer(text):
        tag = match.group(0)
        if CLICK.search(tag) and not BUTTONISH.search(tag):
            add_match("WARN", "clickable-non-button", match)
    for match in GRADIENT.finditer(text):
        value = match.group(0)
        if NAMED.search(value) or any(is_purple(c) for c in HEX.findall(value)):
            add_match("WARN", "default-gradient", match)
    return sorted(set(found))


def collect(paths):
    """Return (files, missing_paths)."""
    files, missing = [], []
    for path in paths:
        if os.path.isfile(path):
            files.append(path)
        elif os.path.isdir(path):
            for root, dirs, names in os.walk(path):
                dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
                for name in sorted(names):
                    ext = os.path.splitext(name)[1].lower()
                    if ext in EXTS and ".min." not in name:
                        files.append(os.path.join(root, name))
        else:
            missing.append(path)
    return files, missing


def main(argv=None):
    parser = argparse.ArgumentParser(description="Scan UI files for slop patterns.")
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--strict", action="store_true", help="WARN also fails")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args(argv)

    for stream in (sys.stdout, sys.stderr):  # Windows consoles and pipes
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")

    files, missing = collect(args.paths)
    if missing or not files:
        what = "Path not found: " + ", ".join(missing) if missing else "No UI files found"
        print(what, file=sys.stderr)
        return 2

    results = []
    for path in files:
        with open(path, encoding="utf-8", errors="replace") as handle:
            text = handle.read()
        for number, level, rule, snippet in scan_text(path, text):
            results.append({"file": path, "line": number, "level": level,
                            "rule": rule, "snippet": snippet})

    fails = sum(r["level"] == "FAIL" for r in results)
    warns = len(results) - fails
    if args.json:
        print(json.dumps({"scanned": len(files), "fail": fails, "warn": warns,
                          "findings": results}, ensure_ascii=False, indent=2))
    else:
        for r in results:
            print("{file}:{line}: {level} {rule}: {snippet}".format(**r))
        print(f"Scanned {len(files)} file(s): {fails} FAIL, {warns} WARN")
    return 1 if fails or (args.strict and warns) else 0


if __name__ == "__main__":
    sys.exit(main())
