---
layout: portfolio
title: Bimbel Offline — Manajemen Bimbel Tanpa Internet
description: "Aplikasi manajemen bimbel yang bekerja penuh offline: data siswa dan guru, jadwal, absensi, SPP dan tunggakan, honor guru, sampai laporan."
category: Aplikasi Android
image: /assets/img/portfolio/bimbelhub.webp
site_url: https://play.google.com/store/apps/details?id=id.aksisoft.bimbelhub
site_label: Google Play
gallery:
  - /assets/img/portfolio/bimbelhub-siswa.webp
  - /assets/img/portfolio/bimbelhub-jadwal.webp
order: 12
og_image: '/assets/img/og/portfolio-bimbelhub.jpg'
alt_url: "/en/portfolio/bimbelhub/"
translation_key: case-bimbelhub

---

## Tentang Proyek

Bimbel Offline adalah aplikasi manajemen untuk pengelola lembaga les dan bimbel. Pekerjaan admin yang biasanya tersebar di buku tulis, spreadsheet, dan grup WhatsApp disatukan dalam satu aplikasi: pendaftaran siswa, jadwal tatap muka, absensi, tagihan SPP, tunggakan, honor guru, sampai laporan bulanan.

Yang membedakannya: aplikasi ini **tidak meminta izin INTERNET sama sekali**. Seluruh data tersimpan lokal di perangkat dalam database SQLite dan dibuka dengan PIN 4 digit. Cocok untuk bimbel yang mengutamakan privasi data siswa atau beroperasi di lokasi dengan koneksi tidak stabil.

## Fitur yang Jalan

- **Data siswa lengkap** — nama, wali, WhatsApp, alamat, sekolah, kelas, catatan, status, dan tanggal daftar, dengan pencarian dan pendaftaran ke program
- **Data guru & program** — mapel, tarif per sesi, tarif bulanan atau per pertemuan, serta jumlah pertemuan per paket
- **Jadwal tatap muka berulang** — status Terjadwal, OTW, Tiba, lalu Selesai atau Batal, lengkap dengan alamat siswa, tombol buka rute, dan tombol kabari orang tua lewat WhatsApp
- **Absensi siswa dan guru** — Hadir, Izin, Sakit, Alpa, beserta catatan materi, perkembangan, dan biaya transport
- **Keuangan** — tagihan SPP otomatis tiap bulan, tagihan tambahan, pembayaran tunai, transfer, atau QRIS, cicilan, tunggakan dengan pengingat WhatsApp, dan kwitansi PDF
- **Honor guru otomatis** — dihitung dari sesi yang sudah selesai, tanpa rekap manual
- **Laporan** — pemasukan, pengeluaran, laba, dan tunggakan dengan grafik serta ekspor PDF/CSV
- **Dashboard ringkas** — ringkasan bulan ini, jadwal hari ini, dan daftar siswa menunggak
- **Pengaturan** — profil bimbel, template pesan WhatsApp, PIN, backup/restore JSON, dan hapus data contoh

## Hasil & Angka

<div class="metrics-grid">
  <div class="metric-item">
    <strong>0 izin internet</strong>
    <p>Aplikasi berjalan penuh offline; data tidak dikirim ke server mana pun</p>
  </div>
  <div class="metric-item">
    <strong>SQLite + PIN</strong>
    <p>Data siswa tersimpan lokal di perangkat dan dibuka dengan PIN 4 digit</p>
  </div>
  <div class="metric-item">
    <strong>4 status absensi</strong>
    <p>Hadir, Izin, Sakit, Alpa — untuk siswa maupun guru</p>
  </div>
  <div class="metric-item">
    <strong>3 metode bayar</strong>
    <p>Tunai, transfer, dan QRIS, termasuk pembayaran cicilan</p>
  </div>
  <div class="metric-item">
    <strong>Otomatis</strong>
    <p>Tagihan SPP bulanan dan honor guru dari sesi selesai</p>
  </div>
  <div class="metric-item">
    <strong>Backup JSON</strong>
    <p>Simpan dan pulihkan seluruh data tanpa akun daring</p>
  </div>
</div>

## Catatan Teknis

Aplikasi dibangun untuk Android dengan penyimpanan lokal SQLite (\`bimbel_offline.sqlite\`) dan tanpa dependensi server. Tombol WhatsApp hanya membuka aplikasi WhatsApp saat ditekan — tidak ada pengiriman otomatis di latar belakang. Tidak ada iklan, analitik, atau pengumpulan data pribadi. Kebijakan privasi lengkap tersedia di [aksisoft.web.id/privacy-policy-bimbel-offline/](https://aksisoft.web.id/privacy-policy-bimbel-offline/).

Aplikasi baru terbit di Google Play; angka unduhan belum kami klaim di halaman ini.
