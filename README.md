# no-slop-agents

A UI/UX quality contract and skill for **Claude Code** and **Codex** against generic AI-looking interfaces, dead controls, and fabricated data.

## What It Covers

- **Full design & motion freedom:** Flagship studio choreography, scroll-linked transitions, and optional scroll-scrubbed 3D/WebGL scenes with honest fallbacks.
- **Rich non-slop palettes:** `60–30–10` balance and product-matched color systems without forced dark mode or neon slop.
- **Hard bans on slop & fakes:** Blocks invented metrics, placeholder brands, dead buttons/links, fake async states, leaked config identifiers (`GAMES_CONFIG`), and blank placeholder boxes.
- **Complete states & WCAG 2.2 AA:** Enforces loading, empty, missing-media, error, and extreme-content states alongside contrast, keyboard navigation, and zoom/reflow checks.
- **Evidence-based delivery gate:** Requires checking the rendered UI and reporting an honest `PASS`, `REVISE`, or `ESCALATE` verdict.

## Repository Structure

```text
no-slop-agents/
├── SKILL.md               # Main UI/UX quality contract
├── install.py             # Installer for Claude Code and Codex
├── scripts/slop_scan.py   # Static text-pattern scanner
├── references/audit.md    # Read-only audit checklist
├── evals/evals.json       # Before/after evaluation prompts
├── tests/                 # Unit tests for the package
└── LICENSE                # MIT
```
