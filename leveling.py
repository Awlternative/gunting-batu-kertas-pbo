# pindah kode leveling kesini
from rules import pilihan

class Leveling:
    # inisialisasi level awal dan level maksimal
    def __init__(self):
        self.level = 1
        self.maks_level = 0

    def atur_jumlah_level(self):
        # meminta input jumlah level dari pemain
        while True:
            jumlah = input("Masukkan jumlah level yang ingin dimainkan : ")
            if jumlah is not pilihan:
                print("Jumlah level harus berupa angka diatas 0.")
            else:
                self.maks_level = jumlah
                break

    def buat_status_level(self):
        # inisialisasi status level, termasuk HP dan attack
        hp_player = 20
        hp_bot = min(10 + 10 * (self.level - 1), 50)
        atk_player = min(5 + (self.level - 1), 10)
        atk_bot = 2

        # mengembalikan nilai stats ke main.py
        return{ 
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
        # naik level setelah menang
        self.level += 1

    def reset_level(self):
        # reset level setelah kalah
        self.level = 1

    def sudah_tamat(self):
        # cek apakah sudah mencapai level maksimal
        return self.level > self.maks_level