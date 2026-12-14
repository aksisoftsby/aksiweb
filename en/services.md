---
layout: page
title: "Our Services"
description: "Eight services from one team: websites, custom software, Android apps, SEO, email marketing, ads and video editing."
eyebrow: "Services"
permalink: /en/services/
og_image: '/assets/img/og/layanan-og.jpg'
lang: en
alt_url: "/layanan/"
translation_key: services-index
---

<style>
.service-tabs { display: flex; gap: 12px; flex-wrap: wrap; margin-bottom: 30px; }
.service-tab { padding: 14px 24px; border: 2px solid var(--line); border-radius: 12px; background: var(--card); cursor: pointer; font-weight: 700; transition: all 0.3s ease; }
.service-tab:hover { border-color: var(--brand); transform: translateY(-2px); }
.service-tab.active { background: var(--brand); color: white; border-color: var(--brand); }
.service-content { display: none; animation: fadeIn 0.4s ease; }
.service-content.active { display: block; }
@keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
.package-card { background: var(--card); border: 2px solid var(--line); border-radius: 16px; padding: 28px; margin-bottom: 20px; transition: all 0.3s ease; }
.package-card:hover { border-color: var(--brand); box-shadow: var(--shadow); transform: translateY(-3px); }
.package-card h4 { font-size: 1.5rem; margin: 0 0 12px; color: var(--brand); }
.package-card .price { font-size: 1.8rem; font-weight: 800; margin-bottom: 16px; color: var(--text); }
.package-card ul { list-style: none; padding: 0; margin: 0 0 20px; }
.package-card li { padding: 8px 0; border-bottom: 1px solid var(--line); }
.package-card li:last-child { border-bottom: none; }
.package-card li::before { content: "✓"; color: var(--brand); font-weight: 900; margin-right: 10px; }
.feature-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 16px; margin-top: 24px; }
.feature-item { background: var(--card); border: 1px solid var(--line); border-radius: 12px; padding: 16px; }
.feature-item strong { display: block; margin-bottom: 6px; color: var(--brand); }
</style>

<div class="service-tabs">
  <button class="service-tab active" onclick="showService('static')">Static Website</button>
  <button class="service-tab" onclick="showService('dynamic')">Dynamic News Website</button>
  <button class="service-tab" onclick="showService('seo')">SEO Website</button>
  <button class="service-tab" onclick="showService('video')">Video Content Creator</button>
  <button class="service-tab" onclick="showService('app')">Custom App & Android</button>
  <button class="service-tab" onclick="showService('email')">Email Marketing</button>
  <button class="service-tab" onclick="showService('google-ads')">Google Ads</button>
  <button class="service-tab" onclick="showService('social-ads')">Social Media Ads</button>
</div>

<!-- Website Static -->
<div id="static" class="service-content active">
  <h2>Static Website Development Services</h2>
  <p>Static websites are ideal for landing pages, company profiles, and portfolios. Fast, secure, and SEO-friendly.</p>
  
  <div class="price-table-row row-3">
  <div class="package-card">
    <h4>Basic Package</h4>
    <div class="price">IDR 1,500,000</div>
    <ul>
      <li>1 Landing Page</li>
      <li>Responsive Design (Mobile-Friendly)</li>
      <li>WhatsApp Button Integration</li>
      <li>Basic SEO</li>
      <li>Free Hosting for 1 Year</li>
      <li>2 Revisions</li>
    </ul>
    <a href="/en/contact/" class="btn primary">Choose Package</a>
  </div>
  
  <div class="package-card">
    <h4>Standard Package</h4>
    <div class="price">IDR 3,000,000</div>
    <ul>
      <li>3-5 Pages (Home, About, Services, Contact)</li>
      <li>Custom Premium Design</li>
      <li>WhatsApp & Email Form Integration</li>
      <li>On-Page SEO Optimization</li>
      <li>Google Maps Integration</li>
      <li>Free Hosting 1 Year + .com Domain</li>
      <li>5 Revisions</li>
    </ul>
    <a href="/en/contact/" class="btn primary">Choose Package</a>
  </div>
  
  <div class="package-card">
    <h4>Premium Package</h4>
    <div class="price">IDR 5,000,000</div><ul>
 <li>Unlimited Pages</li>
      <li>Exclusive Custom Design</li>
      <li>Multi-language Support</li>
      <li>Advanced SEO Setup</li>
      <li>Google Analytics Integration</li>
      <li>Social Media Integration</li>
      <li>Premium Hosting 1 Year + .com Domain</li>
      <li>Unlimited Revisions</li>
      <li>Free 3-Month Maintenance</li>
    </ul>
    <a href="/en/contact/" class="btn primary">Choose Package</a>
  </div>
  </div>
