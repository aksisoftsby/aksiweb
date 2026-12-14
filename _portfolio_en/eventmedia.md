---
layout: portfolio-en
title: "EventMedia.id — Event Catalog & Directory"
description: "EventMedia.id vendor event catalog and directory: catalog by category & city, event submission with moderation, paid directory, and public API."
category: "Catalog & Directory"
image: /assets/img/portfolio/eventmedia.webp
site_url: https://eventmedia.my.id/
site_label: "eventmedia.my.id"
gallery:
  - /assets/img/portfolio/eventmedia-event.webp
  - /assets/img/portfolio/eventmedia-direktori.webp
  - /assets/img/portfolio/eventmedia-artikel.webp
  - /assets/img/portfolio/eventmedia-kota.webp
order: 8
og_image: '/assets/img/og/portfolio-eventmedia.jpg'
lang: en
alt_url: "/portfolio/eventmedia/"
translation_key: case-eventmedia
---

## The problem
EventMedia.id is an event catalog platform and vendor directory for organizers and attendees in Indonesia. The site runs at `eventmedia.my.id` under the EventMedia.id brand. It serves two sides simultaneously: visitors search for concerts, seminars, workshops, or festivals by category and city; while venue owners, cafes, hotels, sound system rentals, and event organizers register their businesses in the directory to be discovered by event committees.

All publicly submitted events do not go live immediately. Submissions enter a moderation queue, are reviewed by an admin, and only then published — ensuring the catalog isn't flooded with fake or duplicate events. Data displayed on public pages is served via a JSON API with open documentation, allowing the platform to be reused by other applications or integrations.

## The solution
- **Event catalog** with search by event/venue name, city and category filters, and format separation (All, Offline, Online)
- **8 categories** (concert, seminar, workshop, festival, talk show, competition, exhibition, community) and **8 city pages** with destination images
- **Event detail page**: date, venue, city, organizer, and a ticket access button linking to the organizer
- **Public Submit Event form** with poster upload; enters admin moderation before going live
- **Venue & vendor directory** — hotels and lodging, restaurants/cafes, building venues, sound system rentals, up to event organizers — with search and city filters
- **Paid directory registration** IDR 20,000 one-time for lifetime, no per-transaction commission
- **Articles & inspiration** covering tips, insights, and guides on choosing events
- **Google Login** for users, plus a separate admin panel for event moderation and directory management
- **Documented public API** (OpenAPI 3.0.3, 25 endpoints): events, categories, cities, tags, news, directory, statistics, media upload, up to admin authentication
- **Dark mode**, responsive layout, and social metadata on every page

## Result
<div class="metrics-grid">
  <div class="metric-item">
    <strong>39 URLs indexed</strong>
    <p>Events, categories, cities, directory, and articles in sitemap</p>
  </div>
  <div class="metric-item">
    <strong>25 API endpoints</strong>
    <p>Public and admin, documented in OpenAPI 3.0.3 specification</p>
  </div>
  <div class="metric-item">
    <strong>8 events, 6 live</strong>
    <p>The rest awaiting moderation — submission flow is live</p>
  </div>
  <div class="metric-item">
    <strong>8 categories &amp; 8 cities</strong>
    <p>Taxonomy structure ready to extend without code changes</p>
  </div>
  <div class="metric-item">
    <strong>6 directory profiles</strong>
    <p>Vendors and venues registered in the catalog</p>
  </div>
  <div class="metric-item">
    <strong>IDR 20,000 one-time</strong>
    <p>Directory registration fee, no per-transaction commission</p>
  </div>
</div>

The figures above are read directly from `/api/stats` and `sitemap.xml` when this portfolio page was written, not estimates. The catalog is indeed still small because the platform is new — what's complete is the system: submissions, moderation, paid directory, and the API.

## How it is built
- Front-end uses Tailwind and vanilla JavaScript; all content is fetched from a JSON API on the same domain, so adding events or articles doesn't touch the display code
- API runs behind Cloudflare; images and posters are uploaded to CDN via the `/api/upload` endpoint with file availability checks
- Admin panel handles event moderation (approve/reject) and directory CRUD, with authentication separate from user Google accounts
- `robots.txt` blocks `/admin`, `/adminlogin`, and `/api/admin/` from search engine crawling
- Clean URL structure per content type: `/event/{slug}`, `/directory/{slug}`, `/article/{slug}`; category and city filters use parameters `/event?kategori=` and `/event?kota=`
- API documentation is publicly available at `/apidocs`, including response examples and pagination standards
