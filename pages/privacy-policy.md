---
layout: page
title: Kebijakan Privasi
description: Kebijakan privasi aplikasi dan game Aksisoft Media, termasuk Crumb Trail, Kasir Stok, Kokoh App Bangunan, dan Verdant Wing.
eyebrow: Privasi
permalink: /privacy-policy/
og_image: '/assets/img/og/tentang-og.jpg'
---

Berlaku sejak: 13 Oktober 2026 — diperbarui 4 Desember 2026

Aksisoft Media menghormati privasi pengguna. Halaman ini menjelaskan bagaimana aplikasi dan layanan kami menangani data. Secara umum, aplikasi kami **tidak mengumpulkan data pribadi** dan menyimpan data **hanya di perangkat Anda**. Sebagian aplikasi kami sepenuhnya offline tanpa iklan; aplikasi yang menampilkan iklan dijelaskan pada bagian masing-masing di bawah ini.

Kasir Stok dapat bekerja sepenuhnya **offline** — data usaha Anda (produk, transaksi, laporan) tersimpan lokal di perangkat dan tidak dikirim ke server kami; kami tidak memiliki server penyimpanan data pengguna.

## Ringkasan

- Kami **tidak memiliki akun pengguna** pada aplikasi kami.
- Kami **tidak mengumpulkan, mengirim, atau menjual** data pribadi Anda.
- Sebagian besar aplikasi bekerja **sepenuhnya offline**.
- Data yang Anda masukkan tersimpan **lokal di perangkat** Anda.

---

## Crumb Trail (id.aksisoft.crumbtrail)

**Ringkasan.** Crumb Trail menyimpan **seluruh data hanya di perangkat Anda**. Aplikasi tidak memiliki akun, tidak terhubung ke server, tidak mengumpulkan analitik, tidak menampilkan iklan, dan tidak mengirim data apa pun ke pihak ketiga.

**Data yang disimpan.** Data yang Anda masukkan (starter, log feeding, timer, jurnal loaf, foto, dan pengaturan) disimpan secara lokal di perangkat menggunakan database di dalam aplikasi (IndexedDB/WebView). Data ini tidak pernah meninggalkan perangkat Anda kecuali Anda sendiri mengekspornya.

**Ekspor & impor.** Fitur cadangan membuat berkas JSON di perangkat Anda hanya ketika Anda menekan tombol ekspor. Berkas tersebut sepenuhnya berada dalam kendali Anda.

**Izin.** Aplikasi meminta akses kamera/berkas hanya saat Anda memilih untuk menambahkan foto ke jurnal loaf. Foto disimpan secara lokal. Tidak ada izin lokasi, kontak, atau internet yang digunakan untuk mengumpulkan data.

**Anak-anak.** Aplikasi ini ditujukan untuk pengguna umum dan tidak mengumpulkan data pribadi dari siapa pun, termasuk anak-anak.

---

## Kasir Stok (id.aksisoft.kasirstok)

**Ringkasan.** Kasir Stok menyimpan **seluruh data usaha hanya di perangkat Anda** — produk, transaksi, dan laporan tersimpan dalam database lokal aplikasi (SQLite/Room). Aplikasi tidak memiliki akun pengguna, tidak mengirim data usaha ke server kami, dan tidak melakukan analitik.