</div>

<!-- Website News Dynamic -->
<div id="dynamic" class="service-content">
  <h2>Dynamic News Website Development Service</h2>
  <p>Dynamic news website with CMS for easy content management. Suitable for news portals, online magazines, and corporate blogs.</p>
  
  <div class="price-table-row row-3">
  <div class="package-card">
    <h4>News Basic Package</h4>
    <div class="price">IDR 4,500,000</div>
    <ul>
      <li>CMS Admin Panel (Login Dashboard)</li>
      <li>Article Categories & Tags</li>
      <li>Image & Video Upload</li>
      <li>Responsive Design</li>
      <li>Comment System</li>
      <li>Basic SEO</li>
      <li>1 Year Hosting</li>
      <li>CMS Usage Training</li>
    </ul>
    <a href="/en/contact/" class="btn primary">Choose Package</a>
  </div>
  
  <div class="package-card">
    <h4>News Pro Package</h4>
    <div class="price">IDR 7,500,000</div>
    <ul>
      <li>CMS Multi-user (Editor, Author, Admin)</li>
      <li>Unlimited Categories & Tag System</li>
      <li>Featured Article & Slider Homepage</li>
      <li>Video Embed (YouTube, Vimeo)</li>
      <li>Comment Moderation</li>
      <li>Advanced SEO + Sitemap</li>
      <li>Google AdSense Ready</li>
      <li>Social Share Buttons</li>
      <li>Premium Hosting 1 Year + Domain</li>
      <li>Training & Documentation</li>
    </ul>
    <a href="/en/contact/" class="btn primary">Choose Package</a>
  </div>
  
  <div class="package-card">
    <h4>News Enterprise Package</h4>
    <div class="price">IDR 12,000,000</div>
    <ul>
      <li>Custom CMS with Full Features</li>
      <li>Multi-author with Role Management</li>
      <li>Scheduled Publishing</li>
      <li>Newsletter Subscription</li>
      <li>Analytics Dashboard</li>
      <li>AMP (Accelerated Mobile Pages)</li>
      <li>Push Notifications</li>
      <li>API Integration</li>
      <li>Cloud Hosting 1 Year + Premium Domain</li>
      <li>Priority Support 6 Months</li>
    </ul>
    <a href="/en/contact/" class="btn primary">Choose Package</a>
  </div>
  </div>
</div>

