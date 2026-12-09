# pisahkan perulangan game dari main,py kesini

import os
import random


def bersih_layar():
    os.system("cls" if os.name == "nt" else "clear")


def mulai_permainan():
    bersih_layar()
    print("=== GAME GUNTING BATU KERTAS ===")

    leveling = Leveling()
    scoreboard = Scoreboard()
    leveling.atur_jumlah_level()

    while not leveling.sudah_tamat():
        bersih_layar()
        status = leveling.buat_status_level()
        scoreboard.reset_level()
        ronde = 0

        print(f"=== LEVEL {leveling.level} / {leveling.maks_level} ===")

        while status["hp_player"] > 0 and status["hp_bot"] > 0:
            print(
                f"\nHP Anda : {status['hp_player']}/{status['hp_max_player']} | "
                f"ATK: {status['atk_player']} | Streak: {status['streak_player']}"
            )
            print(
                f"HP CPU  : {status['hp_bot']}/{status['hp_max_bot']} | "
                f"Streak CPU: {status['streak_bot']}"
            )

            pilihan = input("Masukkan pilihan anda (gunting/batu/kertas) atau 'keluar' : ").lower().strip()

            if pilihan == "keluar":
                print(f"\nPermainan dihentikan di Level {leveling.level}.")
                scoreboard.tampilkan_level()
                scoreboard.tampilkan_total()
                return

            if pilihan not in pilihan_cpu:
                print("Tidak ada pilihan lainnya")
                continue

            ronde += 1
            cpu = random.choice(pilihan_cpu)
            hasil = game(pilihan, cpu, ronde)
            scoreboard.catat_hasil(hasil)

            if hasil == "menang":
                dmg = leveling.hitung_damage(status["atk_player"], status["streak_player"])
                status["streak_player"] += 1
                status["streak_bot"] = 0
                status["hp_bot"] = max(0, status["hp_bot"] - dmg)
                print(f"Serangan Anda masuk! Damage -{dmg} ke CPU")
            elif hasil == "kalah":
                dmg = leveling.hitung_damage(status["atk_bot"], status["streak_bot"])
                status["streak_bot"] += 1
                status["streak_player"] = 0
                status["hp_player"] = max(0, status["hp_player"] - dmg)
                print(f"Serangan CPU masuk! Damage -{dmg} ke Anda")

        # Cek kondisi selesai level (menang atau kalah)
        if status["hp_player"] <= 0:
            print(f"\nGAME OVER di Level {leveling.level}!")
            scoreboard.tampilkan_level()
            scoreboard.tampilkan_total()

            ulang = input("\nApakah anda ingin mengulang dari Level 1? (y/n): ").lower().strip()
            if ulang == "y":
                leveling.reset_level()
                scoreboard.reset_semua()
                bersih_layar()
                leveling.atur_jumlah_level()
                continue
            else:
                bersih_layar()
                print("Terima kasih sudah bermain!")
                return
        else:
            print(f"\nLevel {leveling.level} selesai! Anda menang di level ini!")
            scoreboard.tampilkan_level()
            leveling.naik_level()
            input("\nTekan Enter untuk melanjutkan...")
            bersih_layar()

    print("Selamat! Anda telah menyelesaikan semua level!")
    scoreboard.tampilkan_total()