# pindah aturan permainan gunting batu kertas
import random

pilihan = ["gunting", "batu", "kertas"]


def game(player, bot, ronde):
    player = player.strip().lower()
    bot = bot.strip().lower()

    if player not in pilihan:
        print(f"Pilihan '{player}' Invalid. Pilih antara gunting, batu, dan kertas!")
        return "Invalid"
    else:
        print(f"* Bot --> {bot}")
        print(f"* Anda --> {player}")

        if player == bot:
            print(f"Ronde ke-{ronde}, Hasilnya: Seimbang")
            return "imbang"
        elif (
            (player == "gunting" and bot == "kertas")
            or (player == "kertas" and bot == "batu")
            or (player == "batu" and bot == "gunting")
        ):
            print(f"Ronde ke-{ronde}, Anda Menang")
            return "menang"
        else:
            print(f"Ronde ke-{ronde}, Anda kalah")
            return "kalah"
    
