---
name: fresh-eyes-audit
description: "Before anything an outsider will rely on goes out, a reader who did not write it checks it against the owner's files. Use for quotes, claim pages, legal pages, signed papers."
---

# Fresh-eyes audit

Before anything a customer, partner or the public will rely on goes out, a reader who did not write it checks it against the owner's files. The value is a reader without the writer's assumptions; everything below protects that.

## When to run it
Before any of these is sent, signed or published:
- a quote or proposal
- a handout or term sheet
- a message that states a price, a term, or a claim about another business or person
- a public page that makes a claim (case study, about page, awards, years, licences, testimonials, accessibility statement)
- a legal or policy page
- anything signed (agreement, amendment, invoice terms)
- anything that says something about a third party

Not for routine work proved by its own evidence (internal files, automation copy, code changes: test sends, read-backs, hashes) or a routine message with no price, term or claim; the writer checks those against the files.
For signed, legal or policy text, check it first against the official source for the rule (the office that made it) or a professional you trust; this audit comes after and asks "is every claim supported and true?"

## Who the reader is
Use a fresh chat or a second AI that never saw the drafting. For anything signed, legal, or about a third party, use the strongest model you have. If your AI can start a helper, it can start the reader; otherwise it gives you the brief as text to paste into a new chat.

**If no second AI or fresh chat exists, do not audit your own work.** Mark the document NOT YET CLEARED at its top and tell the owner.

## Steps
1. **Name the exact thing.** One document per reader. Save its exact final text to a file and note its checksum (for example `sha256sum <file>`), or the date and time if your AI can't compute one. If only part goes out, say which part.
2. **Put the evidence where the reader can read it:** the owner's `facts.md`, `rules.md`, `approvals.md`, the document that governs this one (the signed agreement for an amendment), the files for its type in `reference/checklists.md`, and any source a claim rests on. For a business folder, only that business's files; never another business's material.
3. **Start one reader per document** with the brief in `reference/brief.md`, word for word, filling only the brackets, plus the checklist for the document's type. Give it the final text and the evidence files, nothing else: not your reasoning, not the draft history, not what you think is fine or what worries you. If the owner decided an edit that is not applied yet, list it under "Edits already decided". Several documents run in parallel, each with its own reader.
4. **Save the findings word for word before any fix**, the same turn, as `<document>_audit_R<n>_<date>.md` next to the document; if the document is in handoff/, save the findings as `handoff/YYYY-MM-DD_<agent>_<task-id>-audit-R<n>.md`. Do not soften, drop or argue with a finding. If you think one is wrong, say so separately and let the owner decide.
5. **Fix, then at most one more round** (a third only in the case below).
   - WORDING findings do not hold release. Apply the reader's wording unless the owner declines; a declined finding is recorded with the owner's reason and date. No second round for WORDING.
   - A BLOCKING finding holds release. Apply the fix, then run a second round covering all text changed since the first round (wording edits included) and the sentences around it, with the strongest model you have. The same reader if it can be messaged; otherwise a new reader with the same brief, the first round's findings exactly as returned, and the changed text marked.
   - A fix that needs a fact you don't have: mark it {CONFIRM: ...} and ask the owner. Never invent a fact to clear a finding.
   - Round two still BLOCKING: if the reader wrote the fix in its own words, apply those words exactly; the owner's yes accepts that fix without a third read. If the reader gave no wording, apply your fix and run a third round that reads only the changed text and the sentences around it. A third round still BLOCKING, or no yes from the owner: stop and tell the owner what is open. The document stays NOT YET CLEARED.
6. **Record it** in `approvals.md` (below).

## Rules
- The reader never edits. It reports; the working AI fixes.
- The writer never coaches: no hints, no "focus on". The per-type checklist is the same for every document of its type, so it is not coaching.
- The reader sees only what an outsider would see: the final text and the evidence.
- A pass covers the text audited and nothing later. Any other edit to outside-facing text after a pass goes back for a read of the changed lines.
- A pass is not a lawyer's review. Never describe an audited document as reviewed by a lawyer or legally approved.

## The record line
Write the full record at the top of the findings file: date, the document and which part went out, who will rely on it, the checksum audited, the model and rounds, the verdict per round (PASS, PASS WITH FIXES, FAIL, with BLOCKING and WORDING counts), fixes applied or declined (with the owner's reason and date), a round-two fix taken in the reader's words (with the date of the owner's yes), the checksum cleared, and the status (CLEARED, or NOT YET CLEARED with what is open).
Then add one row to `approvals.md` in its own four columns: the date; "Fresh-eyes audit of <document>: <verdict>, checksum <first 12 characters>"; the reader (which model, fresh); and the findings file's path.
A document is CLEARED only for the exact checksum recorded; any later edit means a new read of the changed lines and a new row.

## Files
- `reference/brief.md`: the brief and the finding format.
- `reference/checklists.md`: what to check and which evidence to give, per document type.

## Source
Part of OPS core (the version is in CHANGELOG.md), from https://github.com/simplymartinops/ops-starter. Licence: CC BY 4.0, credit Martin Peralta, EJ Creative Strategies (full terms in LICENSE).
