# Lessons

Example: Little Ember Bakehouse, a made-up bakery. Every name and fact here is invented.

Why this file exists: a mistake you write down and fix once is less likely to happen again. The engineering name is "blameless post-incident review": you look at what in the process let the mistake through, not at who made it. People hide mistakes they'll be blamed for, and a hidden mistake gets repeated.

## 2026-05-16: Cake ready on the wrong day
- What happened: a birthday cake was baked for Saturday the 16th; the customer meant Sunday the 17th, and we're closed Sundays.
- Why it happened (the process, not the person): the order note said "the 16th or so", and nothing made us confirm the day and date before baking.
- What we changed: every cake confirmation states the pickup day and date in words ("Saturday, May 16") and asks the customer to reply to confirm. No cake goes on the baking list until they do.
- Where the change lives: this lesson; the confirmation draft follows it.

## 2026-08-02: Allergy question answered too quickly
- What happened: a customer asked if the seeded rye was nut-free, and was told "yes, there are no nuts in it."
- Why it happened (the process, not the person): we answered about the recipe, not the kitchen. The allergen fact wasn't written anywhere.
- What we changed: the allergen line in facts.md. Any allergy question gets that line, word for word, and nothing stronger.
- Where the change lives: facts.md, "Allergens".
