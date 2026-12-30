# Gunting Batu Kertas: Turn-Based RPG

> [!NOTE]
> ### 🇮🇩 ID
> **Keterbukaan Penggunaan AI:** Kami menggunakan model AI **Claude Sonnet 5.5**, **Gemini Hydrogen**, dan **Gemini Helium** sebagai alat bantu koding. <br>
> **Catatan Aset Visual:** Game ini menggunakan aset grafis hasil generate AI, parodi lukisan klasik *The Creation of Adam* (Public Domain), serta font freeware *SF Pixelate*. Detail lengkap dapat dibaca pada bagian [Catatan Aset & Hak Cipta](#️-catatan-aset--hak-cipta-assets--copyright-disclaimer) di bagian bawah.
>
> ---
>
> ### 🇬🇧 EN
> **AI Usage Disclosure:** We used the AI models **Claude Sonnet 5.5**, **Gemini Hydrogen**, and **Gemini Helium** as coding assistants. <br>
> **Visual Assets Note:** This game uses AI-generated graphic assets, a parody of the classic painting *The Creation of Adam* (Public Domain), and the freeware font *SF Pixelate*. Full details can be found in the [Assets & Copyright Disclaimer](#️-catatan-aset--hak-cipta-assets--copyright-disclaimer) section below.


## Informasi Proyek
- **Mata Kuliah:** Pemrograman Berorientasi Objek (PBO)
- **Bahasa & Framework:** Python (CLI & Django)
- **Output:** Aplikasi Rock-Paper-Scissors (RPS) berbasis Turn-Based RPG

---

## Cara Menjalankan Program

> [!TIP]
> ### Mode CLI (Terminal)
> Jalankan perintah berikut dari folder utama (`Project/`):
> ```bash
> python "backup/sebelum django/main.py"
> ```

> [!TIP]
> ### Mode WEB (Django)
> Jalankan perintah berikut dari folder utama (`Project/`):
> ```bash
> python manage.py runserver    
> ```

---

## Tim & Pembagian Peran (7 Anggota)

### Project Leader & Core Logic
- **Muhammad Awla Ridhani (Ketua Tim)**
  - *Peran:* System Architect & Technical Mentor
- **Hafiz Fansuri**
  - *Peran:* Pengembang berjalannya game dan mekanisme pengulangan permainan (*game loop*).
- **Muhammad Aditya**
  - *Peran:* Pengembang logika aturan Gunting Batu Kertas.
- **M. Aditya Wardana**
  - *Peran:* Pengembang fungsi skor (*scoring*) sekaligus pengembang berjalannya game.
- **Muhammad Rizki Fadhil**
  - *Peran:* Pengembang fungsi skor (*scoring*) sekaligus pengembang berjalannya game.
- **Muhammad Zikra**
  - *Peran:* Pengembang alur dan pengulangan game.
- **Rionaldi Adiguna Jaya**
  - *Peran:* Sound Design dan Background Music Producing, dan implementasi seluruh SFX dan BGM ke dalam Django.*.

---

## ⚠️ Catatan Aset & Hak Cipta / Assets & Copyright Disclaimer

### 🇮🇩 Bahasa Indonesia
1. **Aset Gambar Berbasis AI (*AI-Generated Assets*)**
   Sebagian besar aset visual dan elemen grafis (`.png`) di dalam game ini dibuat menggunakan bantuan kecerdasan buatan (*AI Image Generator*). Aset-aset ini digunakan khusus untuk kebutuhan pengembangan proyek akademik ini dan tidak diklaim sebagai karya ilustrasi manual.

2. **Parodi Lukisan Klasik (*The Creation of Adam*)**
   Salah satu aset *pixel art* dalam game ini merupakan parodi/adaptasi visual yang terinspirasi dari lukisan klasik **"The Creation of Adam"** karya Michelangelo (yang status hak ciptanya telah berada dalam **Public Domain**). Visual tersebut telah dimodifikasi ulang ke dalam gaya *pixel art* menggunakan AI untuk tujuan kreatif dan edukatif.

3. **Lisensi Kode Proyek**
   Kode sumber (*source code*) dalam repositori ini dikembangkan oleh tim kami untuk keperluan pembelajaran mata kuliah Pemrograman Berorientasi Objek (PBO). Silakan cantumkan kredit apabila ingin menggunakan atau memodifikasi kode ini.

4. **Font (*SF Pixelate*)**
   Game ini menggunakan font **SF Pixelate** dari **SHYFONTS** (`shyfonts.com`) yang berstatus **freeware**. Font ini **bukan karya tim kami** dan seluruh hak ciptanya tetap dimiliki oleh pembuatnya. Paket font disimpan utuh beserta dokumentasi aslinya di `game/static/game/fonts/sf_pixelate/`.

   > [!WARNING]
   > Ketentuan penggunaan font sesuai dokumentasi asli SHYFONTS:
   > - Font **tidak boleh dijual**, dan paketnya tidak boleh disertakan sebagai bagian dari produk atau kompilasi lain.
   > - Font **tidak boleh diganti namanya, diedit, atau dibuat variasinya** (termasuk dikonversi atau di-*subset*). Jangan ubah file font di folder tersebut.
   > - Jika paket font dibagikan ulang, **seluruh font dan dokumentasi aslinya harus ikut disertakan** dan hanya boleh dibagikan secara gratis melalui internet.
   > - Font disediakan *"as is"* tanpa garansi. Penggunaannya menjadi tanggung jawab pengguna.
   > - Dokumentasi asli tidak menyebut penggunaan komersial. Jika proyek ini dikembangkan untuk tujuan komersial, hubungi SHYFONTS (`info@shyfonts.com`) terlebih dahulu.

---

### 🇬🇧 English
1. **AI-Generated Assets**
   Most of the visual assets and graphic elements (`.png`) featured in this game were created using AI image generation tools. These assets are used solely for the development of this academic project and are not claimed as hand-drawn illustrations.

2. **Classic Artwork Parody (*The Creation of Adam*)**
   One of the pixel-art illustrations in this game is a creative visual parody inspired by Michelangelo's classic painting, **"The Creation of Adam"** (which resides in the **Public Domain**). The artwork has been reimagined into a pixel-art style using AI strictly for creative and educational purposes.

3. **Project Source Code License**
   The source code in this repository was developed by our team for Object-Oriented Programming (OOP) coursework. Please provide proper credit if you wish to use or modify this code.

4. **Font (*SF Pixelate*)**
   This game uses the **SF Pixelate** font by **SHYFONTS** (`shyfonts.com`), distributed as **freeware**. The font is **not our work** and all rights remain with its creator. The font package is kept intact, together with its original documentation, in `game/static/game/fonts/sf_pixelate/`.

   > [!WARNING]
   > Terms of use according to the original SHYFONTS documentation:
   > - The font **may not be sold**, and the package may not be included as part of another product or compilation.
   > - The font **may not be renamed, edited, or modified into alternate variations** (including conversion or subsetting). Do not alter the font files in that folder.
   > - If the font package is redistributed, **all fonts and the original documentation must be included**, and it may only be shared for free via the Internet.
   > - The font is provided *"as is"* with no warranty. Use is at your own risk.
   > - The original documentation does not mention commercial use. If this project is developed for commercial purposes, contact SHYFONTS (`info@shyfonts.com`) first.
