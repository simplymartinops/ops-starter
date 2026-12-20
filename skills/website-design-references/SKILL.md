---
name: website-design-references
description: "Build or rework a website, landing page or page section from a spec, using a built-in pattern library and checks for contrast, targets, motion and focus."
---

# Website design system and pattern library

Purpose: build sites that look deliberately designed, straight from the user's spec, using the pattern library below. References (links, screenshots) are an optional add-on for inspiration only, never something to copy.

Provenance: this library is written from established web-design practice. Numbers are sensible defaults, not measurements. Refine them through study passes (see end).

## Precedence
- If the owner has a brand guide, facts.md, rules.md or checklist.md, read them first. They win over this skill on every conflict. Facts, prices and permissions come only from the owner's files.
- This skill holds no business detail: no names, palettes or facts. Keep it that way when editing it.

## Accessibility defaults (apply on every build)
- Contrast measured with a contrast checker on the rendered page against WCAG 2.2 AA (w3.org/TR/WCAG22), never estimated: 4.5:1 for body text.
- Target size 44 by 44 CSS pixels as a good default for anything tappable.
- Reduced-motion support on every animation (`prefers-reduced-motion`), and a pause control for anything that moves on its own for more than 5 seconds.
- A visible focus state on every interactive element, and every element reachable by keyboard.
- Alt text on every meaningful image; empty alt on decorative ones.
- Check any accessibility or legal-text point against the official source; this skill gives defaults, not verdicts.

## Default workflow: spec in, build out
1. Read the spec. Look for: business type, audience, tone, brand tokens (colours, fonts, logo), pages or sections, the ONE primary action, and the platform. Where the owner has a design system (brand board, guide, token file), its tokens are the brand tokens.
   - Missing brand tokens: build with clearly named placeholder tokens and flag them.
   - Ask at most one question, and only if the primary action or the audience is unknown. Otherwise decide and state the decision.
