---
layout: post-en
title: "Working with an Indonesian dev team"
description: "Time zone overlap with Australia and Singapore, how to run reviews across a one to four hour gap, and what a proper handover looks like."
date: 2026-12-14
lang: en
published: false
noindex: false
reading_time: "9 min read"
faq:
  - q: "How many hours do Australian and Singaporean teams share with a team in Surabaya?"
    a: "On a standard 9–5 day: 7 hours from Singapore or Perth, 5 from Brisbane, and 5 from Sydney or Melbourne outside daylight saving — 4 while it runs."
  - q: "Do we need daily calls?"
    a: "No. Written scope, a staging URL and written review notes cover most decisions. Calls are better spent on the few choices a document cannot settle."
  - q: "Who should attend the handover?"
    a: "Whoever will maintain the site or app afterwards. A handover to a manager who will not touch the repository wastes the transfer."
  - q: "What should be transferred at handover?"
    a: "Repository access, hosting and domain control, store listing ownership, a build note covering structure and deployment, and a short editing guide."
  - q: "What is the most common mistake in an offshore project?"
    a: "Reviewing only at the end. A build reviewed once, in week eight, turns every small misunderstanding into a change request."
---

The time difference between Indonesia and its neighbours is small enough that it is easy to assume nothing changes. Something does: the shape of the working day. A team in Surabaya starts before you do and finishes before you do, which is useful if the review rhythm is planned and awkward if it is not.

These are the mechanics we use, stated plainly enough to copy.

## The overlap, in numbers

Indonesia runs on WIB in the west, UTC+7, with no daylight saving. On a standard 9–5 day on both sides:

| Your city | Shared hours with 09:00–17:00 WIB |
|---|---|
| Singapore (UTC+8, no DST) | 7 |
| Perth (UTC+8, no DST) | 7 |
| Brisbane (UTC+10, no DST) | 5 |
| Adelaide (UTC+9:30 / +10:30) | 5.5, or 4.5 during DST |
| Sydney, Melbourne, Canberra, Hobart (UTC+10 / +11) | 5, or 4 during DST |
| Auckland (UTC+12 / +13) | 3, or 2 during DST |
| London (UTC+0 / +1) | 1, or 2 during DST |

The important detail is where the overlap sits. Sydney's 9am is Surabaya's 6am, so a shared window of five hours is mostly your afternoon — 12:00 to 17:00 in Sydney, 09:00 to 14:00 in Surabaya. If your decision-maker is unavailable after lunch, the project will move slowly no matter how good the team is.

## The rhythm that works

**1. Work moves overnight.** The team builds during its day. By the time your morning starts, the changes are on a staging URL. Your review does not wait for anyone to wake up.

**2. Reviews are written.** "Looks good, but the pricing table breaks on mobile" is a review. It can be actioned in the next build without scheduling anything. Recorded screen walkthroughs are the next best option when a paragraph is too slow.

**3. Calls are for decisions, not status.** Status belongs in a written note. A call is worth its coordination cost when the team needs to hear how you actually work, or when two reasonable options need one owner to choose.

**4. Scope changes are written before they are built.** The single habit that keeps offshore projects predictable is refusing verbal change requests. Not because the team is difficult — because a verbal change is invisible in the next invoice.

## What to expect in the first two weeks

A build that starts well looks unremarkable: a scope document you can read in ten minutes, a staging environment, and a first page or module that is clearly rough but structurally right. That first artefact is the one to scrutinise hardest. If a layout is wrong at page one, it will be wrong on page twenty, and it is cheaper to argue about at page one.

What is worth flagging early, in writing:

- A missing content piece that blocks a template
- A design that cannot be built responsively without a decision
- An integration whose credentials have not arrived
- A deadline that assumed review would take two days and it has taken six

None of these are failures. All of them are cheap in week two and expensive in week nine.

## Handover is a step, not an event

The end of an offshore project is where most of the long-term value is created or lost. A handover that consists of a zip file and a login is not a handover.

What should change hands:

1. **Repository access** in your own account, not a copy on someone else's.
2. **Hosting, domain and DNS** under your control, with the registrar confirmed in your name.
3. **Store listing** owned by your Google Play developer account, with the release keys accounted for.
4. **A build note** covering structure, dependencies, deployment steps and the non-obvious decisions.
5. **An editing guide** for whoever updates content next.
6. **Analytics and Search Console** on your accounts, not the team's.

Test it the way you would test a disaster: ask someone on your side to deploy a small change using only the documentation, while the original team watches but does not touch the keyboard. If that fails, the handover is not finished.

## The mistakes that cost the most

- **Reviewing only at the end.** One review in week eight turns every small misunderstanding into a change request.
- **A committee as approver.** Two approvers with different opinions stop a build more effectively than any technical problem.
- **No staging environment.** If review means "look at it after launch", there is no review.
- **Content written after the build.** Copy that arrives late changes layouts, and layouts are the expensive part.
- **Handover to someone who will not maintain it.** Transfer to the person who will actually open the repository.

## Working with us

We run projects on this rhythm: written scope, staging reviews, decisions in the shared window, handover with documentation. The overlap tables are on the [Australia]({{ '/en/australia/' | relative_url }}) and [Singapore]({{ '/en/singapore/' | relative_url }}) pages, the scope items are on [custom website development]({{ '/en/services/custom-website-development/' | relative_url }}) and [custom application development]({{ '/en/services/custom-application-development/' | relative_url }}), and published prices are on the [pricing page]({{ '/en/pricing/' | relative_url }}).

If you are still writing the brief, start with [how to brief an offshore development team]({{ '/en/blog/how-to-brief-an-offshore-development-team/' | relative_url }}).