<!-- SEO Website -->
<div id="seo" class="service-content">
  <h2>Website SEO Services</h2>
  <p>Streamline your technical foundation, content, and business profile on Google — then track results through transparent reporting.</p>

  <div class="price-table-row row-3">
  <div class="package-card">
    <h4>Initial Optimization Setup</h4>
    <div class="price">{{ site.service_prices_en.seo_setup }}</div>
    <ul>
      <li>Complete Technical Audit & Findings Report</li>
      <li>Research Up to 20 Priority Keywords</li>
      <li>On-Page Fixes for Up to 10 Main Pages</li>
      <li>Google Search Console & Analytics Setup</li>
      <li>Sitemap, robots.txt, & Basic Schema</li>
      <li>Google Business Profile Optimization</li>
      <li>Follow-up Recommendations</li>
    </ul>
    <a href="/en/contact/?subject=SEO%20Setup%20Package" class="btn primary">Start with Audit</a>
  </div>

  <div class="package-card">
    <h4>Retainer Starter</h4>
    <div class="price">{{ site.service_prices_en.seo_starter }}</div>
    <ul>
      <li>Monthly Ranking & Traffic Monitoring</li>
      <li>On-Page Optimization for Up to 5 Pages/Month</li>
      <li>1 Optimized Blog Article per Month</li>
      <li>Google Business Profile Management</li>
      <li>Fix Emerging Technical Issues</li><li>Monthly Report and 30-Minute Consultation</li>
      <li>Minimum 6-Month Contract</li>
    </ul>
    <a href="/en/contact/?subject=SEO%20Starter%20Package" class="btn primary">Choose Package</a>
  </div>

  <div class="package-card">
    <h4>Retainer Growth</h4>
    <div class="price">{{ site.service_prices_en.seo_growth }}</div>
    <ul>
      <li>All Starter Package Contents</li>
      <li>4 Optimized Articles per Month</li>
      <li>Competitor Research for Priority Keywords</li>
      <li>Optimization of up to 10 Pages/Month</li>
      <li>Topic Development and Internal Linking</li>
      <li>Advanced Schema and Speed Optimization</li>
      <li>60-Minute Evaluation Meeting</li>
    </ul>
    <a href="/en/contact/?subject=SEO%20Growth%20Package" class="btn primary">Choose Package</a>
  </div>
  </div>

  <div class="feature-grid">
    <div class="feature-item">
      <strong>🔍 Data-Driven</strong>
      <p>Priorities from Search Console, not guesswork</p>
    </div>
    <div class="feature-item">
      <strong>🎯 Search Intent</strong>
      <p>Focus on keywords prospective buyers search for</p>
    </div>
    <div class="feature-item">
      <strong>🏗️ Long-Term Asset</strong>
      <p>Results don't stop when promo budget ends</p>
    </div>
    <div class="feature-item">
      <strong>📊 Transparent Reporting</strong>
      <p>Work, keyword positions, and obstacles documented as-is</p>
    </div>
  </div>
  <p><em>Does not include premium SEO tools, backlink purchases, articles beyond quota, or major developer work. No guarantee of #1 ranking — what we deliver is technical foundation, content, and consistency.</em></p>
  <p><a href="/en/services/seo-website/" class="btn primary">View Service Details</a></p>
</div>

<!-- Content Creator Video -->
<div id="video" class="service-content">
  <h2>Video Content Creator</h2>
  <p>Turn footage into engaging videos for Reels, TikTok, ads, to company profiles. Ideal for businesses actively creating content.</p>

  <div class="price-table-row row-3">
  <div class="package-card">
    <h4>Reels / Shorts Package</h4>
    <div class="price">{{ site.service_prices_en.video_short }}</div>
    <ul>
      <li>1 Video up to 60 Seconds</li>
      <li>Vertical 9:16 Format</li>
      <li>Editing Footage up to 5 Minutes</li>
      <li>Subtitles and Simple Text</li>
      <li>Licensed Background Music</li>
      <li>1x Minor Revision</li>
      <li>Estimated 3 Business Days</li>
    </ul>
    <a href="/en/contact/?subject=Reels%20Video%20Editing%20Package" class="btn primary">Choose Package</a>
  </div>

  <div class="package-card">
    <h4>Promo Package</h4>
    <div class="price">{{ site.service_prices_en.video_promo }}</div>
    <ul>
      <li>1 Promo Video up to 3 Minutes</li>
      <li>Landscape / Portrait Format</li>
      <li>Editing Footage up to 20 Minutes</li>
      <li>Color Correction, Subtitles, Simple Graphics</li>
      <li>Intro/Outro with Logo</li>
      <li>2x Minor Revisions</li>
      <li>Estimated 5–7 Business Days</li>
    </ul>
    <a href="/en/contact/?subject=Promo%20Video%20Editing%20Package" class="btn primary">Choose Package</a>
  </div>

  <div class="package-card">
    <h4>Company Profile Package</h4>
    <div class="price">{{ site.service_prices_en.video_company }}</div>
    <ul>
      <li>1 Video up to 5 Minutes</li>
      <li>Storyline Development from Brief and Client Footage</li>
      <li>Editing Footage up to 45 Minutes</li>
      <li>Color Grading, Subtitles, Brand Graphics</li>
      <li>2 Aspect Ratio Versions (16:9 and 9:16)</li>
      <li>3x Minor Revisions</li>
      <li>Estimated 7–10 Business Days</li>
    </ul>
    <a href="/en/contact/?subject=Company%20Profile%20Video%20Editing%20Package" class="btn primary">Choose Package</a>
  </div></div>

  <div class="feature-grid">
    <div class="feature-item">
      <strong>🎬 Social Media Ready</strong>
      <p>Vertical, square, or horizontal formats per channel</p>
    </div>
    <div class="feature-item">
      <strong>✨ Professional Look</strong>
      <p>Consistent editing aligned with your brand visual identity</p>
    </div>
    <div class="feature-item">
      <strong>💬 Clearer Message</strong>
      <p>Subtitles and motion text help audience understand the video</p>
    </div>
    <div class="feature-item">
      <strong>🔁 Targeted Revisions</strong>
      <p>Revision rounds per package to ensure results match the brief</p>
    </div>
  </div>
  <p><em>Footage, scripts, and brand assets provided by client. Filming, voice-over, and complex animation incur separate fees.</em></p>
  <p><a href="/en/services/video-editing/" class="btn primary">View Service Details</a></p>
