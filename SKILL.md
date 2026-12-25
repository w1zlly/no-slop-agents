---

name: no-slop-agents

description: UI/UX quality contract against generic AI-looking interfaces, dead controls, and fabricated data. Use whenever you create, edit, restyle, or review anything a person sees (page, component, screen, dashboard, form, modal, landing page, app or game UI, CSS, UI copy), even if the request only says "add a button", "make it nicer", "fix the layout", or "check the frontend". Encourages flagship visual polish and rich, product-matched color palettes while enforcing honest states, complete UX, WCAG 2.2 AA accessibility, and an evidence-based PASS / REVISE / ESCALATE gate.

---



# no-slop-agents



Goal: an interface that looks **sharp, intentional, and visually distinctive** — like a flagship storefront or well-crafted native app with a palette genuinely chosen for this product — while staying completely honest, functional in every state, and verified in the rendered UI.



## 0. Precedence



When rules collide, the higher line wins:



1. **Floor:** honesty (section 2) and accessibility (section 7). A style request never lowers it. If asked to break it, explain what breaks, offer the closest compliant option, and `ESCALATE` if the user insists.

2. **The user's explicit request.**

3. **The project's existing system:** tokens, theme, component library, patterns.

4. **The principles in this file.**



Existing brand decisions always win. These rules eliminate unchosen defaults and fake content; they do not flatten a real design system.



## 1. Visual craft & design direction



You are **not** locked into sterile wireframes, rigid box-grids, or repetitive monochrome templates. Great consumer-facing UI (launchers, storefronts, landing pages, showcases) benefits from:



- **Strong focal hero:** centered or asymmetric high-contrast display headline with tight negative tracking (`-0.02em` to `-0.04em`), concise 1–2 line lead, and generous breathing room.

- **Floating pill navigation:** compact top bar with subtle hairline border and restrained translucent blur (Liquid Glass styling strictly on floating bars, modals, and overlays).

- **Refined controls:** crisp pill or soft-rounded buttons with clear primary/secondary contrast (e.g., solid accent/high-contrast primary + quiet hairline secondary).

- **Quiet structure:** thin `1px` dividers, calm status badges (small dot + clear text), real product/status previews, and `tabular-nums` on numbers, versions, and dates.

- **Deliberate aesthetic:** light, dark, editorial, atmospheric, warm craft, or crisp utility — choose what actually fits the product's world.



Before writing code:

1. **Read the project.** Find existing tokens, theme, shared components, and neighboring screens. Reuse before creating.

2. **Name the job** in one line: who uses this screen, to do what, on which device.

3. **Pick a distinct palette & visual direction** grounded in the product's subject (do not default to the same black + white or black + cobalt template for every project).

4. **Plan briefly:** primary action, hierarchy, layout per width, theme/accent, and real states. Ask: *would I produce the exact same plan for an unrelated product?* If yes, push the visual direction further toward this product's actual world.

5. **Ask only when a wrong guess is expensive** (brand identity, destructive behavior, legal/payment copy). Otherwise state your assumption and proceed.



Keep changes strictly inside the task. Do not restyle unrelated screens.



## 2. Hard bans (Honesty floor)



- **Fabricated proof:** invented metrics, downloads, reviews, testimonials, logos, clients, prices, dates, "John Doe", "Acme", or lorem ipsum. When real content is missing, show a clean honest state (e.g., `Release: TBA`, `Screenshot pending`) or a visibly marked placeholder like `[price]`, and list it at delivery.

- **Dead or dishonest controls:** every button, link, input, filter, tab, and menu item must do what its label says. No `href="#"`, empty handlers, or fake exports. A primary CTA must match real availability: when builds/releases are `0`, label it `Launcher status` or `View catalog` instead of `Download`.

- **Fake async behavior:** no `setTimeout` pretending to be a network call, no success message before success, no invented progress.

- **Dark patterns:** no preselected paid options, fake urgency, hidden costs, or cancel paths harder than signup.

- **Leaked internals:** do not expose raw variable/config names (like `GAMES_CONFIG`) in user-facing copy unless the product is explicitly a developer tool.



