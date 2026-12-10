# Scroll motion (OPT-IN: only when the spec asks for it)

Read this file only when the spec asks for scroll motion or a reveal. Accessibility of motion (reduced motion, pause controls, focus) wins on any conflict.

The cinematic end: pages that move as you scroll. Off by default because it is where a good site becomes a slow, nauseating or broken one.

BUDGET
- One or two showpiece moments per site, never the whole page. Everything around them stays quiet.
- Each showpiece must carry meaning (tell a before/after, show a sequence, reveal a product). Motion that only decorates gets cut first.

PATTERNS
- PARALLAX: decorative layers translateY at depth factors of about 0.05-0.4 of scroll distance, only while the section is on screen. Text layers move 30px at most. Never put a moving layer inside a logo's clearspace.
- PINNED STORYTELLING: section height = (number of states + 1) x 100svh; inner panel is position: sticky; top: 0; min-height: 100svh. Progress = -rect.top / (rect.height - innerHeight), mapped to a state index. Swap states with opacity/transform. Every state stays in the DOM in reading order for screen readers.
- HORIZONTAL SCROLL: pinned section whose track translateX's with progress. On phones, fall back to a native swipe row (overflow-x: auto + scroll-snap) rather than hijacking vertical scroll.
- SCRUBBED SEQUENCES (image sequence to canvas, or video currentTime): heaviest pattern. Set a weight budget, preload lazily, show a poster frame as the fallback, and prefer the poster on mobile data.
- TEXT REVEALS / COUNT-UPS: the final text or number is what's in the HTML; animation only plays toward it. Counted numbers are confirmed facts only.
- LINE / PROGRESS DRAWS: scaleX or scaleY a line with section progress. Cheap and effective.
- 3D SCENES: default NO for small-business sites (see below).

IMPLEMENTATION
- Vanilla first: one passive scroll listener feeding requestAnimationFrame, getBoundingClientRect reads then transform writes in the same frame, IntersectionObserver for reveals. This covers parallax, pinning, horizontal tracks and draws with no library.
- A library (GSAP ScrollTrigger, Lenis, Three.js) is a third-party script. Before loading one, check the site's own published claims and what your site builder supports. If a claim forbids it, stay vanilla. Always pin exact versions.
- CSS scroll-driven animations (animation-timeline) are progressive enhancement only, behind @supports, with a working static fallback.
- No smooth-scroll takeover and no scroll-jacking by default.
- position: sticky silently fails when an ancestor has overflow hidden/auto or a transform. On a page builder, ship a small check that walks the ancestors and reports any that would block pinning.
- Size pinned panels with svh (not vh) so mobile address bars don't cause jumps.

COMPLETE AT REST
- With no JavaScript, the page is fully readable: pinned sections render as a static stacked list, parallax layers sit still, the final state of every sequence is shown.
- Only elements that start below the fold get a pre-reveal state. Nothing above the fold starts at opacity 0.
- A reveal (for example a curtain opening) respects `prefers-reduced-motion` and never hides content when the script fails: the page's resting state, with no script, is the revealed state.

FALLBACKS AND ACCESSIBILITY
- prefers-reduced-motion: the script returns before binding any scroll listener. Reduced motion looks identical to no-JS.
- On demos, include a visible Motion on/off toggle so the fallback can be checked without changing OS settings.
- No flashing more than 3 times per second. Anything moving on its own for more than 5 seconds gets a pause control.
- Keyboard and screen-reader users can reach every state; focus is never trapped inside a pinned section.

PERFORMANCE
- Test on a mid-range phone, not only a laptop. Target a steady 60fps: no layout-triggering properties animated, will-change only on elements that actually move.
- Every showpiece has a weight budget. If it pushes the page past the site's own performance promise, it goes.

HEAVY MOTION / 3D
Default NO for small-business sites. Weigh the cost first: mobile load time, accessibility, site-builder support, and whether the owner can maintain it. If used, it is decorative, never the only way to reach content, and it degrades cleanly without motion.

MOTION PATTERNS SEEN ELSEWHERE, WITH LIMITS
3D objects that turn on scroll, particle text, hover reveals and dark landing pages are common in showcase sites.
- Inspiration only. Take the pattern (what moves, when, why), never a specific site's design, code or assets: those belong to their makers.
- Decide first what the one conversion action is, and make it the focal moment.
- Check before and after. Measure page speed and run an accessibility pass on the page without the element, then with it. The element stays only if speed and accessibility hold. Reduced motion is respected on every element.
- Clear, fast, conversion-first pages come first: heavy motion can slow a small business's site on phones and cost bookings.
- If your site builder wraps custom code, test a small piece first. Whether it limits animation libraries, external scripts or frame rate is something to {CONFIRM} on a test page before promising it to the owner. Avoid base64 images and large pastes.

## Source
Part of OPS core (the version is in CHANGELOG.md), from https://github.com/simplymartinops/ops-starter. Licence: CC BY 4.0, credit Martin Peralta, EJ Creative Strategies (full terms in LICENSE).
