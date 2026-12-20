---
name: campaign
description: "Plan one paid ad campaign for your own business (Meta, Google or TikTok): brief, offer, creative, landing page, follow-up and weekly reporting. A checklist, not yet tried on a real campaign."
---

# Campaign

Plan one paid ad campaign for the owner's own business, and the parts it needs.

**Not yet tried on a real campaign; treat it as a checklist and add lessons as you go.**

Facts come from facts.md and numbers.json; rules from rules.md and checklist.md. Anything not confirmed is marked {CONFIRM}.

## Before anything is made
1. **The owner's go**, recorded in approvals.md with its date. No go, no campaign.
2. **The system that receives leads is ready first**: the form or phone line, the place leads are recorded, and the follow-up. Paying to send leads into something unfinished wastes the budget.
3. **The goal, as one number and a date** ("{n} booked estimates by {date}"), written by the owner. No goal, no campaign.
4. **The offer**, confirmed in writing by the owner: what it is, any price, the end date, the terms. Any price comes only from facts.md or numbers.json, never from memory, and includes every mandatory fee. Check the price-display rules for the owner's place with the official source.
5. **Audience and area** from facts.md. Some kinds of ad (for example housing, jobs, credit and other money products, or politics) fall into special categories with limits on targeting. Read the platform's own policy page before choosing the audience, and record its link and the date you read it.
6. **Accounts**: the ad account is the owner's and is paid by the owner. The AI never enters payment details or passwords, and never logs in as the owner. If the AI needs access, the owner invites it with the smallest role that works.
7. **Claims and checks**: the ads' claims, the offer's terms, any giveaway, endorsement or review used, and any regulated goods. Check each against checklist.md and the official source, and record the result in approvals.md.
8. **Tracking**: no tracking pixel until the site has a privacy policy that names it and a consent step that blocks it until the visitor agrees. Check what the pixel loads before and after, and check the requirements with the platform's and the regulator's official sources.
9. **Customer lists**: do not upload a customer list for a custom audience, and do not give an AI customer records, without the owner's yes and a check of the privacy policy and the platform's terms.

## The parts
Use `reference/brief-template.md` for the brief and the campaign record.
- **Brief** (one page): goal, offer, audience, area, the owner's budget and dates (set and paid by the owner, directly to the platform), platforms, special ad category, the landing page, how a lead is counted.
- **Creative**: images and short video from the owner's own assets. A real person's name, photo or quote only with that person's consent, recorded in approvals.md. Licensed music, fonts and photos only. Copy in the owner's voice. Video gets captions.
- **Landing page**: one page, one action, the form recording leads with the owner's consent text. See the website-design-references skill (campaign landing page recipe).
- **Follow-up**: a confirmation, a reminder, and a hand-off to the owner. Email first; texts only with opt-in and any registration the carrier or platform requires, checked with the official source.
- **Audit**: run fresh-eyes-audit on every ad and on the landing page before launch, since they make public claims.
- **Launch**: the owner turns on spend. The AI never runs anything that takes real money.
- **Reporting**: a weekly figure against the goal, read from the ad platform and from where leads are recorded, never estimated. Write the week's lesson in lessons.md.

## Never
- Promise a result (leads, sales, rankings). A result no source supports is an unsupported claim.
- State a price, fee or range that is not in facts.md or numbers.json.
- Put the owner's customer data through an AI, or handle payment details, without the owner's yes.
- Publish an ad or turn on spend without the owner's yes, recorded in approvals.md.
- State a platform rule without its source page and the date you checked it; anything unchecked is marked "check before relying on it".

## Done when
The owner has approved the brief in writing; every ad and the landing page passed the audit; spend was turned on by the owner; and the campaign record is saved in the business folder with its date and `handoff/` note naming what this checklist got wrong, each as a "Proposed:" task in tasks.md, owned by the owner (their first name).

## Source
Part of OPS core (the version is in CHANGELOG.md), from https://github.com/simplymartinops/ops-starter. Licence: CC BY 4.0, credit Martin Peralta, EJ Creative Strategies (full terms in LICENSE).
