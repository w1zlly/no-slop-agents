# Audit mode

Review without editing. The output is a short, prioritized list someone can act on.

## Procedure

1. Establish the screen's job and the project's existing system before judging it.
2. View at about 360, 768 and 1280px, and in each theme. Without rendering, audit the code and say so.
3. Operate the main path, then break it: empty data, failed request, long strings, double click, keyboard only, 200% zoom.
4. Run `scripts/slop_scan.py` and confirm each hit in context before reporting it.

## Severity

- **P0 Blocker:** task cannot be completed, data can be lost, content is fabricated or deceptive.
- **P1 Major:** accessibility failure, missing error state, broken layout at a common width.
- **P2 Minor:** inconsistency, weak hierarchy, unclear copy.
- **P3 Polish:** optional. Report at most three.

## Finding format

```
1. [P1] Where (screen, element, file:line)
   Problem: what happens, and to whom
   Evidence: measured value, screenshot or reproduction step
   Fix: the smallest change that solves it
```

Order by severity. Merge findings with one root cause. Report "I would have chosen differently" only if you can name the user harm. Mention what works and should not be changed, in one or two lines.

## Verdict

- **PASS:** no P0 or P1, and the screen was rendered and operated.
- **REVISE:** any P0 or P1 that can be fixed, or rendering was impossible.
- **ESCALATE:** resolving a P0 or P1 needs a decision or information you do not have.
