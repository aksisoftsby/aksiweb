---
layout: portfolio-en
title: "Aksi File Manager — Android File Manager"
description: "Android file manager: browse folders, ZIP/7Z/RAR archives, image editor, PDF, FTP/SFTP, QR scanner. All processed locally on device."
category: "Android App"
image: /assets/img/portfolio/aksi-file-manager.webp
site_url: https://play.google.com/store/apps/details?id=id.aksisoft.aksifile
site_label: "Google Play"
gallery:
  - /assets/img/portfolio/aksi-file-manager-berkas.webp
  - /assets/img/portfolio/aksi-file-manager-arsip.webp
order: 10
og_image: '/assets/img/og/portfolio-aksi-file-manager.jpg'
lang: en
alt_url: "/portfolio/aksi-file-manager/"
translation_key: case-aksi-file-manager
---

## The problem
Aksi File Manager is an Android file manager that combines tasks usually spread across multiple apps: browsing folders, opening archives, editing images, reading PDFs, editing documents, and uploading files to FTP/SFTP servers. All processing runs **locally on the device** — user files are never uploaded to our servers.

The app is built for fast daily use: open a folder, find a file, copy or move it, then handle its contents right there without switching apps.

## The solution
- **File browser** with Grid, List, and System file views for both internal storage and SD cards
- **Complete file operations**: copy, move, rename, delete, create new folders, and create text, Markdown, or HTML files
- **Fast search** across all accessible directories, including hidden files
- **Multi-select** via long-press to copy, move, share, or bulk delete
- **Image editor**: crop, fixed aspect ratio, rotate/flip, filters, brightness, contrast, and saturation
- **PDF**: pinch-zoom viewer, text extraction and merging, page splitting, and text stamping
- **Archives**: open and extract ZIP, 7Z, RAR, TAR, TAR.GZ, GZ; create ZIP, 7Z, and TAR.GZ archives
- **Documents**: view and edit DOCX, XLSX, PPTX, and CSV
- **Text/code editor** with line numbers, syntax highlighting, and find & replace
- **Storage tools**: largest-folder analyzer, cleaner for temp/log/empty folders, and duplicate file detector
- **Installed app info** with APK export/share
- **FTP, explicit FTPS, and SFTP client**; server profiles stored encrypted (AES/GCM) in Android Keystore, supporting multi-file upload/download and recursive folder download
- **QR/barcode scanner** via camera or from existing images
- **App lock with PIN** (locally encrypted hash), Indonesian & English languages, dark/light/system themes

## Result
<div class="metrics-grid">
  <div class="metric-item">
    <strong>6 archive formats</strong>
    <p>ZIP, 7Z, RAR, TAR, TAR.GZ, GZ — plus create ZIP, 7Z, TAR.GZ</p>
  </div>
  <div class="metric-item">
    <strong>3 network protocols</strong>
    <p>FTP, explicit FTPS, and SFTP with encrypted profiles</p>
  </div>
  <div class="metric-item">
    <strong>4 document formats</strong>
    <p>DOCX, XLSX, PPTX, and CSV can be opened and edited</p>
  </div>
  <div class="metric-item">
    <strong>0 server uploads</strong>
    <p>All file processing runs on the device</p>
  </div>
  <div class="metric-item">
    <strong>v1.2.3</strong>
    <p>First public release, October 30, 2026</p>
  </div>
  <div class="metric-item">
    <strong>16 KB page size</strong>
    <p>Ready for Android 15+ devices</p>
  </div>
</div>

The app just launched, so Play Store download numbers are still small and we don't cite them. What you can verify is the substance: the number of supported formats, network protocols, and the Data Safety statement that file processing does not involve our servers.

## How it is built
- Public release via Google Play with package `id.aksisoft.aksifile`, Tools category, age rating 3+
- Storage permission is used to read and write user-selected files; no uploads to our own servers
- FTP/SFTP credentials stored encrypted in Android Keystore, not in plain text
- AdMob ads can be disabled from **Settings › Ads**
- Per Play's Data Safety, the app shares app activity, performance info, and device IDs with third parties (ads/analytics), with data encrypted in transit
- Privacy policy: `https://aksisoft.web.id/privacy-policy-aksifile/`
- The October 30, 2026 update adds support for 16 KB memory page size for Android 15+
