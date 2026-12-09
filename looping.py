import os
import random
from leveling import Leveling
from rules import game, pilihan
from scoreboard import Scoreboard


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
        status_level = leveling.buat_status_level()
        scoreboard.reset_level()
        nomor_ronde = 0

        print(f"=== LEVEL {leveling.level} / {leveling.maks_level} ===")

        while status_level["hp_player"] > 0 and status_level["hp_bot"] > 0:
            print(
                f"\nHP Anda : {status_level['hp_player']}/{status_level['hp_max_player']} | "
                f"ATK: {status_level['atk_player']} | Streak: {status_level['streak_player']}"
            )
            print(
                f"HP BOT  : {status_level['hp_bot']}/{status_level['hp_max_bot']} | "
                f"Streak BOT: {status_level['streak_bot']}"
            )

            pilihan_player = input(
                "Masukkan pilihan anda (gunting/batu/kertas) atau 'keluar' : "
            ).lower().strip()

            if pilihan_player == "keluar":
                print(f"\nPermainan dihentikan di Level {leveling.level}.")
                scoreboard.tampilkan_level()
                scoreboard.tampilkan_total()
                return

            if pilihan_player not in pilihan:
                print("Tidak ada pilihan lainnya.")
                continue

            nomor_ronde += 1
            pilihan_bot = random.choice(pilihan)
            hasil_ronde = game(pilihan_player, pilihan_bot, nomor_ronde)
            scoreboard.catat_hasil(hasil_ronde)

            if hasil_ronde == "menang":
                total_damage = leveling.hitung_damage(
                    status_level["atk_player"], status_level["streak_player"]
                )
                status_level["streak_player"] += 1
                status_level["streak_bot"] = 0
                status_level["hp_bot"] = max(0, status_level["hp_bot"] - total_damage)
                print(f"Serangan Anda masuk! Damage -{total_damage} ke BOT")
            elif hasil_ronde == "kalah":
                total_damage = leveling.hitung_damage(
                    status_level["atk_bot"], status_level["streak_bot"]
                )
                status_level["streak_bot"] += 1
                status_level["streak_player"] = 0
                status_level["hp_player"] = max(0, status_level["hp_player"] - total_damage)
                print(f"Serangan BOT masuk! Damage -{total_damage} ke Anda")
            else:
                print("Hasil seri! Tidak ada damage yang masuk.")

        if status_level["hp_player"] <= 0:
            print(f"\nGAME OVER di Level {leveling.level}!")
            scoreboard.tampilkan_level()
            scoreboard.tampilkan_total()

            konfirmasi_ulang = input(
                "\nApakah anda ingin mengulang dari Level 1? (y/n): "
            ).lower().strip()
            if konfirmasi_ulang == "y":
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