---
layout: post-en
title: "Custom application vs off-the-shelf software"
description: "When to buy software, when to build it, and what each choice costs after launch. A working checklist, including the cases where we refuse to build."
date: 2026-12-14
lang: en
published: false
noindex: false
reading_time: "10 min read"
faq:
  - q: "Should we build our own accounting or payroll system?"
    a: "No. Those are commodity problems with heavy legal requirements. Buy them, keep the data exportable, and build only the workflow that connects to them."
  - q: "How do we know the workflow is worth building?"
    a: "If the same sequence is repeated daily by several people, if it is how you win or keep customers, and if no product on the market models it without workarounds — that is the case for building."
  - q: "What does a custom system cost to keep running?"
    a: "More than the build price suggests: hosting, backups, dependency updates, and someone who understands the code. Budget for maintenance before you approve a build."
  - q: "Can we start with off-the-shelf and switch later?"
    a: "Yes, if the data can be exported in a usable form. Check the export before you subscribe, not after a year of records has accumulated."
  - q: "Do we need to own the source code?"
    a: "If the system becomes how the business operates, yes. Without it you are renting the ability to change your own process."
---

The order that usually works is: spreadsheet, then bought software, then custom. Most companies skip to the third step because the second one disappointed them, when the real problem was that they bought software for a problem it was never designed to solve.

This note is a way to tell the difference.

## The default should be to buy

Bought software wins whenever the problem is common. Accounting, payroll, email, project tracking, e-commerce, HR records, document storage: thousands of companies have already paid for the mistakes, and the products are cheap because the cost is spread.

The advantages are real and easy to forget:

- Someone else maintains it and absorbs the legal changes
- Support exists at 2am, in theory
- Hiring is easier because the tool is known
- The subscription is an operating cost, not a capital project

The disadvantages are equally real, and they all arrive after year one.

## Where off-the-shelf starts to hurt

**The workflow is the product.** If your competitive advantage is how you quote, schedule, price or fulfil, and the software cannot express it, your team will build a workaround. Workarounds live in spreadsheets, inboxes and memory. They are invisible to management and expensive to keep.

**Per-seat pricing meets a large team.** Every additional user is a negotiation with the finance director. Systems that should be used by warehouse staff, drivers or dealers end up restricted to the office because each login costs money.

**Integrations are shallow.** The product has an API, but not for the field you need, or the sync runs nightly and the counter staff need it live. The integration you were promised becomes a middleware project nobody budgeted for.

**The export is theoretical.** Data can leave, in a format that requires a consultant to rebuild meaning. Anything that holds your order history should be judged by the export, not the import.

**The process changes and the software does not.** You reorganise, add a branch, start selling online. The product's model is fixed. You adapt your business to the tool, which is fine until the tool is the constraint on growth.

## Where custom starts to pay

- The sequence is repeated daily by several people and no product models it
- The system must work offline or on poor connections
- Data must stay in your own infrastructure for contractual or legal reasons
- The system connects two bought products that do not talk to each other
- Access has to be given to many people, cheaply, with different permissions
- Reporting is the point, and the bought product's reports cannot answer the question

Note what is not on that list: "we want it to look modern". Software that exists to look modern is a marketing expense, not a system.

## The honest cost of custom

A custom application is not a one-off purchase. It is a small asset that has to be kept alive.

| Cost | What it means in practice |
|---|---|
| Build | The scoped module list, priced per module |
| Hosting and database | Your account, your bill, typically modest |
| Backups | Scheduled, tested, and restored at least once a year |
| Dependency updates | Framework and library upgrades, planned rather than deferred |
| Change requests | New reports, new rules, new integrations — normal work |
| Documentation | So the next developer, or your own staff, can operate it |
| The bus factor | Who understands this if the original developer is unavailable |

The last two are the ones companies skip, and they are the ones that decide whether the system survives a change of supplier. A custom build without documentation is a hostage situation with extra steps.

## The hybrid that usually wins

Most sensible stacks are not one or the other:

- Buy the commodity: accounting, payroll, e-commerce platform, email
- Build the edge: the quoting logic, the scheduling rules, the field app, the report the directors actually read
- Connect them with a documented integration, not a manual export

That pattern keeps the regulated parts of the business on software maintained by specialists, while the part that makes the company different is owned and shaped internally.

Our own products follow the same logic. [Aksisoft ERP]({{ '/en/products/aksisoft-erp/' | relative_url }}) handles sales, purchasing and stock across warehouses; [AksiSoft POS]({{ '/en/products/aksisoft-pos/' | relative_url }}) runs retail counters; [Aksi CRM]({{ '/en/products/aksi-crm/' | relative_url }}) holds pipeline and support. They exist because the same shapes kept appearing in client work. When a client's requirement fits one, we say so instead of quoting a custom build.

## A checklist to run before you commit

1. Which three sentences describe how the business actually works?
2. Does any product on the market already model those sentences? (Search properly, including products in other languages.)
3. If we used that product with a workaround, what would the workaround cost per month in staff time?
4. How does data leave the product, in what format, and who owns it?
5. What does the system need to do in three years that it does not do now?
6. Who will maintain the custom build, and do they exist yet?
7. Can the first phase be one module that is useful on its own?
8. What is the cost of stopping after phase one?

If question three produces a number larger than a build, custom is worth pricing. If question six has no answer, the build should not start.

## What we refuse

Some requests are declined, and it is worth being public about which:

- A custom accounting engine for a small business. Buy one.
- A custom payment gateway. Regulated, costly, and the bought versions are better.
- A custom email sending platform. Deliverability is its own discipline.
- A build with no named person on the client side who owns the decisions. It will stall, and the invoice will be blamed.

Refusing is cheaper for everyone than discovering it in month four.

## A short version

Buy what is common, build what is specific, and document both ends of the connection. Treat the custom part as an asset with a maintenance budget, not a project that ends at launch. And if the first version can be one module that pays for itself, ship that before promising the rest.

The service behind this is [custom application development]({{ '/en/services/custom-application-development/' | relative_url }}), and the companion note is [custom website vs template: how to decide]({{ '/en/blog/custom-website-vs-template-how-to-decide/' | relative_url }}).
