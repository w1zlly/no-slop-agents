---
name: no-slop-agents
description: UI/UX quality contract against generic AI-looking interfaces. Use whenever you create, edit, restyle or review anything a person sees (page, component, screen, dashboard, form, modal, landing page, app or game UI, CSS, UI copy), even if the request only says "add a button", "make it nicer", "fix the layout" or "check the frontend". Covers context-specific design, honest content, complete states, accessibility, responsive behaviour and an evidence-based PASS / REVISE / ESCALATE audit.
---

# no-slop-agents

Goal: an interface that looks chosen for this product and this user, works in every state, and is proven to work, not assumed to.

## 0. Precedence

When rules collide, the higher line wins:

1. **Floor:** honesty (section 2) and accessibility (section 7). A style request never lowers it. If asked to, say what breaks, offer the closest compliant option, and `ESCALATE` if the user insists.
2. **The user's explicit request.**
3. **The project's existing system:** tokens, theme, component library, patterns.
4. **The defaults in this file.**

So a purple brand stays purple. Style rules here stop unchosen defaults; they do not overrule real decisions.

## 1. Before writing code

1. **Read the project.** Find the theme, tokens, shared components and two or three neighbouring screens. Reuse before creating. Add no dependency for something the project already does.
2. **Name the job** in one line: who uses this screen, to do what, how often, on which device.
3. **For a new screen or redesign, write a short plan:** primary action, content in priority order, layout per width, type, color roles, states. Then ask: *would I produce the same plan for an unrelated product?* If yes, change the generic parts using the product's own vocabulary, data and materials.
4. **Ask only if a wrong guess would be expensive** (brand, destructive behaviour, legal or payment copy). Otherwise state the assumption and continue.

Keep the change inside the task. Do not restyle screens you were not asked to touch.

## 2. Hard bans

- **Fabricated proof:** metrics, reviews, testimonials, logos, clients, prices, dates, "John Doe", "Acme", lorem ipsum. If real content is missing, use a visibly marked placeholder such as `[price]` and list it at delivery. Labelled fixtures in tests and stories are fine.
- **Dead controls:** every button, link, input, filter, tab and menu item does what its label says. Otherwise remove it. No `href="#"`, empty handlers or fake export.
- **Fake behaviour:** no `setTimeout` posing as a request, no success message before success, no invented progress.
- **Dark patterns:** no preselected paid options, fake urgency, hidden costs or a cancel path harder than the signup path.

## 3. Slop signals

Each needs a reason from the brief or the existing system. "Looks modern" and "fills space" are not reasons.

**Color and effects:** purple-to-pink gradients, gradient headline text, neon glows, radial blur blobs, glass on ordinary content, large soft shadows.

**Layout:** hero inside an internal tool; three identical icon-title-text cards; cards inside cards; everything centered; one radius and one shadow on every element; a row of big-number stat tiles nobody acts on; numbered markers on things that are not a sequence.

**Type and copy:** tracked uppercase eyebrow above each heading; one accented word in a headline; emoji as icons; "Revolutionize", "Unleash", "Supercharge", "Seamless", "Next-gen"; a subtitle that repeats its title.

**Motion:** fade-and-slide on every section, hover lift on every card, idle floating, bouncy springs.

**The second-order trap:** removing the above and shipping near-black, hairline cards and one bright accent is also a template. So is cream, serif and terracotta. Replacing one default with another does not pass.

Purpose test for any border, shadow, card, badge or effect: **what does the user lose if it is removed?** If nothing, remove it. Try spacing, alignment and type before adding a box.

## 4. Match the surface

| Surface | Optimize for | Avoid |
|---|---|---|
| Dashboard, admin, internal tool | Scanning and repeat speed: dense but aligned data, real filters and sorting, persistent navigation | Marketing copy, heroes, decorative charts |
| Landing, marketing | One idea per section, the real product shown, one primary action | Abstract shapes instead of product, unproven claims |
| Form, checkout, settings | Error prevention and completion: one column, clear grouping | Placeholder used as label, surprise steps |
| Mobile app screen | Thumb reach, platform conventions, safe areas | Hover-only actions, desktop tables squeezed down |
| Game HUD, overlay | Glanceable priority info, readable over moving scenes | Web-page layouts, covering the play area |

## 5. Visual system (only where the project has none)

