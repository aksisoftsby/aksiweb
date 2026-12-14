---
layout: portfolio-en
title: "Bimbel Offline — Offline Tutoring Management"
description: "A tutoring management application that works fully offline: student and teacher data, schedules, attendance, tuition and arrears, teacher honoraria, and reports."
category: "Android App"
image: /assets/img/portfolio/bimbelhub.webp
site_url: https://play.google.com/store/apps/details?id=id.aksisoft.bimbelhub
site_label: "Google Play"
gallery:
  - /assets/img/portfolio/bimbelhub-siswa.webp
  - /assets/img/portfolio/bimbelhub-jadwal.webp
order: 12
og_image: '/assets/img/og/portfolio-bimbelhub.jpg'
lang: en
alt_url: "/portfolio/bimbelhub/"
translation_key: case-bimbelhub
---

## The problem
Bimbel Offline is a management app for tutoring center operators. Admin work that used to be scattered across notebooks, spreadsheets, and WhatsApp groups is unified in one app: student registration, in-person schedules, attendance, tuition billing, arrears, teacher honoraria, up to monthly reports.

What sets it apart: this app **requests zero INTERNET permission**. All data is stored locally on the device in a SQLite database and accessed with a 4-digit PIN. Ideal for tutoring centers that prioritize student data privacy or operate in areas with unstable connectivity.

## The solution
- **Complete student data** — name, guardian, WhatsApp, address, school, grade, notes, status, and registration date, with search and program enrollment
- **Teacher & program data** — subjects, per-session rates, monthly or per-meeting rates, and meeting count per package
- **Recurring in-person schedules** — Scheduled, OTW, Arrived, then Completed or Canceled, complete with student address, open-route button, and notify-parent-via-WhatsApp button
- **Student and teacher attendance** — Present, Excused, Sick, Absent, with lesson notes, progress notes, and transport costs
- **Finance** — automatic monthly tuition billing, additional charges, cash, transfer and QR payments, installments, arrears with WhatsApp reminders, and PDF receipts
- **Automatic teacher honoraria** — calculated from completed sessions, no manual tallying
- **Reports** — revenue, expenses, profit, and arrears with charts plus PDF/CSV export
- **Concise dashboard** — this-month summary, today's schedule, and list of students with arrears
- **Settings** — center profile, WhatsApp message templates, PIN, JSON backup/restore, and delete sample data

## Result
<div class="metrics-grid">
  <div class="metric-item">
    <strong>0 internet permissions</strong>
    <p>App runs fully offline; no data is sent to any server</p>
  </div>
  <div class="metric-item">
    <strong>SQLite + PIN</strong>
    <p>Student data stored locally on device and accessed with 4-digit PIN</p>
  </div>
  <div class="metric-item">
    <strong>4 attendance statuses</strong>
    <p>Present, Excused, Sick, Absent — for both students and teachers</p>
  </div>
  <div class="metric-item">
    <strong>3 payment methods</strong>
    <p>Cash, transfer and QR payments, including instalments</p>
  </div>
  <div class="metric-item">
    <strong>Automatic</strong>
    <p>Monthly tuition billing and teacher honoraria from completed sessions</p>
  </div>
  <div class="metric-item">
    <strong>JSON backup</strong>
    <p>Save and restore all data without an online account</p>
  </div>
</div>

## How it is built
Built for Android with local SQLite storage (`bimbel_offline.sqlite`) and no server dependencies. WhatsApp buttons only open the WhatsApp app when tapped — no automatic background sending. No ads, analytics, or personal data collection. Full privacy policy available at [aksisoft.web.id/privacy-policy-bimbel-offline/](https://aksisoft.web.id/privacy-policy-bimbel-offline/).

Recently published on Google Play; download numbers not yet claimed on this page.
