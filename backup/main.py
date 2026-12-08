# import random

# ronde = int(input("Masukkan jumlah ronde : "))
# pilihan_cpu = ["gunting", "batu", "kertas"]


# def game(pemain, cpu, ronde): # Ini menentukan menang atau kalah
#     pemain_lower = pemain.lower()
#     if pemain_lower == cpu:
#         print(f"CPU --> {cpu}")
#         print(f"Anda --> {pemain}")
#         print(f"Ronde ke-{ronde+1}, Hasilnya: Seimbang")
#     elif pemain_lower == "gunting" and cpu == "kertas" or pemain_lower == "kertas" and cpu == "batu" or pemain_lower == "batu" and cpu == "gunting":
#         print(f"CPU --> {cpu}")
#         print(f"Anda --> {pemain}")
#         print(f"Ronde ke-{ronde+1}, Anda Menang")
#     else:
#         print(f"CPU --> {cpu}")
#         print(f"Anda --> {pemain}")
#         print(f"Ronde ke-{ronde+1}, Anda kalah")


# for i in range(ronde):
#     pilihan = str(input("Masukkan pilihan anda (gunting/batu/kertas) : ").lower())
#     cpu = random.choice(pilihan_cpu)

#     if pilihan not in pilihan_cpu:
#         print("Tidak ada pilihan lainnya")
#     else:
#         game(pilihan, cpu, i)
#         i += 1

import os, random, sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
from damage import Damage

if os.name == "nt":
    os.system("")

R, B, DIM = "\033[0m", "\033[1m", "\033[2m"
MERAH, HIJAU, KUNING, BIRU, UNGU, CYAN = "\033[91m", "\033[92m", "\033[93m", "\033[94m", "\033[95m", "\033[96m"
PILIHAN = {"g": "gunting", "b": "batu", "k": "kertas"}
WARNA_P = {"gunting": KUNING, "batu": HIJAU, "kertas": BIRU}
MENANG = {("batu", "gunting"), ("gunting", "kertas"), ("kertas", "batu")}

w = lambda t, c, b=False: f"{c}{B if b else ''}{t}{R}"
pl = lambda p: w(p, WARNA_P[p], True)
bersih = lambda: os.system("cls" if os.name == "nt" else "clear")

def hp_str(label, hp, maks, warna=MERAH):
    hp = max(0, hp)
    isi = round((hp / max(1, maks)) * 10)
    return f"{w(label, warna, True)} [{w('█' * isi + '░' * (10 - isi), warna)}] {w(f'{hp}/{maks}', warna, True)}"

class GameGBK:
    def __init__(self):
        self.level = 1
        self.player, self.bot = Damage(2), Damage(1)
        self.mulai_level()

    def mulai_level(self):
        self.hp_max_p, self.hp_max_b = 10, min(10 + 2 * (self.level - 1), 100)
        self.hp_p, self.hp_b = self.hp_max_p, self.hp_max_b
        self.menang, self.imbang, self.kalah = 0, 0, 0
        self.player.naik_level(min(2 + (self.level - 1), 10))
        self.player.kalah()
        self.bot.kalah()

    def status(self):
        print(f"{w(f'=== LEVEL {self.level} ===', UNGU, True)}")
        print(f"{hp_str('HP Kamu', self.hp_p, self.hp_max_p, HIJAU)} | {w(f'ATK: {self.player.base_atk}', KUNING, True)}")
        print(f"{hp_str('HP Bot ', self.hp_b, self.hp_max_b, MERAH)} | {w(f'Streak: {self.player.streak}', CYAN, True)}")

    def tampilkan_scoreboard(self):
        print(
            f"Untuk hasil yaitu "
            f"{w(f'menang {self.menang} kali', HIJAU, True)}, "
            f"{w(f'imbang {self.imbang} kali', DIM, True)}, "
            f"{w(f'kalah {self.kalah} kali', MERAH, True)}."
        )

    def mulai(self):
        bersih()
        print(w("=== GAME GUNTING BATU KERTAS ===", CYAN, True))
        print(f"Pilih: g={pl('gunting')}, b={pl('batu')}, k={pl('kertas')} (atau 'keluar')")
        while True:
            print()
            self.status()
            inp = input(f"\nPilih ({w('g', KUNING, True)}/{w('b', HIJAU, True)}/{w('k', BIRU, True)}) atau keluar: ").lower().strip()
            if inp == "keluar":
                print(f"\nSelesai di {w(f'Level {self.level}', UNGU, True)}!")
                self.tampilkan_scoreboard()
                break
            if inp not in PILIHAN:
                print(w("Input tidak valid! Gunakan g, b, k, atau keluar.", KUNING))
                input("Tekan Enter untuk lanjut...")
                bersih()
                continue

            bersih()
            self.status()
            p = PILIHAN[inp]
            b = random.choices(["gunting", "batu", "kertas"], weights=[3, 1, 1])[0]
            print(f"\nKamu: {pl(p)}  vs  Bot: {pl(b)}")
            if p == b:
                self.imbang += 1
                print(w("Seri! Ronde diulang.", DIM))
                input("Tekan Enter untuk lanjut...")
                bersih()
                continue
            if (p, b) in MENANG:
                self.menang += 1
                dmg = self.player.menang()
                self.bot.kalah()
                self.hp_b -= dmg
                print(f"{w('Menang!', HIJAU, True)} Damage {w(f'-{dmg}', MERAH, True)} | Streak {self.player.streak}")
            else:
                self.kalah += 1
                dmg = min(self.bot.menang(), 2)
                self.player.kalah()
                self.hp_p -= dmg
                print(f"{w('Kalah!', MERAH, True)} Damage {w(f'-{dmg}', MERAH, True)} | Streak Bot {self.bot.streak}")

            if self.hp_p <= 0:
                print(w(f"\nGAME OVER di Level {self.level}!", MERAH, True))
                self.tampilkan_scoreboard()
                if input("Main lagi? (y/n): ").lower().strip() == "y":
                    self.__init__()
                    bersih()
                    continue
                break
            if self.hp_b <= 0:
                print(w(f"\nLevel {self.level} selesai! Naik level!", HIJAU, True))
                self.tampilkan_scoreboard()
                self.level += 1
                self.mulai_level()

            input("Tekan Enter untuk ronde berikutnya...")
            bersih()

if __name__ == "__main__":
    GameGBK().mulai()
