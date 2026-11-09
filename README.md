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


- **Muhammad Aditya**
  - *Peran:  UIUX DESIGNER
  - *Fokus:  Membuat prototyping dan desain ui/ux untuk tampilan web django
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

  - Buat Diagram Kelas (Class Diagram UML) mencakup Class `Player`, `HumanPlayer`, `BotPlayer`, `GameRules`, dan `GameSession`.
  - Buat repositori Git (GitHub/GitLab) dan atur branch strategy (`main`, `dev-terminal`, `dev-web`).
  - Implementasi Base Class `Player` (Encapsulation untuk health/score).
  - Implementasi Subclass `HumanPlayer` & `BotPlayer` (Inheritance & Polymorphism pada method `make_move()`).
  - Buat game loop berbasis CLI/Terminal (`main.py`).
  - Penanganan input validator (mencegah error saat user memasukkan angka/huruf acak).
  - Mempelajari integrasi modul Python eksternal ke struktur file App Django.
  - Menyusun draft awal Bab 1-2 Laporan PBO (Latar Belakang & Perancangan Sistem).

---

### 📍 Minggu 2: Refactoring Terminal Engine & Inisiasi Django
**Fokus:** Memastikan CLI Game stabil 100% dan memulai repositori Django Web.

  - Menambahkan variasi mode di Terminal (Player vs Bot, Player vs Player, Best of 3/5).
  - Refactoring kode terminal agar *decoupled* (memisahkan antarmuka terminal dari logika PBO-nya).
  - Inisiasi Project Django (`django-admin startproject rps_game`) dan buat app `game`.
  - Mengimpor file class OOP core (dari minggu 1) ke dalam Django App (misal ke `game/logic/`).
  - Membuat *wireframe* halaman web (Halaman Utama, Halaman Bermain, Halaman Skor).
  - Setup base template HTML dan CSS framework (Bootstrap/Tailwind).
  - Code review hasil CLI engine dan penyesuaian arsitektur untuk Django views.
  - Menulis *Unit Testing* awal (`unittest`) untuk logika kemenangan (Gunting vs Kertas, dll).

---
## role dan jobdesk belum dibagi!!
### 📍 Minggu 3: Development Web UI & Web Logic Integration
**Fokus:** Menghubungkan Game Logic PBO ke dalam Web Django (Session-based state).

- [ ] **M. Rizki Fadhil:**
  - Membuat Views Django untuk menangani rute permainan (`play/`, `result/`, `reset/`).
  - Menggunakan Django `request.session` untuk menyimpan keadaan skor sementara selama ronde permainan.
- [ ] **Muhammad Zikra:**
  - Mengembangkan tampilan game interactive (tombol aksi Gunting, Batu, Kertas dengan Icon/Gambar).
  - Membuat halaman *Result Screen* yang menarik ketika game selesai.
- [ ] **M. Aditya Wardana & Muhammad Aditya:**
  - Membantu *mapping* logika bot di Django views agar kompatibel dengan request POST/GET.
- [ ] **M. Awla Ridhani:**
  - Memastikan *Reusability* (penggunaan ulang) Class PBO dari Terminal ke Web berjalan tanpa menulis ulang logika utama.
- [ ] **Rionaldi Adiguna Jaya:**
  - Merancang Model Database Django (`MatchHistory`) untuk menyimpan data statistik (Nama Player, Pilihan Player, Pilihan Bot, Hasil, Tanggal).

---

### 📍 Minggu 4: Database Persistence, Testing, & Finalisasi
**Fokus:** Penyempurnaan Fitur Tambahan, Bug Fixing, Laporan Akhir PBO.

- [ ] **Rionaldi Adiguna Jaya:**
  - Menghubungkan Form Nama Player di Web ke Database ORM Django.
  - Membuat tampilan Halaman *Leaderboard / Riwayat Pertandingan*.
- [ ] **M. Rizki Fadhil & M. Zikra:**
  - Polishing UI/UX Web, menambahkan animasi respons visual, dan penanganan error halaman (404/500).
- [ ] **Muhammad Aditya & M. Aditya Wardana:**
  - Pengujian akhir pada versi Terminal (CLI) dan menyusun *README.md* panduan cara running program.
- [ ] **M. Awla Ridhani:**
  - Integrasi akhir, final bug sweep pada versi Terminal & Web.
  - Mempersiapkan Slide Presentasi (PowerPoint).
- [ ] **Seluruh Anggota:**
  - Review Laporan Akhir PBO, pembuatan Video Demo Projek, dan gladi bersih presentasi.

---

## 🎯 Penerapan Konsep PBO yang Harus Ada
Agar nilai PBO maksimal, pastikan kriteria ini ada di dalam kode:
1. **Encapsulation:** Penggunaan *private/protected attribute* (contoh: `__score`, `__choice`) dengan getter/setter.
2. **Inheritance:** Class `Player` diturunkan menjadi `HumanPlayer` dan `BotPlayer`.
3. **Polymorphism:** Method `make_move()` di-override oleh `HumanPlayer` (input user) dan `BotPlayer` (random/AI).
4. **Abstraction:** Class/Interface abstrak `BaseGame` untuk mendefinisikan standar alur permainan baik di Terminal maupun Web.




