## Leveling: input level, status player & bot

class Leveling:
    def __init__(self):
        self.level = 1
        self.maks_level = 1

    def atur_jumlah_level(self):
        while True:
            try:
                jumlah = int(input("Masukkan jumlah level yang ingin dimainkan : "))
                if jumlah > 0:
                    self.maks_level = jumlah
                    break
                print("Jumlah level minimal 1.")
            except ValueError:
                print("Masukkan angka yang valid.")

    def buat_status_level(self):
        hp_player = 20
        hp_bot = min(20 + 10 * (self.level - 1), 150)
        atk_player = min(5 + (self.level - 1), 10)
        atk_bot = 2

        return {
            "hp_player": hp_player,
            "hp_max_player": hp_player,
            "hp_bot": hp_bot,
            "hp_max_bot": hp_bot,
            "atk_player": atk_player,
            "atk_bot": atk_bot,
            "streak_player": 0,
            "streak_bot": 0,
        }

    def hitung_damage(self, base_atk, streak):
        # Menggandakan damage 2 kali lipat tiap menang beruntun (1x, 2x, 4x, 8x, ...)
        return base_atk * (2 ** streak)

    def naik_level(self):
        self.level += 1

    def reset_level(self):
        self.level = 1

    def sudah_tamat(self):
        return self.level > self.maks_level
    




## aturan permainan gunting batu kertas

pilihan_cpu = ["gunting", "batu", "kertas"]


def game(pemain, cpu, ronde):
    pemain_lower = pemain.lower()
    print(f"* CPU --> {cpu}")
    print(f"* Anda --> {pemain_lower}")

    if pemain_lower == cpu:
        print(f"Ronde ke-{ronde}, Hasilnya: Seimbang")
        return "imbang"
    elif (
        (pemain_lower == "gunting" and cpu == "kertas")
        or (pemain_lower == "kertas" and cpu == "batu")
        or (pemain_lower == "batu" and cpu == "gunting")
    ):
        print(f"Ronde ke-{ronde}, Anda Menang")
        return "menang"
    else:
        print(f"Ronde ke-{ronde}, Anda kalah")
        return "kalah"
    






## Penghitung skor kalah, menang & seimbang

class Scoreboard:
    def __init__(self):
        self.menang_level = 0
        self.imbang_level = 0
        self.kalah_level = 0

        self.total_menang = 0
        self.total_imbang = 0
        self.total_kalah = 0

    def catat_hasil(self, hasil):
        if hasil == "menang":
            self.menang_level += 1
            self.total_menang += 1
        elif hasil == "imbang":
            self.imbang_level += 1
            self.total_imbang += 1
        elif hasil == "kalah":
            self.kalah_level += 1
            self.total_kalah += 1

    def reset_level(self):
        self.menang_level = 0
        self.imbang_level = 0
        self.kalah_level = 0

    def reset_semua(self):
        self.reset_level()
        self.total_menang = 0
        self.total_imbang = 0
        self.total_kalah = 0

    def tampilkan_level(self):
        print(
            f"Untuk hasil level ini yaitu menang {self.menang_level} kali, "
            f"imbang {self.imbang_level} kali, kalah {self.kalah_level} kali."
        )

    def tampilkan_total(self):
        print(
            f"Total keseluruhan yaitu menang {self.total_menang} kali, "
            f"imbang {self.total_imbang} kali, kalah {self.total_kalah} kali."
        )




## Jalan permainan, perulangan ronde, clear CLI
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



# Pemanggil utama
if __name__ == "__main__":
    mulai_permainan()