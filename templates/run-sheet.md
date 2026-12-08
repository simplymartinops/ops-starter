How to use: copy this file into plans/ as one plan per job, fill every {placeholder}, and give it to the owner to approve before any AI runs it.

# Plan: {outcome in a few words}

Source: {who asked}, {YYYY-MM-DD}. Their words where they decide something: "{quote}"

Status: draft
<!-- allowed values: draft, ready, running, done YYYY-MM-DD, stopped YYYY-MM-DD: why -->

Open with: {the one line the owner or an AI says to start this plan, for example "run: plans/{this file}"}

## Outcome

Done when:
- {what is true when the job is finished} · check: {how anyone can see that it is true}
- {another thing that is true} · check: {how}

## Read only these
- {file or folder the AI needs for this job}
- {another one; nothing else is read}

## Steps
1. {what happens} · who: {the owner | an AI by agent name | a script} · checked by: {how this step is checked} · independent
2. {what happens} · who: {} · checked by: {}
3. {what happens} · who: {} · checked by: {}

Mark a step `independent` only if it depends on none of the steps before it.

## Stop-points
Only actions that need the owner's yes, each named exactly (what, to whom or where, when).
- {for example: send the draft email to {name} at {address}}

## Took the default on
- {a choice the owner did not make, and the default that was used}

## Budget (optional)
- {the most this run may cost, in your AI app's own usage measure, and when it is read (for example after each commit); if a reading passes it, the run stops and reports}

## Rigor
Pick one and delete the others.
- light: each step's own check only.
- standard (the default): plus every "Done when" check read back at the end.
- full: plus a second checker on the outcome (a fresh reader, or a second run compared).
No setting removes a check that AGENTS.md or rules.md requires.

## After this run
- {where the result is saved, which task to tick in tasks.md, what to add to lessons.md or approvals.md}