</div>

<!-- Aplikasi Custom & Android -->
<div id="app" class="service-content">
  <h2>Custom & Android App Development Services</h2>
  <p>Build apps that follow how your business works. Available for custom app (web/dashboard) and Android app development.</p>

  <div class="price-table-row row-3">
  <div class="package-card">
    <h4>Custom App MVP</h4>
    <div class="price">{{ site.service_prices_en.custom_app }}</div>
    <ul>
      <li>Discovery and Feature Requirements Compilation</li>
      <li>Responsive Web App (max. 5 core modules/pages)</li>
      <li>Standard UI and Basic Dashboard</li>
      <li>Login and Basic User Roles</li>
      <li>Simple Database and API</li>
      <li>Functional Testing and 2 Revision Rounds</li>
      <li>Estimated 4–8 Weeks</li>
    </ul>
    <a href="/en/contact/?subject=Custom%20App%20Consultation" class="btn primary">Select Package</a>
  </div>

  <div class="package-card">
    <h4>Android App MVP</h4>
    <div class="price">{{ site.service_prices_en.android_app }}</div>
    <ul>
      <li>Discovery and App Flow Design</li>
      <li>Up to 8 Main Screens</li>
      <li>Login and Basic User Profile</li>
      <li>Single API/Simple Backend Integration</li>
      <li>Testing on Android Devices</li>
      <li>Release Build Preparation and Publishing Guide</li>
      <li>2 Rounds of Minor UI Revisions</li>
      <li>Estimated 6–10 Weeks</li>
    </ul>
    <a href="/en/contact/?subject=Android%20App%20Consultation" class="btn primary">Select Package</a>
  </div>

  <div class="package-card">
    <h4>Advanced Development</h4>
    <div class="price">{{ site.service_prices_en.app_advanced }}</div>
    <ul>
      <li>Requirements Audit and Per-Module Estimation</li>
      <li>Feature Additions Per Priority</li>
      <li>Payment, Notification, or External Service Integration</li>
      <li>Access Control and Operational Flow Hardening</li>
      <li>Testing and Change Documentation</li>
      <li>Agreed Per Scope of Work</li>
    </ul>
    <a href="/en/contact/?subject=App%20Development%20Consultation" class="btn primary">Request Estimate</a>
  </div>
  </div>
  <p><em>Excludes server/cloud costs, domain, Google Play account, paid API services, licenses, and maintenance. Features outside scope will be estimated before work begins.</em></p>
  <p><a href="/en/services/custom-app-android/" class="btn primary">View Service Details</a></p>
</div>

