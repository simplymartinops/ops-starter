---
name: local-tool-build
description: "Build a small private tool that runs on your own computer (one local web page plus a small Python server with no extra installs): structure, privacy, testing and delivery."
---

# Building a small private tool on the owner's computer

Use it for a tool only the owner uses: an editor, a converter, a dashboard over local files. One local web page, one small Python server using only the standard library.

## Before building
- **Build the glue, not the engine.** Use free engines that already exist and build only the layer that fits the owner's workflow. If a free app already does the whole job, hand off to it and import its output instead of rebuilding it.
- **Check licences.** Using open-source tools privately is usually fine; conditions often start when software is given or sold. Check each licence before a tool is handed to anyone, and ask a professional you trust where it matters. Record each outside tool's source and licence in a tracked SOURCES.md beside it. Files whose terms don't allow redistribution stay out of version control.
- **Say plainly when a build is ahead of need.** The owner decides how much to build now. Work that serves customers comes first.
- Write a short spec first. Record in it what was built and how each part was checked.

## Installing anything
- **Installing is the owner's step.** The AI names the exact command; the owner runs it.
- **Check the name first.** Before naming any package, check it on the official page the project's own site or repository links to (the PyPI or npm page), and write beside the command the page, the version and the date read. Never use an install link from a message, a comment or a video. AI tools sometimes invent package names, and attackers register the invented names.
- **Standard library first.** Each added package says what it does that the standard library can't.
- **Pin it.** Install a named version (for example `python3 -m pip install --user name==x.y.z`) and record the name, version, source page and date in SOURCES.md beside its licence.
- **Nothing that installs hooks or changes the AI's own settings.** No tool may write to the AI's instruction or settings files, add a hook, or run on its own schedule. An install script that would is not run; say so to the owner.

## Structure
- One folder, its own git repository, no remote. Media, models, exports, working files and downloaded binaries are git-ignored.
- A server file (`tools/<name>_server.py`) plus one HTML page (`tools/<name>/index.html`). No framework.
- Shared logic in small modules used by both preview and final output, so the preview always matches the result.
- **One port per tool, on 127.0.0.1 only.** Keep a list of the ports in use in the tool folders' how-to files and pick a free one.
- A how-to file in the folder: how to start, what each part does, what was fixed, what isn't done.
- Long jobs: one background job runner, one job at a time, logged to a file, status polled by the page; a failure shows the end of the log on the page.
- A browser opens about 6 connections to one server. Keep loaded images across redraws and keep their addresses stable, or saves queue behind them.
- A page grid needs `grid-template-columns: minmax(0, 1fr)`, or a wide scroller widens the whole page.
- On touch screens, act on `click` not `pointerdown`, so a swipe only scrolls, and do not redraw the element the finger is on until the finger lifts.
- A one-line launcher (a script or an app the owner can double-click) starts the server detached, waits until it answers, opens the page, and shows an alert pointing to the log if it fails. Build it for the owner's system.

## Privacy floor (every local server)
- Listen on 127.0.0.1 only.
- Answer only requests whose Host is 127.0.0.1 or localhost (blocks DNS rebinding).
- Serve data only to the page itself (`Sec-Fetch-Site` same-origin or none); send `X-Frame-Options: DENY`.
- Accept a change (save, upload, run, quit) only with Origin equal to the page's own address and a key made fresh at every start and injected into the page. Refuse anything else with 403.
- Nothing from the browser becomes a path or a shell command: look files up by name in known folders, build commands as argument lists from fixed choices, never use a shell.
- Test each refusal (no key, wrong origin, cross-site fetch, path traversal) and record it.
- To reach a tool from a phone, use a private network the owner controls, never a public tunnel; add that host to the allowed Host list and Origin check, and keep the key requirement.
- **A phone's offline copy keeps no customer data.** Customer screens show only while connected live; the offline copy caches the page shell, not data, and a customer screen offline says "connect to view". Test it: load a customer screen, stop the server, reload, and check the cache holds no customer data. The cache must not wait on the network: race it against a timer of about 3 seconds.

## Testing (evidence or it isn't done)
- A change is done only after a run on the owner's real files is checked, with the output looked at, not a synthetic sample alone.
- Test at real sizes, not only small fixtures: number of pieces, zoom, length. Small tests pass while a realistic project runs out of memory or breaks the layout.
- Tests never write into the tool's real folders: point them at a temporary copy of the folder layout.
- Test rigs copy every folder the page and server read (fonts, icons), or broken images and false errors appear.
- Test the page in a real browser (headless is fine) and take a screenshot; look at it. For a gesture, look mid-gesture, not only the end state.
- Start a test server with stdin from /dev/null so child processes don't wait on it. Run tests in the foreground with a timeout.
- Anything specific to the owner's operating system that you cannot run yourself is checked by the owner: give one line to paste and what they should see.
- Make failures show their log, then fix.

## Delivering
- Give restart steps in plain words, stop the old one first.
- **A version label on the page proves nothing.** A running server keeps its old code while serving new page files from disk. Show the server's own version (from a health route) on the page, and confirm a restart by using one new feature.
- When files are copied across machines, check them by checksum, and check file modes (a read-only copy can't be updated).
- Commit in the tool's own repository at the end of each step, with what was checked in the message. Check git is clean and no lock files are left.
- Update the spec and tasks.md with the evidence and what is still unchecked.

## Source
Part of OPS core (the version is in CHANGELOG.md), from https://github.com/simplymartinops/ops-starter. Licence: CC BY 4.0, credit Martin Peralta, EJ Creative Strategies (full terms in LICENSE).
