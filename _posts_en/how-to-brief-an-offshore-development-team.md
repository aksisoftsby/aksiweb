---
layout: post-en
title: "How to brief an offshore development team"
description: "A working checklist for briefing an offshore web or app team: what a quote needs, what to leave out, and what the scope document should return."
date: 2026-12-14
lang: en
published: false
noindex: false
reading_time: "8 min read"
faq:
  - q: "How long should a brief be?"
    a: "Long enough to answer six questions: what is being built, who uses it, what it connects to, what content exists already, when it is needed, and who signs off. That is usually one to three pages, not forty."
  - q: "Should the brief specify the technology?"
    a: "Only where you have a real constraint — an existing system, a hosting policy, a team that must maintain it afterwards. Otherwise describe the outcome and let the team propose the stack."
  - q: "What if we do not have designs yet?"
    a: "Send references and the page or screen list instead. A brief without design files is normal; a brief without a page list is not, because there is nothing to estimate against."
  - q: "How do we compare two quotes if the scope differs?"
    a: "Ask both teams to answer the same checklist line by line. Quotes that cannot be compared line by line are not comparable at all, whatever the totals say."
  - q: "What should come back from the team?"
    a: "A scope document listing inclusions, exclusions, assumptions, price and delivery window — in writing, before any invoice."
---

Offshore projects rarely fail because the code was bad. They fail because the team was asked to build something that was never defined, and by the time the gap appeared, the money had been spent.

A brief is not paperwork. It is the instrument that turns an intention into something two parties can be held to. This is the checklist we use when we sit on the receiving side of one.

## The six questions a brief has to answer

A quote is only as specific as the brief it is based on. Before writing anything else, answer these:

1. **What is being built?** A website, an internal system, an Android app, or a piece of one.
2. **Who uses it, and what do they do with it?** A warehouse clerk scanning stock is a different product from a customer browsing a catalogue.
3. **What must it connect to?** Existing accounting software, a payment provider, a CRM, a spreadsheet that still has to be imported.
4. **What content already exists?** Copy, images, product data, translations — or nothing yet.
5. **When is it needed, and what does that date depend on?** A launch event is a hard date; "as soon as possible" is not a date.
6. **Who approves the work?** One named person, not a committee. Every smooth project we have run had a single decision-maker on the client side.

If any of the six is missing, the estimate you receive will contain an assumption in its place. That assumption is where the argument starts three weeks later.

## The page list is the estimate

For a website, the single most useful attachment is a page list: every page, what is on it, and whether it already has content.

| Item | Why the team needs it |
|---|---|
| Page name and purpose | Turns into templates and navigation |
| Sections per page | Separates a copy of an existing layout from a new one |
| Content status | Entry work is billable and often forgotten |
| Language | A second language doubles templates and adds hreflang work |
| Forms and integrations | Each one has a delivery dependency |

A page list with content status is worth more than a moodboard. It is also the document that lets two different teams quote the same job, which is the only way to compare prices honestly.

For software, the equivalent is a module list or a screen flow. "A dashboard like Shopify but for our warehouse" is a direction, not a scope. "Goods received, stock adjustment, transfer between two locations, stock report by location" is a scope.

## What to include that teams often forget

- **Exclusions you care about.** If you do not want a login system in phase one, say so. It will be quoted otherwise.
- **The system that must keep working.** Replacing a site is easy; replacing a site without losing the URLs that currently rank is a different job.
- **Your review capacity.** A team can only move as fast as the feedback loop. If approvals take a week, put that in the plan rather than blaming the build later.
- **Access you can grant.** Repository, hosting, domain registrar, Google Play account. If these are held by an agency you are leaving, the brief should say so, because it changes the timeline.
- **Brand and legal constraints.** What must not change: typography, tone, a regulatory footer.

## What to leave out

- **Invented deadlines.** An unrealistic date does not buy speed; it buys a scope reduction that nobody documented.
- **A technology stack, unless it is a real constraint.** Specifying a framework to a team that does not use it is a way to pay for a learning curve.
- **Feature lists with no priority.** Twenty "must-haves" is the same as no priority. Mark the three that make the release worth shipping.

## What should come back

A brief goes out; a scope should come back. The difference between a quote and a scope is that a scope can be argued with:

- A list of what is included, item by item
- A list of what is not included
- Assumptions stated in plain language
- Price, in the currency the contract will use
- Delivery window, with the dependencies that could move it
- What happens at handover: repository, documentation, accounts

If a team answers with a single total and a promise, ask for the scope. If they cannot produce one, the price was never real.

## The checklist we would send you

Before you press send, confirm:

- [ ] One named approver on your side
- [ ] Page list or module list, with content or data status
- [ ] Systems that must be integrated, by name
- [ ] What already exists that must keep working
- [ ] Hard dates and what they depend on
- [ ] Explicit exclusions you care about
- [ ] Access you can grant, and access held by someone else
- [ ] Your review turnaround, stated honestly

That is a document of one or two pages. It is also the cheapest part of the whole project — and the part that decides whether the rest of it runs quietly.

## How this works with us

We quote from exactly this material. Send a page list or a module list and you get the scope document described above, with the price and the exclusions in the same file. If the brief is incomplete, we say which of the six questions is missing instead of guessing.

Next: [working with an Indonesian team from Australia or Singapore]({{ '/en/blog/working-with-an-indonesian-team-from-australia-or-singapore/' | relative_url }}) covers the review rhythm once the build starts. Prices are published on the [pricing page]({{ '/en/pricing/' | relative_url }}), and the [contact page]({{ '/en/contact/' | relative_url }}) lists what to attach.