**Iklan AdMob.** Aplikasi menampilkan iklan dari **Google AdMob** (banner dan interstisial). Google sebagai penyedia iklan dapat menggunakan data tertentu (misalnya pengenal perangkat/anonim) untuk menayangkan iklan, sesuai [Kebijakan Privasi Google](https://policies.google.com/technologies/ads) dan [kebijakan iklan AdMob](https://support.google.com/admob/answer/6128543). Data transaksi dan inventori Anda tidak digunakan untuk targeting iklan.

**Izin.** Aplikasi meminta izin **kamera** hanya untuk fitur pemindai barcode; hasil pemindaian hanya dipakai untuk mengisi keranjang penjualan dan tidak disimpan sebagai data lain. Izin member status/SDK Google hanya untuk penayangan iklan.

**Ekspor & cadangan.** Fitur ekspor membuat berkas (CSV/cadangan) di perangkat Anda atau berbagi melalui aplikasi lain yang Anda pilih; berkas tersebut dalam kendali Anda sepenuhnya.

**Anak-anak.** Aplikasi tidak dirancang khusus untuk anak-anak dan tidak menampilkan iklan format konten anak.

---

## Bimbel Offline (id.aksisoft.bimbelhub)

**Ringkasan.** Bimbel Offline adalah aplikasi bimbingan belajar yang bekerja **sepenuhnya offline** dan **tidak meminta izin INTERNET**. Tidak ada server, akun pengguna, atau login daring. Seluruh data — siswa, guru, program, jadwal, absensi, tagihan, pembayaran, pengeluaran, dan honor guru — tersimpan **hanya di perangkat Anda** dalam database SQLite (`bimbel_offline.sqlite`).

**Keamanan.** Aplikasi dibuka dengan **PIN 4 digit** yang Anda atur sendiri di perangkat. Kami tidak mengetahui PIN Anda dan tidak mengirimkannya ke mana pun.

**Tanpa iklan dan analitik.** Aplikasi tidak menampilkan iklan pihak ketiga, tidak memakai ID iklan, tidak memiliki analytics, dan tidak mengumpulkan atau mengirim data pribadi ke pihak ketiga.

**Cadangan & WhatsApp.** Backup dan restore JSON dilakukan sendiri oleh Anda secara lokal lewat menu Pengaturan. Tombol WhatsApp hanya membuka aplikasi WhatsApp ketika Anda sengaja menekannya. Detail lengkap: [Kebijakan privasi Bimbel Offline](/privacy-policy-bimbel-offline/).

---

## DeviceScope (id.aksisoft.devicescope)

**Ringkasan.** DeviceScope bekerja sepenuhnya di perangkat — spesifikasi perangkat (model, chipset, RAM, baterai, sensor, jaringan) dibaca langsung dari sistem Android dan ditampilkan untuk Anda; tidak ada yang dikirim ke server kami. Kami tidak memiliki akun pengguna dan tidak mengumpulkan data pribadi.

**Iklan AdMob.** Aplikasi menampilkan iklan dari **Google AdMob** (format native advanced) — meminta izin INTERNET / ACCESS_NETWORK_STATE / AD_ID (Advertising ID) untuk penayangan. Detail lengkap: [Kebijakan privasi DeviceScope](/privacy-policy-devicescope/).

---

## Aksi Office (id.aksisoft.office)

**Ringkasan.** Aksi Office adalah aplikasi dokumen kantor lokal (pembaca/editor/pembuat Word, Excel, PowerPoint, dan PDF). Seluruh pemrosesan dokumen — tampil, edit, buat, konversi, merge, split, kompres, e-sign, OCR — berjalan **sepenuhnya di perangkat Anda**; dokumen tidak pernah diunggah ke server kami. Kami tidak memiliki akun pengguna dan tidak mengumpulkan data pribadi.

**Iklan AdMob.** Aplikasi menampilkan iklan dari **Google AdMob** (format banner dan native advanced) — meminta izin INTERNET untuk penayangan. Isi dokumen Anda tidak digunakan untuk iklan. Detail lengkap: [Kebijakan privasi Aksi Office](/privacy-policy-aksioffice/).

---

## Kokoh App Bangunan (id.aksisoft.kokoh)

**Ringkasan.** Kokoh App Bangunan adalah aplikasi kasir (POS) untuk toko bangunan dan material yang bekerja **sepenuhnya offline**. Seluruh data usaha — profil toko, produk, satuan dan harga bertingkat, transaksi penjualan, pembelian, piutang, stok, kas, dan laporan — disimpan **lokal di perangkat Anda** di dalam database aplikasi. Kami tidak memiliki server penyimpanan data, tidak membuat akun pengguna, dan tidak mengumpulkan analitik. Aplikasi **menampilkan iklan** dari Google AdMob (lihat bagian *Iklan* di bawah).

**Data yang disimpan.** Semua data yang Anda masukkan tersimpan di perangkat Anda sendiri. Data tidak pernah dikirim ke server kami, dan tidak ada salinan yang kami simpan.

**Akun & PIN.** Aplikasi memakai PIN yang Anda buat sendiri di perangkat untuk masuk; PIN disimpan sebagai *hash* lokal. Tidak ada pendaftaran, email, nomor telepon, atau login daring.

**Ekspor, cadangan & berbagi.** Fitur **Back Up**, nota PDF, dan surat jalan membuat berkas di perangkat Anda atau membagikannya lewat aplikasi lain yang Anda pilih (misalnya WhatsApp atau email). Berkas tersebut sepenuhnya dalam kendali Anda; kami tidak menerima salinannya.

**Izin.** Aplikasi hanya memakai izin INTERNET (untuk memuat iklan) serta akses penyimpanan/berbagi berkas ketika Anda sendiri menekan tombol ekspor atau bagikan. Data usaha Anda tidak pernah dikirim melalui internet.

**Iklan (Google AdMob).** Aplikasi menampilkan iklan **banner** dan **native advanced** dari **Google AdMob** pada halaman daftar (misalnya Produk, Pelanggan, Riwayat, Laporan, dan Pengaturan). Layar kasir, pembayaran, dan struk sengaja bebas iklan.

- Untuk menayangkan iklan, Google Mobile Ads SDK dapat mengakses **ID Iklan (Advertising ID)** perangkat, informasi perangkat/aplikasi, alamat IP, serta data interaksi iklan. Data ini diproses Google sebagai penyedia layanan iklan pihak ketiga.
- Kami **tidak** mengirim data usaha Anda (produk, transaksi, pelanggan, laporan) ke AdMob atau pihak lain.
- Anda dapat menyetel ulang atau menghapus ID Iklan di **Setelan Android → Google → Iklan**.
- Ketentuan Google: [Kebijakan Privasi & Persyaratan](https://policies.google.com/technologies/ads) dan [Cara Google menggunakan data](https://policies.google.com/technologies/partner-sites).
- Di wilayah EEA/UK, persetujuan iklan ditanyakan melalui formulir persetujuan Google (UMP) saat aplikasi pertama kali dibuka.

**Anak-anak.** Aplikasi ditujukan untuk pelaku usaha (pengguna dewasa) dan tidak mengumpulkan data pribadi siapa pun, termasuk anak-anak.

---

## Verdant Wing (id.aksisoft.verdantwing)

**Ringkasan.** Verdant Wing adalah game shoot 'em up vertikal 20 stage yang dapat dimainkan **sepenuhnya offline**. Progres permainan — stage terbuka, bintang, Bio-Cells, level upgrade Bio-Forge, pilot aktif, dan tier pengulangan stage — disimpan **lokal di perangkat Anda**. Tidak ada akun, server, analitik, atau pembelian dalam aplikasi.

**Data yang disimpan.** Hanya data progres game di atas yang tersimpan di perangkat. Tidak ada nama, email, nomor telepon, kontak, foto, atau lokasi yang diminta maupun disimpan.

**Izin.** Aplikasi hanya memakai izin INTERNET dan ACCESS_NETWORK_STATE, semata-mata agar Google Mobile Ads SDK dapat memuat iklan. Game tetap bisa dimainkan tanpa koneksi internet.

**Iklan (Google AdMob).** Aplikasi menampilkan iklan **banner adaptif** dari **Google AdMob** di layar menu (menu utama, pilih stage, Bio-Forge, pilih pilot, profil pilot, dan layar akhir). Banner berada di bagian bawah layar dan **tidak muncul saat bermain**, termasuk pada layar jeda dan hasil stage.

- Untuk menayangkan iklan, Google Mobile Ads SDK dapat mengakses **ID Iklan (Advertising ID)** perangkat, informasi perangkat/aplikasi, alamat IP, serta data interaksi iklan. Data ini diproses Google sebagai penyedia layanan iklan pihak ketiga.
- Kami **tidak** mengirim data progres atau data pribadi Anda ke AdMob atau pihak lain.
- Anda dapat menyetel ulang atau menghapus ID Iklan di **Setelan Android → Google → Iklan**.
- Ketentuan Google: [Kebijakan Privasi & Persyaratan](https://policies.google.com/technologies/ads) dan [Cara Google menggunakan data](https://policies.google.com/technologies/partner-sites).
- Di wilayah EEA, Inggris, dan Swiss, persetujuan iklan ditanyakan melalui formulir persetujuan Google (UMP) saat aplikasi pertama kali dibuka. Anda dapat menolak iklan yang dipersonalisasi dan tetap memainkan seluruh isi game.
- Kebijakan lengkap: [Kebijakan Privasi Verdant Wing](/privacy-policy-verdant-wing/).

**Anak-anak.** Game ini ditujukan untuk pemain berusia 13 tahun ke atas dan tidak mengumpulkan data pribadi siapa pun, termasuk anak-anak.

---

## Casto Calypso (id.aksisoft.game.castocalypso)

**Ringkasan.** Casto Calypso adalah game fighting 2D satu lawan satu yang dapat dimainkan **tanpa akun dan tanpa koneksi internet**. Pengaturan dan statistik permainan disimpan **lokal di perangkat Anda**; tidak ada server penyimpanan data pemain.

**Data yang disimpan.** Berkas simpanan lokal berisi pengaturan suara, musik, getar, mode kontrol, tingkat kesulitan CPU, jumlah pertandingan dan kemenangan, combo terbaik, serta karakter dan stage terakhir. Tidak ada nama, email, nomor telepon, kontak, foto, atau lokasi yang diminta maupun disimpan.

**Izin.** Aplikasi meminta izin INTERNET (agar Google Mobile Ads SDK dapat memuat iklan) dan VIBRATE (getar saat terkena serangan atau K.O.). Lokasi, kontak, kamera, mikrofon, dan SMS tidak diminta.

**Iklan (Google AdMob).** Aplikasi menampilkan iklan **banner saat pertandingan** dan **native di layar menu**, keduanya dari **Google AdMob**. Google dapat mengakses **ID Iklan (Advertising ID)** perangkat, informasi perangkat/aplikasi, alamat IP, serta data interaksi iklan. Kami tidak mengirim data progres permainan ke AdMob atau pihak lain.

- Ketentuan Google: [Kebijakan Privasi & Persyaratan](https://policies.google.com/technologies/ads).
- Tidak ada pembelian dalam aplikasi, langganan, atau iklan berhadiah.
- Kebijakan lengkap: [Kebijakan Privasi Casto Calypso](/privacy-policy-casto-calypso/).

**Anak-anak.** Game ini ditujukan untuk pemain berusia 13 tahun ke atas (klasifikasi Play Store 13+ karena tema kekerasan) dan tidak mengumpulkan data pribadi siapa pun, termasuk anak-anak.

---

## Kebijakan Umum

**Data yang kami kumpulkan.** Aplikasi Aksisoft Media pada umumnya tidak mengumpulkan data pribadi. Jika suatu aplikasi memerlukan data tertentu, hal itu akan dijelaskan pada halaman aplikasi di Google Play dan/atau di dalam aplikasi itu sendiri.

**Penyimpanan data.** Data aplikasi disimpan secara lokal di perangkat Anda. Anda dapat menghapusnya kapan saja dengan menghapus data aplikasi atau menghapus instalasi.

**Pihak ketiga.** Kami tidak menjual atau membagikan data pribadi kepada pihak ketiga. Apabila suatu aplikasi menggunakan layanan pihak ketiga (misalnya Play Billing untuk pembelian), layanan tersebut tunduk pada kebijakan privasi penyedianya.

**Keamanan.** Kami berupaya menjaga data tetap aman dengan menyimpannya sesedikit mungkin dan di perangkat Anda sendiri.

**Perubahan.** Jika kebijakan ini berubah, versi terbaru akan dipublikasikan di halaman ini.

---

## English Summary

Aksisoft Media respects your privacy. Our apps generally **do not collect personal data** and store data **only on your device**; some apps are fully offline with no ads, while apps that show ads are explained in their own sections below.

**Crumb Trail** stores all data (starters, feeding logs, timers, loaf journal, photos, and settings) **locally on your device**. There is no account, no server, no analytics, and no ads. Data never leaves your device unless you export it yourself. The app requests camera/file access only when you add a photo to a loaf entry. No location, contacts, or internet permissions are used to collect data. The app is suitable for general audiences and collects no personal data, including from children.

**Kasir Stok** stores all business data (products, transactions, reports) **locally on your device**. There is no user account, no server, and no analytics. The app shows ads served by **Google AdMob** (banner and interstitial); Google acts as a third-party ad service — see [Google's privacy & terms](https://policies.google.com/technologies/ads). Camera permission is used only for barcode scanning (scan results are used for the sale only). You can export your data as CSV/backup files that stay under your control.

**Bimbel Offline** is a fully **offline** tutoring-management app with **no INTERNET permission**, no server, no account, and no online login. All student, teacher, schedule, attendance, and finance data is stored locally in SQLite (`bimbel_offline.sqlite`) and the app is unlocked with a 4-digit PIN you set yourself. There are no third-party ads and no analytics. JSON backup and restore are performed locally by you, and WhatsApp buttons open WhatsApp only when you deliberately tap them. Details: [Bimbel Offline privacy policy](/privacy-policy-bimbel-offline/).

**Kokoh App Bangunan** is a fully **offline** point-of-sale app for building-material stores. All business data (store profile, products, multi-unit prices, sales, purchases, receivables, stock, cash, reports) is stored **locally on your device**; there is no account, no server, and no analytics. The app is unlocked with a locally hashed PIN. Backup, PDF receipts, and delivery notes are created only when you press the export/share button, and those files stay under your control. The app shows ads served by **Google AdMob** (banner and native advanced) on browsing screens; Google acts as a third-party ad service and may use the device **Advertising ID**, device/app information, IP address, and ad-interaction data — see [Google's privacy & terms](https://policies.google.com/technologies/ads). Your business data is never sent to AdMob. Checkout, payment and receipt screens are ad-free.

**Verdant Wing** is a fully **offline** 20-stage vertical shoot 'em up game. Progress (unlocked stages, stars, Bio-Cells, Bio-Forge upgrade levels, active pilot, and repeat tiers) is stored **locally on your device**; there is no account, no server, no analytics, and no in-app purchase. The game shows a **Google AdMob adaptive banner** on the menu screens (main menu, stage select, Bio-Forge shop, pilot select, pilot profile, and ending) — Google acts as a third-party ad service and may use the device **Advertising ID**, device/app information, IP address, and ad-interaction data; see [Google's privacy & terms](https://policies.google.com/technologies/ads). The banner is hidden during gameplay, pause and stage-result screens. In the EEA, UK and Switzerland a Google UMP consent form is shown on first launch. Details: [Verdant Wing privacy policy](/privacy-policy-verdant-wing/).

**Casto Calypso** is a 2D one-on-one fighting game that works **without an account and without an internet connection**. Settings and match stats are stored **locally on your device**; there is no player-data server. The game shows **Google AdMob banner ads during matches and native ads on the menu screen**, and Google may use the device **Advertising ID**, device/app information, IP address, and ad-interaction data — see [Google's privacy & terms](https://policies.google.com/technologies/ads). There are no in-app purchases, subscriptions or rewarded ads. Details: [Casto Calypso privacy policy](/privacy-policy-casto-calypso/).
---

## Kontak

Pertanyaan tentang kebijakan ini dapat dikirim ke:

- Situs: [aksisoft.web.id](https://aksisoft.web.id)
- Kontak: [halaman kontak](/kontak/)
- Kebijakan khusus aplikasi: [PDF Manager Tools](/privacy-policy/pdf-manager-tools/) · [Aksi File Manager](/privacy-policy-aksifile/) · [Bimbel Offline](/privacy-policy-bimbel-offline/) · [Verdant Wing](/privacy-policy-verdant-wing/) · [Casto Calypso](/privacy-policy-casto-calypso/)
