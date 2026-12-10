---
layout: portfolio-en
title: "Toko Grosir Best — Online Wholesale & Retail Store"
description: "Our own wholesale online store: 48 products, QRIS payment, automatic shipping check, scheduled promos, and public API."
category: "Online Store"
image: /assets/img/portfolio/tokogrosirbest.webp
site_url: https://tokogrosirbest.aksisoft.web.id/
site_label: "tokogrosirbest.aksisoft.web.id"
gallery:
  - /assets/img/portfolio/tokogrosirbest-produk.webp
  - /assets/img/portfolio/tokogrosirbest-terlaris.webp
  - /assets/img/portfolio/tokogrosirbest-promo.webp
  - /assets/img/portfolio/tokogrosirbest-mobile.webp
order: 0
og_image: '/assets/img/og/portfolio-tokogrosirbest.jpg'
lang: en
alt_url: "/portfolio/tokogrosirbest/"
---

## About the Project

**Toko Grosir Best** is an online store we run ourselves — not just a demo. It carries health products, personal care, food & beverages, and daily necessities at wholesale prices, serving both retail and bulk orders shipped from our warehouse across Indonesia.

The reason is simple: we don't want to sell online-store services based on theory. So we built, operate, and use the store ourselves — complete with payments, shipping, inventory, and real customers. Everything you see on this page is a system genuinely used day to day.

The store runs at `tokogrosirbest.aksisoft.web.id`, a lightweight page with no heavy framework, and all its data (products, categories, promos, news, menus, sliders) comes from an API. That means the store owner only edits data, not code.

## Features That Work

- **48-product catalog** with search, category filters, popular tags, and 6 sort modes (best-selling, cheapest, biggest discount, newest, rating, price low/high)
- **Cart + checkout** with shipping address, order summary, and order status tracking from the payment page
- **Pay via QRIS** — one QR code, scannable from any m-banking or e-wallet app (GoPay, OVO, DANA, ShopeePay, LinkAja). Amount follows order total, verified automatically
- **Automatic shipping rates** via courier integration (JNE, J&T, SiCepat, Anteraja, Ninja, Pos Indonesia, TIKI) based on total order weight — rates calculated from actual weight, not estimated
- **Scheduled promos**: strikethrough pricing, discount badges, and countdown timers that stop automatically when the end date arrives. No "stray" promos forgotten and left running
- **Hero slider, navigation menu, and news pages** fully data-driven — swap banners or add articles without touching code
- **Dark mode** that follows system preference and persists on the visitor's device, applied before first paint to avoid a white flash
- **WhatsApp chat, about page, FAQ, terms of service, and privacy policy** ready to use
- **Affiliate page** with 124 recommended products and toggleable pricing per marketplace rules
- **Public API** (`/api/products`, `/api/categories`, `/api/promos`, `/api/news`, `/api/orders`) usable by apps or other integrations

## Results & Numbers

<div class="metrics-grid">
  <div class="metric-item">
    <strong>48 products live</strong>
    <p>4 categories and 16 brands, from vitamins to herbal tea</p>
  </div>
  <div class="metric-item">
    <strong>Rp 8.000 &ndash; Rp 80.000</strong>
    <p>Transparent price range shown from the listing</p>
  </div>
  <div class="metric-item">
    <strong>13,401 sold</strong>
    <p>Running order counter on the storefront</p>
  </div>
  <div class="metric-item">
    <strong>193 URLs indexed</strong>
    <p>Products, categories, news, and affiliate pages in sitemap</p>
  </div>
  <div class="metric-item">
    <strong>&plusmn; 7 KB HTML</strong>
    <p>First load without heavyweight JavaScript frameworks</p>
  </div>
  <div class="metric-item">
    <strong>7 couriers &amp; QRIS</strong>
    <p>Rates calculated from actual weight, pay from any app</p>
  </div>
</div>

That last point matters: this store was built to open on budget phones and village signals. No hundreds-of-kilobytes app wrapper to download before visitors see a product.

## Technical Notes

- Vanilla JavaScript front-end (± 60 KB logic + 44 KB page) with data-driven rendering; no React/Vue to keep first load light
- All dynamic content served via REST API on the same domain, behind Cloudflare with caching for assets and shell pages
- Product images, sliders, and news managed via media endpoints; article text written in Markdown and rendered client-side
- Color scheme: red `#e81028` with yellow accent `#f8c04f` — chosen so buy buttons and promo badges pop on both light and dark backgrounds
- Basic SEO in place: 193-URL sitemap, social metadata, breadcrumb structure, robots allowing catalog crawling
- QRIS merchant name officially registered under Aksisoft with NMID on the GPN network, so payments land in the business account, not a personal one## Want a Store Like This?

Toko Grosir Best proves we can handle both sides at once: building the system and running it. If you need an online store ready to sell today — complete with QRIS, automatic shipping rates, and a catalog you can manage yourself — we'll set it all up.
