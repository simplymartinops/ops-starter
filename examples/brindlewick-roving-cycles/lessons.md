# Lessons

Example: Brindlewick Roving Cycles, a made-up mobile bike-repair service. Every name and fact here is invented.

Why this file exists: a mistake you write down and fix once is less likely to happen again. You look at what in the process let the mistake through, not at who made it.

## 2026-06-18: Van went to the wrong neighbourhood
- What happened: a customer booked "Thursday" by text; the van went to Pellam Hill, but she lives in Tansy Reach, which is Wednesday.
- Why it happened (the process, not the person): the reply said "Thursday at 10" and nobody checked the street against the weekly route.
- What we changed: every booking reply states the day, the date, the street and the two-hour window, and the street is checked against the route in facts.md first. If the street is on another day, we offer that day instead.
- Where the change lives: this lesson; the booking reply draft follows it.

## 2026-10-05: Part promised before it was ordered
- What happened: a customer was told her brake cables would be fitted "next week"; the supplier order had missed the Sunday cut-off.
- Why it happened (the process, not the person): the reply promised a date before the part was confirmed in stock.
- What we changed: no date for a part we don't carry is given until the supplier confirms the order. Until then the reply says "ordered, date to follow".
- Where the change lives: facts.md, "Parts we don't carry".
