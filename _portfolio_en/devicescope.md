---
layout: portfolio-en
title: "DeviceScope — Android Device Info App"
description: "Android app to view device details in a single clean view — CPU/SoC, RAM & storage, battery, display, sensors, and settings, with a dark terminal-style dev-tool UI."
category: "Android App"
image: /assets/img/portfolio/devicescope.webp
site_url: https://play.google.com/store/apps/details?id=id.aksisoft.devicescope
site_label: "Google Play"
gallery:
  - /assets/img/portfolio/devicescope-perangkat.webp
  - /assets/img/portfolio/devicescope-sensor.webp
order: 6
og_image: '/assets/img/og/portfolio-devicescope.jpg'
lang: en
alt_url: "/portfolio/devicescope/"
translation_key: case-devicescope
---

## The problem
DeviceScope is an Android utility app for quickly and accurately reading Android device details — device info, RAM and storage capacity, battery level, display resolution and density, down to a list of sensors and system features. All presented in a lightweight dark terminal UI that's easy to read.

## The solution
- Device overview page: identity (manufacturer, model, chipset/CPU, Android version)
- CPU & SoC panel: CPU core distribution, ABI architecture, and SoC manufacturer info
- Battery monitoring: battery level, charging status, voltage, battery technology, and temperature
- Display details: resolution, screen size, pixel density, refresh rate, and display mode
- RAM & storage panel with memory and storage usage proportions
- Device sensor reading (accelerometer, gyroscope, magnetometer, ambient light, and others) complete with each sensor's vendor and resolution
- App settings page: language selection, system/light/dark theme, and app info summary

## Result
DeviceScope is live on Google Play as id.aksisoft.devicescope, covering device identity, CPU/SoC, battery, display, RAM, storage and sensor data in one screen. Install figures are not published here because the listing is recent.

## How it is built
- Public release via Google Play with package id.aksisoft.devicescope
- No sensitive permissions — the app only reads available system information, making it safe for user privacy
- Dark terminal-style UI with neon green accents for consistency with the dev-tool theme