<!-- Email Marketing -->
<div id="email" class="service-content">
  <h2>Professional Email Marketing Services</h2>
  <p>Turn contact lists into loyal customers with newsletters, special offers, and targeted automated email sequences.</p>

  <div class="price-table-row row-3">
  <div class="package-card">
    <h4>Setup &amp; Starter Package</h4>
    <div class="price">{{ site.service_prices_en.email_starter }}</div><ul>
      <li>Account Setup and SPF, DKIM, DMARC Configuration</li>
      <li>Initial Contact Cleanup and Import</li>
      <li>1 Responsive Email Template</li>
      <li>Setup 1 Automated Flow: Welcome Series (1 email)</li>
      <li>First Broadcast Email (copywriting &amp; design)</li>
      <li>Self-Sending Guide</li>
      <li>1x Minor Template Revision</li>
    </ul>
    <a href="/en/contact/?subject=Email%20Marketing%20Starter%20Package" class="btn primary">Select Package</a>
  </div>

  <div class="package-card">
    <h4>Monthly Growth Package</h4>
    <div class="price">{{ site.service_prices_en.email_growth }}</div>
    <ul>
      <li>4 Broadcast Emails per Month</li>
      <li>Copywriting and Layout Design per Edition</li>
      <li>Audience Segment and Tag Adjustments</li>
      <li>Link and Display Testing Before Sending</li>
      <li>1 New Automated Flow per Month</li>
      <li>Monthly Report (opens, clicks, unsubscribes)</li>
      <li>Periodic Optimization Recommendations</li>
    </ul>
    <a href="/en/contact/?subject=Email%20Marketing%20Growth%20Package" class="btn primary">Select Package</a>
  </div>

  <div class="package-card">
    <h4>Enterprise / Custom Package</h4>
    <div class="price">{{ site.service_prices_en.email_enterprise }}</div>
    <ul>
      <li>Email Channel and Deliverability Audit</li>
      <li>Multi-Segment Content Strategy</li>
      <li>Up to 8 Broadcast Emails per Month</li>
      <li>Custom Template Design and A/B Testing</li>
      <li>Advanced Automation (cart, re-engagement, onboarding)</li>
      <li>CRM or E-commerce Integration</li>
      <li>Monthly Strategy Evaluation Meeting</li>
    </ul>
    <a href="/en/contact/?subject=Email%20Marketing%20Enterprise%20Package" class="btn primary">Select Package</a>
  </div>
  </div>

  <div class="feature-grid">
    <div class="feature-item">
      <strong>🎯 Direct Access</strong>
      <p>Direct communication to customers without relying on algorithms</p>
    </div>
    <div class="feature-item">
      <strong>📈 Repeat Sales</strong>
      <p>Send special offers and promos regularly</p>
    </div>
    <div class="feature-item">
      <strong>⚙️ Automation</strong>
      <p>Welcome and follow-up emails run automatically</p>
    </div>
    <div class="feature-item">
      <strong>📊 Measurable</strong>
      <p>Monitor open rate, click rate, and audience growth</p>
    </div>
  </div>
  <p><em>Contact database provided by client and must be obtained with permission. Email platform (ESP) subscription and domain costs paid directly by client.</em></p>
  <p><a href="/en/services/email-marketing/" class="btn primary">View Service Details</a></p>
</div>

<!-- Google Ads -->
<div id="google-ads" class="service-content">
  <h2>Google Ads Services</h2>
  <p>Increase your business visibility in Google search results with optimized ad campaigns.</p>
  
  <div class="price-table-row row-3">
  <div class="package-card">
    <h4>Starter Package</h4>
    <div class="price">IDR 2,000,000 / month</div>
    <ul>
      <li>Setup 1 Search Ads Campaign</li>
      <li>Max 10 Keywords</li>
      <li>2 Ad Copies</li>
      <li>Target Location: 1 City</li>
      <li>Weekly Report</li>
      <li>Weekly Optimization</li>
      <li>*Ad budget not included</li>
    </ul>
    <a href="/en/contact/" class="btn primary">Select Package</a>
  </div>
  
  <div class="package-card">
    <h4>Business Package</h4>
    <div class="price">IDR 4,000,000 / month</div>
    <ul>
      <li>Setup 3 Campaigns (Search + Display)</li>
      <li>Max 50 Keywords</li>
      <li>5 Ad Copies per Campaign</li>
      <li>National Target Location</li>
      <li>Conversion Tracking Setup</li>
      <li>Bi-weekly Optimization</li><li>Detailed Performance Report</li>
      <li>A/B Testing</li>
      <li>*Ad budget not included</li>
    </ul>
    <a href="/en/contact/" class="btn primary">Select Package</a>
  </div>
  
  <div class="package-card">
    <h4>Enterprise Package</h4>
    <div class="price">IDR 8,000,000 / month</div>
    <ul>
      <li>Unlimited Campaigns (Search, Display, Shopping, Video)</li>
      <li>Unlimited Keywords</li>
      <li>Advanced Ad Extensions</li>
      <li>Global Targeting</li>
      <li>Google Analytics 4 Integration</li>
      <li>Daily Monitoring &amp; Optimization</li>
      <li>Custom Dashboard Reporting</li>
      <li>Remarketing Campaign</li>
      <li>Dedicated Account Manager</li>
      <li>*Ad budget not included</li>
    </ul>
    <a href="/en/contact/" class="btn primary">Select Package</a>
  </div>
  </div>
  
  <div class="feature-grid">
    <div class="feature-item">
      <strong>🎯 Precise Targeting</strong>
      <p>Ads appear when potential customers search for your products/services</p>
    </div>
    <div class="feature-item">
      <strong>💰 Flexible Budget</strong>
      <p>You control your own daily/monthly ad budget</p>
    </div>
    <div class="feature-item">
      <strong>📊 Measurable</strong>
      <p>Detailed reports on ROI, clicks, conversions, and performance</p>
    </div>
    <div class="feature-item">
      <strong>⚡ Fast Results</strong>
      <p>Ads go live within 24 hours after approval</p>
    </div>
  </div>
