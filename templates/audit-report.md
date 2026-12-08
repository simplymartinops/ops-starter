How to use: a fresh reader (a second AI or helper that has not seen how the document was written) fills this in after reading the document and only the evidence files it was given.

# Audit report: {document name}

- Document: {name and path}
- Fingerprint: {sha256 if available, for example the output of sha256sum; otherwise "none"}
- Date: {YYYY-MM-DD}
- Reader: {which AI and model} · fresh: {yes, it had not seen the document before | no, and why}
- Evidence files given: {list, or "none"}

## Findings
| # | BLOCKING or WORDING | Where | What is wrong | Evidence | Suggested wording |
|---|---|---|---|---|---|
| 1 | {BLOCKING or WORDING} | {section or line} | {what is wrong} | {file and line, or "none"} | {replacement text} |

BLOCKING: the document must not go out until this is fixed. WORDING: it can go out, but this reads better or more accurately.

## Verdict
{PASS | PASS WITH FIXES | FAIL}

{one or two sentences on why}

A pass is not a lawyer's review.