- **Tokens first.** Name colors by role (`surface`, `text`, `text-muted`, `border`, `control-border`, `accent`, `danger`, `success`). No scattered literals.
- **Color:** choose from the product's subject. Neutrals carry the screen; accent marks action and selection. Status never relies on color alone.
- **Spacing:** one scale (4, 8, 12, 16, 24, 32, 48, 64). Related items sit closer than unrelated ones.
- **Type:** up to two families, 4 to 6 sizes, body at least 16px in reading contexts, line height about 1.5 for body and 1.1 to 1.25 for headings, lines of 45 to 80 characters. Check the font has the glyphs of every UI language. Negative tracking only on large headings, checked by eye. `tabular-nums` for aligned or changing numbers.
- **Shape and depth:** radius and shadow reflect hierarchy. Shadows mean "floats above". Decorative hairlines may be faint; a border that is the only way to find a control needs 3:1.
- **Themes:** if both light and dark exist, check both.
- **Motion:** only to show cause and effect; 120 to 250ms, `transform` and `opacity`, no `transition: all`, honour `prefers-reduced-motion`.

## 6. States and behaviour

Go through this list for every view and action; build the ones that can actually happen.

| State | Requirement |
|---|---|
| Loading | Keeps layout stable; no flash for instant responses |
| Empty | Says why it is empty and gives one next step. "No results" differs from "nothing yet" and offers to clear filters |
| Error | What failed, what to do, a retry; user input is preserved |
| Partial / stale / offline | Shows what is available and marks what is not current |
| Pending action | Blocks double submit and shows progress on the control |
| Success | Confirms the result where the user is looking |
| Disabled / no permission | The reason is discoverable |
| Extreme content | 0, 1 and thousands of items; very long and unbroken strings; missing image; large numbers |

- **Destructive actions:** prefer undo; otherwise confirm and name exactly what will be lost.
- **Forms:** visible labels, correct `type` and `autocomplete`, paste allowed, errors next to the field and announced, focus moved to the first error on submit. Client checks never replace server checks.
- **Copy:** plain verbs. A button names its result ("Delete project", not "OK"). One term per concept from button to toast. Match the interface language and format dates, numbers and plurals by locale.

## 7. Accessibility floor (WCAG 2.2 AA)

- Text contrast 4.5:1; 3:1 for large text (24px and up, or about 18.7px bold and up). Control boundaries, meaningful icons and focus indicators 3:1. Check hover, focus, error and placeholder text, in every theme.
- Native elements first: `button` for actions, `a` for navigation. ARIA only where HTML cannot do it.
- Everything works by keyboard in a logical order with a visible `:focus-visible`, not hidden behind sticky bars.
- Dialogs move focus in, keep it there, close on `Escape` and return it to the trigger.
- Every control has an accessible name; images have `alt` (empty if decorative); async results are announced.
- Targets: aim for 44x44px on touch; never below 24x24px without the spacing WCAG allows.
- Reflows at 320px wide and survives 200% zoom. Never disable zoom. Dragging has a non-drag alternative.

## 8. Performance that users see

Reserve space for images and async content. Size and lazy-load offscreen media. Paginate or virtualize long lists. Add no heavy library or font weight for one effect.

## 9. Delivery gate

Do this before saying the task is done.

1. **Run** the project's build, lint and tests that cover the change.
2. **Scan** changed UI files: `python3 scripts/slop_scan.py path/to/files` (path relative to this skill's folder; on Windows use `python`; if Python is missing, say so under "Not verified"). Fix every `FAIL`; fix or justify every `WARN`. A clean scan is not a pass, it only catches text patterns.
3. **Look** at the rendered screen, if tooling allows, at about 360, 768 and 1280px. Screenshot, find the weakest thing, fix it.
4. **Operate** it: main path, one error path, keyboard only.
5. **Report** in this form, briefly and in the user's language:

```
Verdict: PASS | REVISE | ESCALATE
Checked: <what was actually run or viewed, and the result>
Not verified: <what and why>
Placeholders / assumptions: <list or none>
```

- **PASS:** no known violation, and the main path was exercised in a rendered UI.
- **REVISE:** a fixable violation remains, or the UI could not be rendered. Fix what you can before reporting.
- **ESCALATE:** a user decision, missing content or access, or a conflict with section 0 blocks completion. State the question.

Never report a check you did not perform. Reading code is not viewing a screen.

## Audit mode

When asked to review rather than build, read `references/audit.md` and do not edit files unless asked.
