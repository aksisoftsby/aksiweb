# TODO(owner) — situs internasional /en/

Dokumen kerja. Tidak ikut build (`exclude:` di `_config.yml`) dan tidak pernah terbit.

Setiap baris berisi fakta yang **tidak ada di repo**, jadi tidak ditulis di halaman
EN. Halaman terkait tetap terbit tanpa klaim itu. Jangan mengisi dengan tebakan.

## 1. Jam kerja, respons, dan SLA

| Fakta yang dibutuhkan | Dipakai di | Catatan |
|---|---|---|
| Jam kerja resmi (09:00–17:00 WIB? Senin–Jumat? hari libur?) | `en/australia.md`, `en/singapore.md`, `en/services/website-static.md`, `en/services/custom-app-android.md`, `en/index.html`, `en/about.md` | Semua tabel overlap dihitung dari **standar 9–5 di kedua sisi** sesuai spesifikasi. Kalau jam kerja sebenarnya beda, angka "7 jam / 5 jam / 4 jam" harus dihitung ulang. |
| Target waktu balasan pertama | `en/contact.md` | Sekarang tidak ada klaim waktu balasan sama sekali. |
| Dukungan di luar jam kerja (ada/tidak) | `en/about.md` (sudah ditulis "tidak punya 24 jam support desk" — konfirmasi kebenarannya) | |

## 2. Uang

| Fakta | File |
|---|---|
| Mata uang invoice untuk klien luar negeri (IDR saja? USD/AUD/SGD?) | `en/pricing.md`, `en/services/website-static.md`, `en/services/custom-app-android.md`, `en/singapore.md` |
| Metode pembayaran internasional (transfer bank, Wise, kartu, termin %) | `en/pricing.md`, `en/contact.md` |
| Perlakuan PPN/pajak untuk klien non-Indonesia | `en/pricing.md` |
| Apakah harga paket website (2,5 / 4,5 / 7,5 juta) dan retainer masih berlaku 2026 | `en/pricing.md`, `en/services/*.md` |

## 3. Entitas dan kontrak

| Fakta | File |
|---|---|
| Nama legal entitas (PT/CV/UD) + nomor NIB/NPWP untuk kontrak | `en/about.md`, `en/contact.md` (sekarang hanya "Aksisoft Media") |
| Alamat kantor yang boleh dipublikasikan | `en/contact.md` (sekarang hanya "Surabaya, East Java") |
| Kesediaan menandatangani NDA / kontrak hukum AU–SG | `en/australia.md`, `en/singapore.md` |
| Apakah garansi bug 30 hari (dari halaman ID) berlaku untuk klien internasional | `en/services/website-static.md`, `en/singapore.md` |
| Isi perjanjian maintenance bulanan + harganya | `en/singapore.md` (sekarang "separate monthly agreement", tanpa angka) |

## 4. Klaim yang sengaja TIDAK dibuat

- **Belum ada klaim pernah mengerjakan klien Australia/Singapore.** Kalau sudah ada
  (minimal 1 proyek dengan izin sebut nama/negara), tambahkan di `en/index.html`,
  `en/australia.md`, `en/singapore.md`.
- Tidak ada jumlah tim, tahun pengalaman per orang, sertifikasi, atau rating.
  Kalau ingin ditampilkan, tambahkan di `en/about.md`.
- Tidak ada angka unduhan aplikasi Play. Semua entri portofolio menyatakan angka
  tidak dipublikasikan. Kalau listing sudah cukup umur, angka boleh diambil dari
  Play Console dan ditulis di `_portfolio_en/*.md`.

## 5. Aset yang belum ada

- Feed RSS bahasa Inggris: `en/blog/` belum punya feed sendiri. Sekarang tautan
  `feed.xml` disembunyikan di halaman EN (`_layouts/default.html`).
- Dua artikel blog EN masih `published: false` (`_posts_en/`). Setelah diedit,
  ubah jadi `published: true`; index `/en/blog/` otomatis menampilkannya.

## 6. Pindah ke domain .com (saat membeli)

1. Beli domain, arahkan A/CNAME ke GitHub Pages.
2. `_config.yml`: ganti `url:`. Tidak ada URL absolut yang di-hardcode; canonical,
   hreflang, og:url, sitemap, robots, JSON-LD semuanya membaca `site.url`.
3. Ganti isi `CNAME` dengan domain baru.
4. Pasang 301 dari `aksisoft.web.id` ke domain baru (Cloudflare Rules / registrar).
5. Search Console: tambah properti baru → **Change of Address**. Ulangi di Bing
   Webmaster Tools. Perbarui situs di Google Business Profile.
6. Daftarkan domain baru di Clutch, GoodFirms, LinkedIn company page.

## 7. Profil pihak ketiga (belum ada, tetapi dibutuhkan untuk sitasi B2B)

- Clutch.co — butuh 2–3 klien yang bersedia dihubungi.
- GoodFirms — sama.
- LinkedIn company page — pakai deskripsi yang sama dengan `en/about.md`.
