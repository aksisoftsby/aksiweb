---
layout: page
title: Our Portfolio
description: A collection of digital projects and products we have delivered for clients and users.
eyebrow: Our Work
permalink: /en/portfolio/
og_image: '/assets/img/og/portfolio-og.jpg'
lang: en
alt_url: "/portfolio/"
translation_key: portfolio-index
---

{% assign sorted_portfolio = site.portfolio_en | sort: 'order' %}
<div class="portfolio-grid-2">
  {% for item in sorted_portfolio %}
  <article class="portfolio-card">
    <a class="portfolio-shot" href="{{ item.url | relative_url }}">
      {% if item.image %}{% assign dpi = site.data.imgdims[item.image] %}
      <img src="{{ item.image | relative_url }}" alt="{{ item.title }} screenshot" {% if dpi %}width="{{ dpi.w }}" height="{{ dpi.h }}"{% endif %} loading="{% if forloop.index <= 2 %}eager{% else %}lazy{% endif %}" decoding="async">
      {% else %}
      <span class="portfolio-shot-fallback">{{ item.title }}</span>
      {% endif %}
    </a>
    <div class="portfolio-card-body">
      <p class="eyebrow">{{ item.category }}</p>
      <h3><a href="{{ item.url | relative_url }}">{{ item.title }}</a></h3>
      <p>{{ item.description }}</p>
      <div class="portfolio-card-actions">
        <a href="{{ item.url | relative_url }}" class="read-more">View details →</a>
        {% if item.site_url %}<a href="{{ item.site_url }}" target="_blank" rel="noopener noreferrer" class="read-more">Visit site →</a>{% endif %}
      </div>
    </div>
  </article>
  {% endfor %}
</div>

<div class="content-wrap" style="margin-top: 28px;">
  <h2>Aksisoft Products</h2>
  <p>Beyond client projects, we build our own digital products used by the public. Here is the lineup.</p>
  <div class="portfolio-product-grid">
    {% assign products = site.products_en | sort: 'product_order' %}
    {% for product in products %}
    <article class="portfolio-card">
      <a class="portfolio-shot" href="{{ product.url | relative_url }}">
        {% if product.hero_image %}{% assign dph = site.data.imgdims[product.hero_image] %}
        <img src="{{ product.hero_image | relative_url }}" alt="{{ product.product_name }} screenshot" {% if dph %}width="{{ dph.w }}" height="{{ dph.h }}"{% endif %} loading="lazy" decoding="async">
        {% else %}
        <span class="portfolio-shot-fallback">{{ product.product_name }}</span>
        {% endif %}
      </a>
      <div class="portfolio-card-body">
        <p class="eyebrow">{{ product.product_label | default: 'Product' }}</p>
        <h3><a href="{{ product.url | relative_url }}">{{ product.product_name }}</a></h3>
        <p>{{ product.description | truncate: 130 }}</p>
        <div class="portfolio-card-actions">
          <a href="{{ product.url | relative_url }}" class="read-more">View product →</a>
          {% if product.product_url %}<a href="{{ product.product_url }}" target="_blank" rel="noopener noreferrer" class="read-more">Visit {{ product.product_domain }} →</a>{% endif %}
        </div>
      </div>
    </article>
    {% endfor %}
  </div>
</div>

<div class="content-wrap" style="text-align: center; margin-top: 28px;">
  <h2>Ready to Start Your Project?</h2>
  <p>We are ready to help turn your digital ideas into reality.</p>
  <div class="hero-actions" style="justify-content: center;">
    <a href="{{ '/en/contact/' | relative_url }}" class="btn btn-primary">Contact Us Now</a>
    <a href="{{ '/en/services/' | relative_url }}" class="btn btn-outline">View Services</a>
  </div>
</div>
