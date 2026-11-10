# Rock Paper Scissors CLI Game 🎮

Sebuah proyek sederhana untuk permainan Batu Gunting Kertas (Rock Paper Scissors) berbasis teks (CLI) yang dibangun menggunakan bahasa pemrograman Python. Proyek ini dibuat sebagai bagian dari Ujian Mata Kuliah PBO.

## ✨ Fitur Utama

- **Gameplay Interaktif:** Bermain melawan komputer langsung melalui terminal / command prompt.
- **Logika Acak (Randomized AI):** Komputer memilih Batu, Gunting, atau Kertas secara acak menggunakan modul bawaan Python.
- **Validasi Input:** Menangani input pengguna untuk memastikan permainan berjalan lancar.

## 🛠️ Teknologi yang Digunakan

- Bahasa Pemrograman: Python 3.14
- Modul Bawaan: `random` (untuk pilihan komputer)

## 🚀 Cara Menjalankan Proyek di Lokal

Ikuti langkah-langkah berikut untuk mencoba permainan ini di komputer Anda:

### 1. Prasyarat
Pastikan Anda sudah menginstal Python 3.14 di sistem Anda.

### 2. Klon Repositori
Karena kode proyek berada di branch `contoh`, lakukan klon dengan menentukan branch tersebut secara spesifik:
```bash
git clone -b contoh https://github.com
cd nama-repositori
```

### 3. Jalankan Permainan
Eksekusi file skrip utama menggunakan terminal:
```bash
python latihangbk.py
```

## 📂 Struktur Folder Proyek

```text
├── README.md          # Peringatan
└── latihangbk.py      # Skrip utama logika game Batu Gunting Kertas
```

## 📝 Catatan Pengembangan

Saat ini proyek berada di branch `contoh` untuk keperluan latihan dan pengembangan awal. Repositori ini akan terus diperbarui dan diintegrasikan ke branch `main` seiring bertambahnya fitur baru (seperti integrasi dengan web framework Django).





# 🚀 Roadmap & Pembagian Tugas Projek PBO: Gunting Batu Kertas (Terminal & Web)

## 📌 Informasi Proyek
- **Mata Kuliah:** Pemrograman Berorientasi Objek (PBO)
- **Durasi Work:** 4 Minggu
- **Bahasa & Framework:** Python 3.x & Django Framework
- **Output:** 
  1. Aplikasi Rock-Paper-Scissors (RPS) berbasis Console/Terminal (Pure OOP)
  2. Aplikasi Rock-Paper-Scissors berbasis Web dengan Django UI

---

## 👥 Tim & Pembagian Peran (6 Anggota)

Guna mengintegrasikan prinsip PBO dan membagi beban 6 orang pada proyek ini, tim dibagi menjadi **3 Fokus Utamanya**:

### 👑 Project Leader & Core Logic
- **Muhammad Awla Ridhani (Ketua Tim)**
  - *Peran:* System Architect & Backend Lead
  - *Fokus:* Merancang Arsitektur Class OOP Utama, mengkoordinasikan integrasi Terminal dan Django, serta me-review *Code Base*.

### 💻 Tim Terminal & Core OOP Engine
### 🌐 Tim Web & Django Integration
### 🧪 Tim Database, QA & Documentation


- **Hafiz Fansuri**
  - *Peran:  CLI
  - *Fokus:  
- **Muhammad Aditya**
  - *Peran:  UI/UX DESIGNER
  - *Fokus:  Membuat mockup & prototyping serta desain ui/ux untuk tampilan web django
- **M. Aditya Wardana**
  - *Peran:-
  - *Fokus:-

- **Muhammad Rizki Fadhil**
  - *Peran:* -
  - *Fokus:* -
- **Muhammad Zikra**
  - *Peran:* -
  - *Fokus:* -

- **Rionaldi Adiguna Jaya**
  - *Peran:-
  - *Fokus:-

---

## 🗓️ Timeline 4 Minggu

```
[Minggu 1] ─── Perancangan Class OOP & Game Terminal Base
[Minggu 2] ─── Penyempurnaan Terminal Engine & Setup Base Django
[Minggu 3] ─── Integrasi Class Logic ke Web & Desain UI Django
[Minggu 4] ─── Database Leaderboard, Testing, Finalisasi Laporan & Presentasi
```

---

## 📅 Detail To-Do List Mingguan

### 📍 Minggu 1: Design System & Core Terminal Development
**Fokus:** Membangun *Core Logic* berbasis OOP murni tanpa dependensi framework.
---