</div>

<!-- Social Media Ads -->
<div id="social-ads" class="service-content">
  <h2>Social Media Ads Services</h2>
  <p>Reach millions of active users on their favorite social media platforms with engaging ads.</p>
  
  <div class="price-table-row row-3">
  <div class="package-card">
    <h4>Facebook &amp; Instagram Package</h4>
    <div class="price">IDR 2,500,000 / month</div>
    <ul>
      <li>Facebook &amp; Instagram Ads Setup</li>
      <li>3 Creative Variations (Image/Video)</li>
      <li>Target Audience Research</li>
      <li>Ad Copywriting</li>
      <li>A/B Testing 2 Versions</li>
      <li>Weekly Performance Report</li>
      <li>Weekly Optimization</li>
      <li>*Ad budget not included</li>
    </ul>
    <a href="/en/contact/" class="btn primary">Select Package</a>
  </div>
  
  <div class="package-card">
    <h4>Multi-Platform Package</h4>
    <div class="price">IDR 5,000,000 / month</div>
    <ul>
      <li>Facebook, Instagram &amp; TikTok Ads</li>
      <li>5 Creative Variations per Platform</li>
      <li>Advanced Audience Targeting</li>
      <li>Professional Copywriting</li>
      <li>Simple Video Editing (for TikTok/Reels)</li>
      <li>Retargeting Campaign</li>
      <li>Bi-weekly Optimization</li>
      <li>Detailed Analytics Report</li>
      <li>*Ad budget not included</li>
    </ul>
    <a href="/en/contact/" class="btn primary">Select Package</a>
  </div>
  
  <div class="package-card">
    <h4>Premium Social Package</h4>
    <div class="price">IDR 10,000,000 / month</div>
    <ul>
      <li>All Platforms (FB, IG, TikTok, LinkedIn, Twitter)</li>
      <li>Unlimited Creative Variations</li>
      <li>Professional Content Production</li>
      <li>Influencer Collaboration Support</li>
      <li>Custom Audience Building</li>
      <li>Full Funnel Strategy</li>
      <li>Daily Monitoring</li>
      <li>Monthly Strategy Meeting</li>
      <li>Dedicated Social Media Specialist</li>
      <li>*Ad budget not included</li>
    </ul>
    <a href="/en/contact/" class="btn primary">Select Package</a>
  </div>
  </div>
  
  <div class="feature-grid">
    <div class="feature-item">
      <strong>📱 Multi-Platform</strong>
      <p>Facebook, Instagram, TikTok, LinkedIn, Twitter</p>
    </div>
    <div class="feature-item">
      <strong>🎨 Creative Content</strong>
      <p>Attractive visual design and persuasive copywriting</p></div>
    <div class="feature-item">
      <strong>👥 Precise Targeting</strong>
      <p>Target by demographics, interests, behavior</p>
    </div>
    <div class="feature-item">
      <strong>🔄 Retargeting</strong>
      <p>Retargeting ads for your website visitors</p>
    </div>
  </div>
</div>

<script>
function showService(serviceId) {
  // Hide all service content
  document.querySelectorAll('.service-content').forEach(function(content) {
    content.classList.remove('active');
  });
  
  // Remove active class from all tabs
  document.querySelectorAll('.service-tab').forEach(function(tab) {
    tab.classList.remove('active');
  });
  
  // Show selected service content
  document.getElementById(serviceId).classList.add('active');
  
  // Add active class to clicked tab
  event.target.classList.add('active');
}
</script>
