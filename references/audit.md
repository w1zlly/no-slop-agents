# no-slop-agents — Audit Mode Checklist

When asked to review rather than build, **do not edit files** unless explicitly instructed. Inspect the code and rendered UI (if available), then return a concise verdict.

## 1. Honesty & Content Integrity
- [ ] No fabricated metrics, downloads, reviews, testimonials, logos, or placeholder names (`Acme`, `John Doe`, `lorem ipsum`).
- [ ] Every CTA matches real availability (no `Download` button when builds/releases are `0`).
- [ ] No dead `href="#"` links, empty click handlers, or fake async `setTimeout` success states.
- [ ] No leaked internal identifiers (`GAMES_CONFIG`, `MOCK_DATA`) in user-facing headings/copy.

## 2. Visual Craft & Design Freedom
- [ ] Aesthetic clearly fits the product's actual subject and audience (not a generic unchosen template).
- [ ] No unmotivated purple/pink gradients, neon glows, floating blur blobs, or glass blur on plain content cards.
- [ ] No blank broken rectangles for missing media — labeled states such as `Screenshot pending` are used instead.
- [ ] No unactionable rows of `0` stat counters.

## 3. States & UX Completeness
- [ ] Loading, empty (`nothing yet` vs `no results`), missing-media, error, pending, and success states are handled where applicable.
- [ ] Destructive actions offer undo or explicit confirmation.
- [ ] Forms have visible labels, proper `type`/`autocomplete`, and inline error feedback.

## 4. Accessibility (WCAG 2.2 AA)
- [ ] Text contrast ≥ 4.5:1 (≥ 3:1 large text), control boundaries & focus rings ≥ 3:1.
- [ ] Native `button` / `a` semantics, logical keyboard order, visible `:focus-visible`.
- [ ] Dialogs trap focus, close on `Escape`, and restore focus to the trigger.
- [ ] Reflows cleanly at ~320–360px and survives 200% zoom.

## 5. Verdict Format

```
Verdict: PASS | REVISE | ESCALATE
Checked: <what was actually inspected/run>
Not verified: <what could not be verified and why>
Findings: <prioritized list with file:line if known>
```