2. Choose ONE art direction (below) and state it in one line.
3. CONCEPT, before any recipe. State two lines: the one idea the site is built around, and one signature element that carries it (a shape, a motif, a type treatment, a way photos are framed, a reveal). Both come from the owner's own brand, and the element is built only from the tokens of the owner's design system, never from a new colour or font. Test: would the element still make sense on a competitor's site? If yes, it is not a signature; find another.
4. Pick a page recipe (below) as a starting point and adjust it to the spec. At least one section must differ from the recipe: a variant the recipe doesn't name, a section it doesn't list, or a section built around the signature element. Name which section differs and why.
5. For each section, pick a variant from the section library and give one line on why.
6. Build from the foundations as tokens (CSS custom properties) first, mobile-first, then the sections.
7. Run the UX-law checks and the critique pass, and fix what fails.
8. LOOK, then deliver. Render the page and screenshot it at 375 px wide and at desktop width (1280 px), full page (a headless browser, or any browser resized). Look at the screenshots, not the source. Compare them with the art direction and the concept, line by line: does the stated direction show; does the signature element read at both widths; does one thing stand out per viewport; are the headline and primary button above the fold at 375 px; does anything look cheap (list below). Fix what fails, re-shoot what changed, and only then deliver. Keep the screenshots beside the build with a short note of what was found and fixed. Finding nothing is a valid result; say so.
   - A page snippet for a builder has no viewport tag (the builder's page head supplies it), so phone emulation lays it out at 980 px: render at a real layout width of 375 px (a plain 375 px viewport, or a copy with a viewport tag added).
   - A test environment may not load web fonts or images hosted on a CDN. Judge type and images in a normal browser or on the live page, or report them as not judged.
9. End with FLAGGED ASSUMPTIONS: every placeholder, every fact marked {CONFIRM}, every default chosen.

Never invent a fact: anything not in the spec or facts.md is marked {CONFIRM}. Placeholder images and copy stay visibly placeholder.

## Optional references (inspiration only)
If the user supplies links or screenshots: extract the PATTERN (layout, hierarchy, spacing rhythm, type scale, CTA emphasis, motion), then build it in the owner's brand. Never reuse a reference's copy, imagery, logo, illustrations, exact colours, or code. The result must not be recognisable as the reference site.

## Art directions (pick one per site)
- CLEAN TRUST: white or off-white, one strong accent, sans headings, generous space, 8-12px radius, soft shadows. Fits trades, medical, professional services.
- WARM EDITORIAL: cream or warm neutral background, serif display headings with a sans body, photo-led, 4-8px radius. Fits food, hospitality, boutique, wellness.
- BOLD MODERN: dark or saturated sections, heavy grotesk type, big numbers, bento grids, 16-24px radius. Fits tech, agencies, fitness.
- MINIMAL LUXURY: lots of whitespace, thin serif or wide-tracked caps, muted palette, large imagery, few words, 0-4px radius, no shadows. Fits high-end services, real estate, fashion.
- PLAYFUL: rounded shapes, bright palette, illustration, bouncy micro-motion, pill buttons. Fits kids, pets, consumer brands.
One direction per site. Mixing directions is the fastest route to looking cheap.

## Foundations
TYPE
- Scale ratio: 1.25 for content-heavy sites, 1.333 for marketing pages. Use clamp() for fluid sizes.
- Body 16-18px, line-height 1.5-1.65. Headings line-height 1.05-1.2; on large display sizes tighten letter-spacing to about -0.01 to -0.03em.
- Hero H1 about 48-72px desktop, 36-44px mobile.
- Line length 60-75 characters. Text blocks sit narrower than the container.
- Maximum two font families unless the owner's guide defines more roles. Use weight and size for contrast, not more fonts.
- Eyebrow labels: 12-14px, uppercase, tracking about 0.08-0.12em.

SPACING
- 8-point scale: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128. No values off the scale.
- Section vertical padding: about 64px on mobile, 96-128px on desktop.
- Related items sit closer than unrelated ones. Space inside a group is smaller than space between groups.

LAYOUT
- Container max-width 1120-1280px. Side gutter 16px on mobile, 24-32px on desktop. No horizontal scroll at 375px.
- 12-column grid on desktop, 4-column on mobile.

COLOUR
- 60/30/10: neutral base, secondary surface, accent. Reserve the accent for primary actions and a few key points.
- Tint neutrals slightly toward the brand hue instead of pure grey. Use near-black and off-white, not pure #000 on pure #fff, for large areas.
- Dark sections use a deep tinted near-black, not pure black.
- Contrast is measured with a contrast checker on the rendered page against WCAG 2.2 AA (4.5:1 for body text), never estimated.

SHAPE AND DEPTH
- One radius system, applied everywhere. Buttons are either pills or match the card radius.
- Depth comes from soft, low-opacity, large-blur shadows OR from 1px borders. Pick one approach per site.

IMAGERY
- One consistent treatment (same crop style, colour grade, and aspect ratios such as 16:9, 4:3, 1:1). Use object-fit: cover.
- Real photos beat stock. No text baked into images. Every meaningful image has alt text.

PERFORMANCE
- Images hosted and compressed, never base64 in page code. Serve no larger than about twice the displayed size. loading="lazy" on images below the fold.
- Load only the font weights actually used, with display=swap.
- No third-party script unless the site's own published claims fit it (some sites promise "no third-party scripts"; check before adding one). What a script loads or tracks: check it against checklist.md and the official source.

## UX laws, as checks (run on every key page)
- HICK'S LAW: fewer choices, faster decisions. Nav 5-7 items, one primary action per viewport, pricing 4 tiers at most. Fail: a screen that asks the visitor to choose between many equal options.
- FITTS'S LAW: important targets are big and close. Tap targets 44 by 44 CSS pixels; the primary action sits where the eye and thumb already are; local businesses get a sticky mobile call or book bar.
- JAKOB'S LAW: visitors expect your site to work like every other site. Logo top-left links home, nav at the top, contact and legal in the footer. Put novelty in the content, never in the navigation.
- PROXIMITY AND COMMON REGION: things that belong together sit together. A form label touches its field; a price touches what it buys; groups are separated by more space than their parts.
- VON RESTORFF EFFECT: the one thing that differs gets remembered. Exactly one element stands out per viewport. If two compete, neither wins.
- SERIAL POSITION AND PEAK-END: first and last items are remembered best, and people judge an experience by its best moment and its ending. Put the most important nav item first and contact last; design the proof section and the confirmation page as carefully as the hero.
- DOHERTY THRESHOLD: responses under about 400ms keep people engaged. Every button reacts instantly; anything slower shows a loading state.
- MILLER'S, TESLER'S AND POSTEL'S LAWS: chunk long forms and text into short groups; absorb complexity in the build (defaults, autofill, fewer fields); accept messy input (any phone format) and explain how to fix errors.
- GOAL GRADIENT / ZEIGARNIK: show progress in anything multi-step.
- PARETO / OCCAM: cut any section that doesn't serve the primary action or answer a real question.

## Section library

NAVBAR
- A. Static bar: logo left, 4-6 links, primary button far right. The default.
- B. Floating pill: detached, rounded, translucent, compacts on scroll. For bold modern sites.
- C. Announcement bar + nav: slim strip above for hours, promos or events.
- D. Mega menu (more than about 15 destinations; rare) or E. full-screen overlay menu (editorial or luxury sites with few pages).
Rules: height 64-80px desktop, 56-64px mobile. On long pages, hide on scroll down and show on scroll up. The mobile menu is a full-height sheet with tap targets of at least 44px and the primary button inside it. Mark the current page. Include a skip link.

HERO
- A. Split: text left, visual right. The default and the most versatile.
- B. Centred statement: large centred headline, subline, 1-2 buttons, visual below. For product, SaaS, agencies.
- C. Full-bleed photo: image background, text bottom-left, gradient scrim for contrast. For hospitality, or trades with strong photos.
- D. Type-led editorial: oversized headline, minimal imagery. For luxury and studios.
- E. Any of the above plus a proof strip directly below (logos, rating, a stat). Only with confirmed proof.
Rules: the headline is about 10 words or fewer and says what the business does, for whom. Subline 1-2 sentences. One primary button plus an optional secondary text link. On a 375x667 phone, the headline and primary button are visible without scrolling. No rotating carousel as the hero.

PROOF AND TRUST
- Formats: logo strip (monochrome, equal optical size), testimonial cards (quote, name, context), stats row, before/after, review badge. Only real, confirmed proof, with permission for every name, photo and quote recorded in approvals.md. Otherwise use {CONFIRM} or leave it out.

FEATURES AND SERVICES
- A. 3-up cards: icon, title, 1-2 lines each. B. Zig-zag rows (image and text switching sides) for 3-5 services with detail.
- C. Bento grid (below). D. Tabs or accordion for many items.
Rules: titles use parallel grammar. All icons come from one set with the same stroke weight. No emoji as icons.

BENTO GRID
- 3-4 columns on desktop. Tiles span 1x1, 2x1, 1x2 or 2x2. One 2x2 hero tile carries the main point. 5-7 tiles total.
- Equal gaps of 12-24px, one radius for all tiles. Each tile holds one idea with a visual.
- Mix tile types for rhythm: a big-number tile, an image tile, a short-copy tile.
- On mobile it collapses to a single column in deliberate priority order.

PROCESS / HOW IT WORKS
- 3-4 numbered steps in a row on desktop, stacked on mobile. Each step has a short verb-led title and one line. Optionally a connecting line.
- Number steps only when the order is real.

PRICING
- 2-4 tiers side by side. Mark out the recommended tier with an accent border, a badge and slight elevation, without breaking row alignment.
- Features align row by row across tiers. Price large, billing period small. One button per tier. FAQ below.
- Prices, tiers and inclusions come only from facts.md or numbers.json, never as ranges or from memory.

FAQ
- Accordion with 5-8 questions, phrased the way a customer would ask them. Use native details/summary or an equivalent accessible pattern.

CTA SECTION
- A. Full-width band: contrasting colour block with a headline and one button.
- B. Inset card: rounded card within the container, with a gradient or image.
- C. Split: text left, short form right (4 fields or fewer).
- D. Sticky mobile action bar: call or book, for local businesses.
Rules: the button label is a verb plus an outcome ("Book a free estimate"), never "Submit" or "Click here". One primary action. The section contrasts with its neighbours. Risk-reducing microcopy under the button only if it's true.

BUTTONS
- Height 44-52px, horizontal padding 20-28px, text 15-17px at weight 600 (the owner's guide overrides; some brands require larger labels on an accent fill).
- Primary: solid accent. Secondary: outline or ghost. Tertiary: text link.
- States: hover (lift, border, or glow; prefer moving hover OFF the fill so the label contrast never changes), focus-visible ring of 2-3px with offset, active (scale 0.98), disabled.

FORMS
- Labels always visible; a placeholder is never the label. Inputs are at least 44 by 44 CSS pixels. Validate on blur, and the error message says how to fix it. Ask for the fewest fields possible.

FOOTER
- A. Simple: logo, one-line description, 3-4 link columns, legal row.
- B. Closing-CTA footer: large closing headline and button above the link grid.
- C. Oversized wordmark: brand name set huge across the bottom. For bold or editorial sites.
- D. Local business: name, address, phone, hours, map link, social links.
Rules: include legal links (privacy, terms, accessibility statement if one exists). Compute the copyright year; don't hard-code it. Dark footers still meet contrast.

404 PAGE
- One on-brand line, what happened, search, 2-3 likely destinations, and home. A playful illustration or a large typographic 404 is welcome. Never a dead end. Noindex, set in the site builder's page settings.

MICRO-MOTION (always allowed)
- Duration tokens: fast about 120ms (hover), base about 200ms (UI changes), slow about 320-480ms (entrances).
- Easing: ease-out for things entering (e.g. cubic-bezier(0.2, 0.8, 0.2, 1)), ease-in-out for things moving.
- Scroll reveal: fade plus an 8-16px rise, played once, stagger 40-80ms. IntersectionObserver, no library.
- Hover: cards lift 2px and deepen their shadow; images zoom to 1.03-1.05 inside overflow: hidden; button arrows nudge 2-4px.
- Animate only transform and opacity. No scroll-jacking. Reduced motion and pause controls on every build.

## Scroll motion (OPT-IN: only when the spec asks for it)
Off by default. When the spec asks for scroll motion, parallax, pinned storytelling or a reveal, read `reference/motion.md` before building any of it. A motion pattern taken from someone else's site or a reel follows that file's last section: inspiration only, checked for speed and accessibility before and after.

## Site builders
If your site builder wraps custom code, test a small piece first.

## Page recipes (starting points)
Each recipe is a starting point, not a template. Workflow step 4 applies: at least one section differs from the recipe, and the build says which.
- LOCAL SERVICE (trades, clinics): Nav A + Hero A or C + proof strip + services zig-zag + process + testimonials + service area and FAQ + CTA band + Footer D + sticky mobile call bar.
- RESTAURANT / HOSPITALITY: Nav C + Hero C + story section + menu favourites + gallery + hours and location + reservation CTA + Footer D.
- AGENCY / STUDIO: Nav B or E + Hero D + selected work grid + services bento + process + inset CTA card + Footer C.
- PRODUCT / SAAS: Nav B + Hero B + logo strip + bento features + how it works + pricing + FAQ + CTA + Footer A or B.
- STOREFRONT: Nav C + hero + category tiles + featured products + value props + reviews + newsletter + Footer A.
- CAMPAIGN LANDING PAGE: logo and one button only in the nav; Hero A; benefits; proof; the offer; FAQ; final CTA. One goal, no exits.

## What makes a site look cheap (never ship)
- More fonts than the system defines; random sizes; long centred paragraphs; everything the same weight.
- Spacing off the scale; cramped sections; mixed corner radii.
- Generic stock photos; mismatched image styles; low-resolution images.
- Several competing accents; gradients on everything; icons from mixed sets; emoji as icons.
- Vague headlines ("Welcome to our website"); walls of text; "Submit" buttons.
- Animation on everything; rotating hero carousels; scroll effects with no story.

## Critique pass (run before delivering)
- Squint test: is the hierarchy obvious with the text blurred? UX-law checks above: any fail gets fixed or named.
- Type and spacing come from the scale. Contrast measured with a contrast checker (WCAG 2.2 AA, 4.5:1 for body text).
- Checked at 375px first, then desktop. No horizontal scroll.
- Keyboard: every interactive element reachable, with a visible focus state.
- The concept's signature element is present, and at least one section differs from its recipe.
- If scroll motion is on: checked with motion off (reduced motion and no-JS), and on a phone.
- Generic test: swap the business name for a competitor's. If it still reads correctly, the design is averaged, not branded. Rework it.
- Nothing on the page is recognisable as a copy of another site. Every fact is sourced or marked {CONFIRM}.
- The look step (workflow step 8) is done, with its screenshots kept. If the owner has a launch checklist in checklist.md, the site is not done until it has been run and the result is dated.

## Deliverable format
- Previews: one self-contained HTML file, tokens first, then sections.
- Production: check what the site builder supports (native elements vs custom code) and build in that form; test a small piece first.

## Keeping the library sharp
- STUDY PASS (occasional): for one section type, open 3-5 original live sites, compare them with this library's rules, and propose specific edits. Never copy their code or content.
- Patterns proven on real builds are added as "Proposed:" tasks in tasks.md, owned by the owner (their first name).

## Source
Part of OPS core (the version is in CHANGELOG.md), from https://github.com/simplymartinops/ops-starter. Licence: CC BY 4.0, credit Martin Peralta, EJ Creative Strategies (full terms in LICENSE).
