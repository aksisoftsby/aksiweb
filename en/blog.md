---
layout: page
title: "Notes on offshore delivery"
description: "Working notes on outsourcing web and app development to Indonesia: writing a brief, running reviews across time zones, and taking handover."
eyebrow: "Notes"
permalink: /en/blog/
og_image: '/assets/img/og/aksisoft-og.jpg'
lang: en
---

These are working notes, not thought leadership. Each one covers a step that decides whether an offshore build goes smoothly: the brief, the review rhythm, and the handover at the end.

{% assign en_notes = site.posts_en | sort: "date" | reverse %}
{% if en_notes.size > 0 %}
<div class="portfolio-grid-2">
  {% for note in en_notes %}
  <article class="portfolio-card">
    <div class="portfolio-card-body">
      <p class="eyebrow">{{ note.date | date: "%-d %B %Y" }}{% if note.reading_time %} · {{ note.reading_time }}{% endif %}</p>
      <h2><a href="{{ note.url | relative_url }}">{{ note.title }}</a></h2>
      <p>{{ note.description }}</p>
      <div class="portfolio-card-actions">
        <a href="{{ note.url | relative_url }}" class="read-more">Read the note →</a>
      </div>
    </div>
  </article>
  {% endfor %}
</div>
{% else %}
<p>New notes are added to this page as they are published. Two are currently in editing: how to write a brief an offshore team can quote from, and how the working day overlaps with teams in Australia and Singapore.</p>
{% endif %}

## Before the notes are published

The same material is already on the service pages, in the form you need it when briefing a build:

- [Website development outsourcing]({{ '/en/services/website-static/' | relative_url }}) — scope items, published prices, revision rounds
- [Custom software and Android]({{ '/en/services/custom-app-android/' | relative_url }}) — modules, delivery rhythm, handover
- [Pricing]({{ '/en/pricing/' | relative_url }}) — every published starting point in one table
- [Australia]({{ '/en/australia/' | relative_url }}) and [Singapore]({{ '/en/singapore/' | relative_url }}) — shared working hours by city

If you would rather ask a question than read: [send a brief]({{ '/en/contact/' | relative_url }}).