## 3. Eliminating AI slop (not visual personality)



Avoid **unmotivated** template tropes:



- **Color & effects:** random purple-to-pink gradients, gradient headline text, neon glows with no product reason, floating radial blur blobs, heavy glass blur on ordinary content cards, muddy oversized shadows.

- **Layout:** hero banners inside internal tools/dashboards; three identical icon-title-text filler cards; cards nested inside cards; unactionable big-number stat strips full of `0`s; numbered badges on non-sequential items; blank broken boxes for missing media.

- **Copy & motion:** tracked uppercase eyebrow stacked above every single heading; one random colored word in a headline; emoji as UI icons; hollow buzzwords ("Revolutionize", "Unleash", "Supercharge", "Seamless", "Next-gen"); subtitles repeating the title; fade-and-slide on every scroll block; bouncy hover lift on every card.



Purpose test for any border, shadow, card, badge, or effect: **what does the user lose (functionally or visually) if it is removed?** If nothing, remove it.



## 4. Match the surface



| Surface | Optimize for | Avoid |

|---|---|---|

| Landing, launcher, showcase | Flagship visual polish, crisp centered/asymmetric hero, floating pill nav, honest status summary, one clear primary action | Sterile wireframes, fake download buttons, abstract blobs instead of product |

| Dashboard, admin, internal tool | Scanning and repeat speed: aligned data, real filters/sorting, persistent nav | Marketing heroes, decorative charts, unactionable KPI strips |

| Form, checkout, settings | Error prevention and completion: clear grouping, fast completion | Placeholder-as-label, surprise steps |

| Mobile app screen | Thumb reach, platform conventions, safe areas | Hover-only actions, cramped desktop tables |

| Game HUD, overlay | Glanceable priority info readable over motion | Web-page layouts, covering the play area |



## 5. Visual system & craft



- **Tokens first:** define colors by semantic role (`canvas`, `surface`, `ink`, `ink-muted`, `border`, `control-border`, `accent`, `accent-muted`, `danger`, `success`, `warning`).

- **60–30–10 balance:** ~60% calm base canvas, ~30% secondary surfaces/borders/text hierarchy, ~10% purposeful accent. Rich color is welcome when anchored by clean contrast.

- **Spacing:** deliberate scale (`4, 8, 12, 16, 24, 32, 48, 64`). Related elements sit closer than unrelated ones.

- **Typography:** 1–2 complementary families, clear size hierarchy (body ≥16px for reading), comfortable line height (~1.5 body, 1.05–1.20 display headings), 45–80ch reading measure, `tabular-nums` for numbers/versions/dates. Verify glyph support for every UI language.

- **Shape & depth:** radius, borders, and shadows reflect elevation consistently. Use hairlines (`1px`) for structure; reserve stronger shadows for floating overlays. Control boundaries that are the sole affordance need 3:1 contrast.

- **Motion:** reinforce spatial continuity and feedback; 120–250ms, `transform`/`opacity`, no `transition: all`, honor `prefers-reduced-motion`.



### 5.1 Palette freedom (rich, product-matched color — zero AI slop)



Do not repeat pure black + white or black + cobalt on every project. Choose a **distinct, grounded palette** that fits the product's world (light or dark). Examples of intentional, non-slop directions:



- **Warm Editorial / Paper (docs, reading apps, portfolios):** canvas `#F7F5F0`, surface `#EFECE6`, ink `#1C1917`, accent terracotta `#B45309` or deep burgundy `#7F1D1D`.

- **Deep Forest / Botanical (finance, wellness, sustainability):** canvas `#0C1410` (or light `#F2F7F4`), surface `#14211B`, ink `#ECFDF5`, accent sage/emerald `#10B981` or muted gold `#C8A24A`.

- **Obsidian + Amber (indie games, media, creative tools):** canvas `#0B0C0E`, surface `#14161A`, ink `#F5F5F4`, accent warm amber `#D99B4E` or rust `#C2410C`.

