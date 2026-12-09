from rules import pilihan

class Leveling:
    
    def __init__(self):
        self.level = 1
        self.maks_level = 0

    def atur_jumlah_level(self):
        while True:
            jumlah = input("Masukkan jumlah level yang ingin dimainkan : ").strip()
            
            if jumlah.isdigit() and int(jumlah) > 0:
                self.maks_level = int(jumlah)
                break
            else:
                print("Jumlah level harus berupa angka diatas 0.")

    def buat_status_level(self):
        hp_player = 20
        hp_bot = min(10 + 10 * (self.level - 1), 50)
        atk_player = min(5 + (self.level - 1), 10)
        atk_bot = 2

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
        return base_atk * (2 ** streak)

    def naik_level(self):
        self.level += 1

    def reset_level(self):
        self.level = 1

    def sudah_tamat(self):
        return self.level > self.maks_level