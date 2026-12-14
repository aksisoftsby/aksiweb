---
layout: default
title: "Video Content Creation Services"
description: "Video content creation services for social media content, product promotions, company profiles, and business needs, delivered as finished files ready to upload."
permalink: /en/services/video-editing/
og_image: '/assets/img/og/layanan-video-editing.jpg'
lang: en
alt_url: "/layanan/video-editing/"
translation_key: service-video-editing
---

<div class="service-detail-page">
  <div class="container">
    <div class="service-hero service-hero--photo" style="--hero-photo:url('{{ '/assets/img/video-creator-hero.webp' | relative_url }}')"><h1>Video Content Creator</h1><p class="lead">I help turn footage into attention-grabbing videos that convey your message and are ready to publish.</p></div>
    <div class="service-overview">
      <h2>Video Content Creator for Business and Content</h2>
      <p>I transform raw footage into polished, platform-ready videos—from Reels, TikTok, and Shorts to promotional and company profile videos. Services include cutting, sequencing, transitions, color correction, audio, text, subtitles, and licensed or client-provided music.</p>
      <div class="benefits-grid">
        <div class="benefit-card"><div class="benefit-icon">📱</div><h3>Ready for Social Media</h3><p>Vertical, square, or horizontal formats tailored to channel requirements.</p></div>
        <div class="benefit-card"><div class="benefit-icon">✨</div><h3>Professional Look</h3><p>Editing consistent with your visual identity and brand guidelines.</p></div>
        <div class="benefit-card"><div class="benefit-icon">💬</div><h3>Clearer Message</h3><p>Subtitles and motion text help audiences grasp the core message.</p></div>
        <div class="benefit-card"><div class="benefit-icon">🔁</div><h3>Targeted Revisions</h3><p>Revision rounds included per package to ensure results match the brief.</p></div>
        <div class="benefit-card"><div class="benefit-icon">🎞</div><h3>Content Creator Style</h3><p>Editing follows current social media content trends.</p></div>
      </div>
    </div>
    <div class="service-features"><h2>Service Scope</h2><div class="features-list">
      <div class="feature-item">✓ Footage selection and story sequencing</div><div class="feature-item">✓ Cutting, transitions, and dynamic pacing</div><div class="feature-item">✓ Basic color correction</div><div class="feature-item">✓ Background music and sound effects from client assets or licensed library</div><div class="feature-item">✓ Text, titles, and Indonesian subtitles</div><div class="feature-item">✓ Logo, lower thirds, and simple graphics</div><div class="feature-item">✓ Export per platform specifications</div><div class="feature-item">✓ Final files ready to upload</div>
    </div></div>
    <div class="pricing-section"><h2>Video Content Creator Pricing Packages</h2><p class="section-note">Prices apply per production package. Custom needs are calculated based on duration, complexity, and available assets.</p><div class="pricing-grid">
      <div class="pricing-card"><div class="pricing-header"><h3>Reels / Shorts Package</h3><div class="price">{{ site.service_prices_en.video_short }}</div><p class="price-desc">Short vertical content for social media</p></div><ul class="pricing-features"><li>✓ 1 video up to 60 seconds</li><li>✓ 9:16 format</li><li>✓ Editing of up to 5 minutes of footage</li><li>✓ Subtitles and simple text</li><li>✓ Background music from client assets/licensed library</li><li>✓ 1 minor revision</li><li>✓ Estimated 3 business days</li></ul><a href="/en/contact/?subject=Reels%20Video%20Package" class="btn btn-primary">Order Package</a></div>
      <div class="pricing-card featured"><div class="badge">Popular Choice</div><div class="pricing-header"><h3>Promo Package</h3><div class="price">{{ site.service_prices_en.video_promo }}</div><p class="price-desc">For product and business promotion</p></div><ul class="pricing-features"><li>✓ 1 promo video up to 3 minutes</li><li>✓ Landscape or portrait format</li><li>✓ Editing of up to 20 minutes of footage</li><li>✓ Color correction, subtitles, and simple graphics</li><li>✓ Intro/outro with logo</li><li>✓ 2x minor revisions</li><li>✓ Estimated 5–7 business days</li></ul><a href="/en/contact/?subject=Promo%20Video%20Package" class="btn btn-primary">Order Package</a></div>
      <div class="pricing-card"><div class="pricing-header"><h3>Company Profile Package</h3><div class="price">{{ site.service_prices_en.video_company }}</div><p class="price-desc">Brand story for company profile</p></div><ul class="pricing-features"><li>✓ 1 video up to 5 minutes</li><li>✓ Flow planning from client brief and footage</li><li>✓ Editing up to 45 minutes of footage</li><li>✓ Color grading, subtitles, and brand graphics</li><li>✓ 2 aspect ratios (16:9 and 9:16)</li><li>✓ 3x minor revisions</li><li>✓ Estimated 7–10 business days</li></ul><a href="/en/contact/?subject=Company%20Profile%20Video%20Package" class="btn btn-primary">Consultation</a></div>
    </div><p class="section-note">Footage, final script, logo, and brand guidelines provided by client. Filming, voice-over, complex animation, and concept-change revisions billed separately upon approval.</p></div>
    <div class="process-section"><h2>Workflow</h2><div class="timeline"><div class="timeline-item"><div class="timeline-number">1</div><h4>Brief</h4><p>Define goals, audience, platform, duration, and references.</p></div><div class="timeline-item"><div class="timeline-number">2</div><h4>Materials</h4><p>Send footage, logo, script, and supporting assets.</p></div><div class="timeline-item"><div class="timeline-number">3</div><h4>Editing</h4><p>We assemble the video and send a preview for review.</p></div><div class="timeline-item"><div class="timeline-number">4</div><h4>Finalization</h4><p>Revisions per package, then deliver final files.</p></div></div></div>
    <div class="video-gallery-section">
      <h2>Video Content Creator Gallery</h2>
      <p class="section-note">Collection of video projects—product, promo, event, and creator content. Videos don't autoplay; click play to watch.</p>
      <div class="video-grid">
        {% for video in site.data.videos_en %}
        <figure class="video-card">
          <div class="video-frame">
            <video controls preload="none" playsinline width="640" height="1138"
                   poster="{{ video.poster | relative_url }}">
              <source src="{{ video.src | relative_url }}" type="video/mp4">
              Your browser does not support video playback.
            </video>
          </div>
          <figcaption>
            <div class="video-meta">
              <span class="video-cat">{{ video.category }}</span>
              <span class="video-time">{{ video.duration }}</span>
            </div>
            <h3>{{ video.title }}</h3>
            <p>{{ video.description }}</p>
          </figcaption>
        </figure>
        {% endfor %}
      </div>
    </div>
    <div class="portfolio-download">
      <div class="pd-copy">
        <h3>Video Content Creator Portfolio</h3>
        <p>See our work directly—AI video, social media content, and visual storytelling—in the portfolio below.</p>
      </div>
      <a href="{{ '/assets/downloads/PORTOFOLIO-ANISIA-TRILENIA.pdf' | relative_url }}" class="btn btn-outline" download>Download Portfolio (PDF · 3.1 MB) ↓</a>
    </div>
    <div class="cta-section"><h2>Ready to Create More Engaging Videos?</h2><p>Send your brief and reference examples for a package recommendation.</p><a href="/en/contact/?subject=Video%20Content%20Creator%20Consultation" class="btn btn-large">Consult Now</a></div>
  </div>
</div>