- **Mineral Blue / Slate (utilities, capture tools, dev apps):** canvas `#F4F6F9` (or dark `#0E1117`), surface `#E9EEF5`, ink `#0F172A`, accent steel blue `#2563EB` or teal `#0F766E`.

- **Warm Sand + Olive (craft, hardware, storefronts):** canvas `#F6F2EA`, surface `#EAE4D7`, ink `#23201C`, accent olive `#4D5D38` or charcoal `#292524`.



**Rules for any custom palette:**

- You may invent any other harmonious palette (crimson, ochre, petrol, moss, espresso, cobalt, indigo, etc.) as long as it feels authentic to the product.

- Keep semantic status colors distinct from the brand accent (`success`, `warning`, `danger`).

- **Hard color bans:** no unmotivated neon glows, no rainbow/purple-to-pink AI gradients, no glowing gradient headline text, and no low-contrast pastel text on light backgrounds.



## 6. States and behavior



Build the states that can actually occur:



| State | Requirement |

|---|---|

| Loading | Preserves layout dimensions; no flash on instant responses |

| Empty | Explains why it is empty and offers one clear next step. "No results" differs from "nothing yet" and includes clearing filters |

| Missing media | Intentional, labeled visual frame (e.g., `Screenshot pending`) — never a blank broken rectangle |

| Error | States what failed, next step, and retry; preserves user input |

| Pending action | Blocks double submit and shows progress on the control |

| Success | Confirms result right where the user is looking |

| Disabled / no permission | Reason is clear and discoverable |

| Extreme content | Handles 0, 1, and many items; long strings; missing images; large numbers |



- **Destructive actions:** prefer undo; otherwise confirm and name exactly what will be lost.

- **Forms:** visible labels, proper `type`/`autocomplete`, paste allowed, inline errors announced, focus moved to first error on submit.

- **Copy:** plain verbs. Buttons name their result (`Delete project`, not `OK`). Match the interface language and format dates/numbers by locale.



## 7. Accessibility floor (WCAG 2.2 AA)



- Contrast: ≥4.5:1 body text, ≥3:1 large text (24px+ or ~18.7px+ bold), ≥3:1 for control boundaries, meaningful icons, and focus rings across all states and themes.

- Semantics: native `button` for actions, `a` for navigation. ARIA only where HTML falls short.

- Keyboard: logical tab order, visible `:focus-visible`, never obscured by sticky headers.

- Dialogs: trap focus, close on `Escape`, return focus to trigger.

- Labels & media: accessible name on every control, `alt` on images (empty if decorative), live announcements for async updates.

- Targets: aim for 44×44px on touch; never below 24×24px without allowed spacing.

- Zoom & reflow: works at 320px width and 200% zoom. Never disable zoom. Dragging has a non-drag alternative.



## 8. Performance that users see



Reserve aspect ratios for images and async blocks. Lazy-load offscreen media. Paginate or virtualize long lists. Do not pull heavy libraries or extra font weights for a single effect.



## 9. Delivery gate



Before declaring the task complete:



1. **Run** the project's build, lint, and relevant tests.

2. **Scan** changed UI files: `python3 scripts/slop_scan.py path/to/files` (path relative to this skill's folder). Fix every `FAIL`; fix or justify every `WARN`.

3. **Inspect** the rendered UI at ~360px, ~768px, and ~1280px if tooling allows. Spot the weakest visual or UX issue and fix it (empty media boxes, awkward spacing, weak hierarchy, unbalanced CTAs, leaked code identifiers).

4. **Operate** the main flow, one error path, and keyboard navigation.

5. **Report** briefly in the user's language:



```

Verdict: PASS | REVISE | ESCALATE

Checked: <what was actually run or viewed, and the result>

Not verified: <what and why>

Placeholders / assumptions: <list or none>

```



- **PASS:** no known violation and main path checked in a rendered UI.

- **REVISE:** fixable violation remains or UI could not be rendered.

- **ESCALATE:** missing decision, content, access, or section 0 conflict blocks completion.



Never report a check you did not perform. Reading code is not viewing a screen.



## Audit mode



When asked to review rather than build, read `references/audit.md` and do not edit files unless asked.
