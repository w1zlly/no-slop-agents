# no-slop-agents

A UI/UX quality contract and skill for **Claude Code** and **Codex** against generic AI-looking interfaces, dead controls, and fabricated data.

## What It Covers

- **Context-first design:** Adapts to the actual surface (dashboard, landing page, form, mobile app, or game HUD) instead of forcing one template everywhere.
- **Hard bans on slop & fakes:** Blocks invented metrics, placeholder brands, dead buttons/links, fake async states, and dark patterns.
- **Complete states & WCAG 2.2 AA:** Enforces loading, empty, error, and extreme-content states alongside contrast, keyboard navigation, and zoom/reflow checks.
- **Evidence-based delivery gate:** Requires checking the rendered UI and reporting an honest `PASS`, `REVISE`, or `ESCALATE` verdict.

## Installation

### Option 1: Without Python (Manual Copy)

Just copy `SKILL.md` (and optionally the whole `no-slop-agents` folder if you want `references/audit.md` and `scripts/slop_scan.py`) into your agent's skills directory:

- **Claude Code:** `~/.claude/skills/no-slop-agents/SKILL.md` (or `.claude/skills/no-slop-agents/SKILL.md` inside a single project)
- **Codex:** `~/.agents/skills/no-slop-agents/SKILL.md` (or `.agents/skills/no-slop-agents/SKILL.md` inside a single project)

Quick download via `curl`:

```bash
# Claude Code (global)
mkdir -p ~/.claude/skills/no-slop-agents && curl -o ~/.claude/skills/no-slop-agents/SKILL.md [https://raw.githubusercontent.com/w1zlly/no-slop-agents/main/SKILL.md](https://raw.githubusercontent.com/w1zlly/no-slop-agents/main/SKILL.md)

# Codex (global)
mkdir -p ~/.agents/skills/no-slop-agents && curl -o ~/.agents/skills/no-slop-agents/SKILL.md [https://raw.githubusercontent.com/w1zlly/no-slop-agents/main/SKILL.md](https://raw.githubusercontent.com/w1zlly/no-slop-agents/main/SKILL.md)
