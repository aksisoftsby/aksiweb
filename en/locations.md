---
layout: page
title: "Cities and countries we work with"
seo_title: "Cities we cover: website and app development"
description: "Every city we publish a page for, grouped by country, with the local working hours, privacy rules and payment details for website and app projects."
permalink: /en/locations/
og_image: '/assets/img/og/aksisoft-og.jpg'
lang: en
---

<p class="section-note">Fifty cities, two services. Each page carries the working-hours overlap with Surabaya, the privacy rules that apply, the currency, and the same published starting prices. If your city is not listed, the two service pages and the pricing page cover the same ground.</p>

{% assign groups = site.seo_articles_en | group_by: "country_name" | sort: "name" %}
{% for g in groups %}
<h2 id="{{ g.name | slugify }}">{{ g.name }}</h2>
<ul class="locations-list">
  {% assign cities = g.items | where: "service_key", "website" | sort: "city" %}
  {% for w in cities %}
  <li>
    <strong>{{ w.city }}</strong> —
    <a href="{{ w.url | relative_url }}">website</a> ·
    <a href="{{ '/en/custom-application-development/' | append: w.slug | append: '/' | relative_url }}">app</a>
  </li>
  {% endfor %}
</ul>
{% endfor %}

<h2>Not on the list?</h2>
<p>The two core service pages explain scope, process and prices without a city attached: <a href="/en/services/custom-website-development/">custom website development</a> and <a href="/en/services/custom-application-development/">custom application development</a>. Published starting prices are on the <a href="/en/pricing/">pricing page</a>.</p>