### 📍 Minggu 2: Refactoring Terminal Engine & Inisiasi Django
**Fokus:** Memastikan CLI Game stabil 100% dan memulai repositori Django Web. 
---
## role dan jobdesk belum dibagi!!
### 📍 Minggu 3: Development Web UI & Web Logic Integration
**Fokus:** Menghubungkan Game Logic PBO ke dalam Web Django (Session-based state)
---

### 📍 Minggu 4: Database Persistence, Testing, & Finalisasi
**Fokus:** Penyempurnaan Fitur Tambahan, Bug Fixing, Laporan Akhir PBO.
---

## 🎯 Penerapan Konsep PBO yang Harus Ada
Agar nilai PBO maksimal, pastikan kriteria ini ada di dalam kode:
1. **Encapsulation:** Penggunaan *private/protected attribute* (contoh: `__score`, `__choice`) dengan getter/setter.
2. **Inheritance:** Class `Player` diturunkan menjadi `HumanPlayer` dan `BotPlayer`.
3. **Polymorphism:** Method `make_move()` di-override oleh `HumanPlayer` (input user) dan `BotPlayer` (random/AI).
4. **Abstraction:** Class/Interface abstrak `BaseGame` untuk mendefinisikan standar alur permainan baik di Terminal maupun Web.

# 🎮 Aset Grafis Game Gunting Batu Kertas

Daftar berikut berisi seluruh aset gambar (.png) bergaya *pixel art* yang digunakan di dalam proyek game. Jangan mengubah nama file ini agar sistem pembacaan aset di dalam kode program tidak mengalami *error*.

## 📂 Struktur & Daftar Aset Game

### 🔀 Tangan Player
*   `guntingPlayer.png` — Aset tangan player mengeluarkan isyarat gunting.
*   `batuPlayer.png` — Aset tangan player mengeluarkan isyarat batu.
*   `kertasPlayer.png` — Aset tangan player mengeluarkan isyarat kertas.

### 🤖 Tangan CPU
*   `guntingCPU.png` — Aset tangan CPU mengeluarkan isyarat gunting.
*   `batuCPU.png` — Aset tangan CPU mengeluarkan isyarat batu.
*   `kertasCPU.png` — Aset tangan CPU mengeluarkan isyarat kertas.

### ⏳ Tangan StandBy & Pra ATTACK
*   `idlePlayer.png` — Posisi tangan standby/diam milik player.
*   `idleCPU.png` — Posisi tangan standby/diam milik CPU.
*   `praAttackPlayer.png` — Posisi tangan ancang-ancang ancaman/genggaman milik player sebelum memukul.
*   `praAttackCPU.png` — Posisi tangan ancang-ancang ancaman/genggaman milik CPU sebelum memukul.

### 🖼️ Element Halaman Utama
*   `guntingbatukertasMainMenu.png` — Logo/Judul utama game di menu depan.
*   `homeButton.png` — Tombol untuk kembali ke menu utama.
*   `creditsButton.png` — Tombol untuk melihat halaman pembuat/kredit game.
*   `startButton.png` — Tombol untuk memulai permainan.
*   `background.png` — Latar belakang visual untuk halaman utama.

### 👥 Credits
*   `creditsMain.png` — Teks utama kredit.
*   `daftarKelompok.png` — Tampilan gambar yang berisi jejeran nama anggota kelompok beserta kontribusinya masing-masing.

### 🎬 Transisi
*   `backgroundLevel.png` — Latar belakang transisi perpindahan level/babak.

### ⚔️ Permainan
*   `healthBarPlayer.png` — Indikator nyawa/sisa HP milik player (bentuk pixel heart).
*   `healthBarCPU.png` — Indikator nyawa/sisa HP milik CPU.
*   `menang.png` — Tampilan grafis/banner ketika player memenangkan babak.
*   `kalah.png` — Tampilan grafis/banner ketika player kalah dalam babak.
*   `seri.png` — Tampilan grafis/banner ketika hasil pertandingan seimbang/draw.

### 🖱️ Input
*   `guntingButton.png` — Tombol UI yang ditekan player untuk memilih gunting.
*   `batuButton.png` — Tombol UI yang ditekan player untuk memilih batu.
*   `kertasButton.png` — Tombol UI yang ditekan player untuk memilih kertas.

### ➕ Additional
*   `kembaliBack.png` — Tombol tambahan untuk navigasi mundur/kembali ke halaman sebelumnya.




