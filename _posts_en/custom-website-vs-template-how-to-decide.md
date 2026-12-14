---
layout: post-en
title: "Custom website vs template: how to decide"
description: "A practical way to choose between a theme and a custom build: the five questions that settle it, what each option really costs, and when a template is the better answer."
date: 2026-12-14
lang: en
published: false
noindex: false
reading_time: "9 min read"
faq:
  - q: "Is a custom website always better than a template?"
    a: "No. For a five-page brochure site with no integrations, a good theme is cheaper, faster and perfectly adequate. Custom pays off when the content model, the integrations or the design cannot be expressed in a theme without fighting it."
  - q: "How long does a custom build take compared with a theme?"
    a: "A theme can be live in a week. A custom build is usually measured in weeks rather than days because the layout, content model and redirects are built deliberately. The published scopes list delivery windows per package."
  - q: "Can we start with a template and move to custom later?"
    a: "Yes, and it is often sensible. Keep the URL structure and the content in a portable form, and the later rebuild becomes a migration rather than a restart."
  - q: "What makes a custom rebuild risky?"
    a: "Losing existing URLs and rankings, and taking the opportunity to rewrite all the copy at the same time. Map old URLs to new ones, and keep the content that already works."
  - q: "Who owns the site when it is finished?"
    a: "You do: the repository, the domain, the hosting account and the analytics. With a theme or a hosted builder, check what you can export before you commit."
---

Most website decisions are not really custom versus template. They are "which theme, and how much will we fight it". The custom discussion only becomes honest once you can name the page or the workflow that a theme cannot hold.

This note is a way to find that out before you pay anyone.

## What "template" actually means

Three different things get called a template, and they fail differently:

- **A theme for an existing CMS.** Cheap to start, dependent on whoever maintains the theme, and constrained by the theme's idea of a page.
- **A hosted site builder.** Fastest to launch, easiest for a non-developer to edit, and the hardest to leave with your structure intact.
- **A pre-built site sold as a package.** Usually a theme plus configuration. The quality varies more than the price does.

None of these is a trap. Each has a shape, and the job is to check whether your site has the same shape.

## The five questions that settle it

**1. Can you write the page list?** If the answer is "about six pages, standard structure", a theme will do it. If the list contains pages that only exist because of how your business works — a product comparison by specification, a quote calculator, a dealer locator — you are already outside the theme's defaults.

**2. Does the content have a structure the CMS does not have?** A theme gives you pages and posts. If your content is actually "projects, each with a client, a sector, a year and eight images", the theme will hold it badly and an editor will compensate with copy-paste. That is the first sign of a custom content model being cheaper over two years.

**3. Is the design doing commercial work?** A theme is fine when the design only has to look tidy. It is not fine when the layout is the argument — a pricing page that compares three tiers, a landing page built around one conversion, a catalogue where photographs carry the sale.

**4. Will the site have to talk to something?** A booking system, a CRM, a stock feed, a payment provider, a member area. Themes have plugins for the common cases and nothing for the specific one. Every integration that a theme does not support becomes custom work anyway, just custom work inside a structure you did not design.

**5. Will you keep it for more than two years?** A theme is a good deal if the site will be replaced before the theme's dependencies rot. It is a poor deal if you plan to add sections every quarter to a codebase nobody on your side understands.

Three or more answers pointing at "not really" is the signal. Not the budget.

## What each option costs, honestly

The build price is the least interesting number. The published starting points for a custom build are on the [pricing page]({{ '/en/pricing/' | relative_url }}) and they are deliberately modest at the entry level, because a one-page site is a one-page site whatever it is built with.

What moves the total:

| Cost | Theme | Custom |
|---|---|---|
| Initial build | Low | Higher |
| Editing by non-developers | Usually excellent | Needs a content model and an editing guide |
| Adding an unusual page | Depends on the theme author | Normal development work |
| Plugin or dependency updates | Inherited risk, often unattended | Yours to plan, but visible |
| Changing the design language | Often a rebuild | Incremental |
| Leaving the platform | Depends on export support | Repository is yours |
| Page speed | Depends on what the theme loads | Controlled, but only as good as the build |

The row that catches people is the last one. A custom site is not automatically fast; it is fast when images are sized, scripts are few and the developer cared. A theme is not automatically slow; it is slow when it ships eleven plugins and a slider.

## When a template is the right answer

Say so plainly, because it is common:

- Five to eight pages that describe a service
- No login, no payments, no integrations beyond a contact form
- Content that changes a few times a year
- A budget where a custom build would consume the marketing budget as well

A theme plus a week of proper configuration beats a custom build that had to cut corners to fit the budget. We have said this to clients and then not taken the work.

## When custom starts to pay

- The page list contains at least one page that is a tool, not a description
- Content needs fields the CMS does not have
- The site is part of a system: quotes, orders, stock, bookings
- The brand is the differentiator and the layout has to carry it
- You are rebuilding anyway, and the existing URLs and rankings must survive

That last point deserves its own paragraph.

## A rebuild is a migration, not a blank page

The most expensive mistake in a rebuild is treating it as a fresh start. Existing pages have addresses, and those addresses have history: links from directories, ads, emails, and search results. If they return a 404 after launch, the new site starts its ranking work from zero.

The minimum checklist:

1. Export the old URL list from the sitemap and analytics.
2. Map every old URL to a new one, one line each.
3. Redirect permanently, and keep the redirects in version control so they are not lost in the next rebuild.
4. Keep the page titles and descriptions that already earn clicks until you have a measured reason to change them.
5. Resubmit the sitemap and watch the coverage report for a month.

While doing this, resist rewriting all the content at the same time. If the redesign and the rewrite launch together, you cannot tell which one caused the traffic change.

## Questions to ask whoever builds it

- Which pages are included, and what happens to a page added later?
- Who owns the domain, hosting and repository on launch day?
- What is the update path for dependencies, and who is expected to run it?
- How are old URLs mapped?
- Is the content model documented, or will the next editor guess?

If a supplier cannot answer the third question, the site will be a historical artefact within two years.

## A short version

Use a theme when the site is a brochure and the content is stable. Build custom when the site does work — holds structured content, talks to another system, or carries a layout that is part of the sale. And whatever you choose, treat the URLs as an asset that has to be transferred, not as a detail of the old design.

The two services that cover this are [custom website development]({{ '/en/services/custom-website-development/' | relative_url }}) and [custom application development]({{ '/en/services/custom-application-development/' | relative_url }}). If you are weighing a system rather than a site, the companion note is [custom application vs off-the-shelf software]({{ '/en/blog/custom-application-vs-off-the-shelf-software/' | relative_url }}).
