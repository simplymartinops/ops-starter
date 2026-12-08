# Run sheet: Build the Thursday rota

Source: task T-008, from Wynn's request on 2026-11-24 ("so any AI can build the rota and I stop doing it at night").

Status: done 2026-11-26

## Outcome
A repeatable way to build next week's rota for Crew A and Crew B.
Done when: the rota for the week of 2026-11-30 was sent to both crew leads with Wynn's yes, and no home appeared twice or was missing.

## Read only these
- facts.md: "Crews and the week", "How we work"
- lessons.md: 2026-06-18
- rules.md
- The booking app export for next week (a plain list of visits: day, area, visit type, access note)

## Steps
1. Wynn exports next week's visits from the booking app and puts the file in the chat. Checked: the file opens and lists visits for Monday to Friday.
2. claude counts visits per day per crew against the limit of 3. Checked: every day shows a count of 3 or fewer, written in a small table.
3. claude assigns each recurring visit to its usual crew and area, then places one-off visits where there's room. Checked: a script counts that visits in equals visits out.
4. A local script scans the draft for anything that looks like a code or key and prints any hit. Checked: it prints nothing; if it does, claude removes it and tells Wynn.
5. claude writes the rota as one page per crew, with day, area, visit type and the access note in words only. Checked: Wynn reads it.
6. Wynn gives her yes to sending. claude drafts the message to Isla and Mina; Wynn sends it.
7. claude puts the final rota in the booking app instructions for Wynn to paste, since the app is the one home for the rota (lessons.md, 2026-06-18). Checked: Wynn confirms it's in the app.

## Stop-points
- Any day over 3 visits for a crew: stop and ask Wynn which visit moves.
- A visit with no access note: stop and ask Wynn; don't guess.
- A code or key in the export: stop, don't copy it, tell Wynn.
- Sending the rota to the crews: needs Wynn's yes (step 6).

## Took the default on
- Recurring visits keep their usual crew. Wynn didn't choose otherwise.
- One-off visits go to the crew with the fewest visits that day.
- The rota is built on Thursday for the following Monday to Friday.

## Rigor
Standard. The output goes to staff, so Wynn reads the whole rota before it is sent. The count check and the code scan are run every time, not skipped on quiet weeks.
