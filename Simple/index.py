# M. Aditya Wardana
# C030325066
import random
from Player import Player   # mengambil class Damage dari Damage.py
from Enemy import Enemy    # mengambil class Damage dari HafizF.py


class GameGBK:
    def __init__(self):
        self.pilihan_dict = {
            'g': 'gunting',
            'b': 'batu',
            'k': 'kertas'
        }
        self.level = 1
        self.player = Player(base_atk=2, base_hp=20)   # Player
        self.enemy = Enemy(base_atk=1, base_hp=10)      # Musuh
        self.mulai_level()

    def mulai_level(self):
        # Atur stat sesuai level
        self.hp_player = self.player.base_hp
        print("Nyawa pemain:",self.hp_player) 

        self.hp_enemy = self.enemy.hp_awal
        print("Nyawa CPU:",self.hp_enemy) 
        # self.hp_enemy = min(10 + 2 * (self.level - 1), 100)    # base 10, +1hp per level, maks 20
        # self.hp_enemy = min(10 + 2 * (self.level - 1), 100)   
        self.player.naik_level(min(2 + (self.level - 1), 10))  
        print(f"\n--- LEVEL {self.level} ---")
        print(f"HP Kamu: {self.hp_player} | HP Bot: {self.hp_enemy} | ATK Kamu: {self.player.base_atk}")

    def mulai(self):
        print("=== GAME GUNTING BATU KERTAS ===")
        print("Keterangan: g = gunting, b = batu, k = kertas")

        while True:
            input_pemain = input("\nPilih (g/b/k) atau ketik 'keluar': ").lower().strip()

            if input_pemain == 'keluar':
                print(f"\nGame selesai! Kamu sampai level {self.level}")
                break

            if input_pemain not in self.pilihan_dict:
                print("Eits, pilihannya cuma 'g', 'b', 'k', atau 'keluar' ya!")
                continue

            pemain = self.pilihan_dict[input_pemain]
            komputer = random.choice(list(self.pilihan_dict.values()))
            print(f"Komputer Memilih : {komputer}")
            print(f"Anda Memilih     : {pemain}")

            if pemain == komputer:
                print("Hasil: Seri! Ronde diulang.")
                continue   # tidak ada perubahan stat
            elif (pemain == 'batu' and komputer == 'gunting') or \
                 (pemain == 'gunting' and komputer == 'kertas') or \
                 (pemain == 'kertas' and komputer == 'batu'):
                damage = self.player.menang()   # streak Player naik
                self.enemy.kalah()                # streak Bot reset
                self.hp_enemy -= damage
                print(f"Hasil: Kamu Menang! Streak {self.player.streak}, damage {damage}")
            else:
                damage = self.enemy.menang()      # streak Bot naik
                self.player.kalah()             # streak Player reset
                self.hp_player -= damage
                print(f"Hasil: Kamu Kalah! Streak Bot {self.enemy.streak}, damage {damage}")

            print(f"HP Kamu: {max(self.hp_player, 0)} | HP Bot: {max(self.hp_enemy, 0)}")

            # Cek hasil level
            if self.hp_enemy <= 0:
                print("Bot kalah! Naik level!")
                self.level += 1
                self.mulai_level()          # streak tetap tersimpan (carry-over)
            elif self.hp_player <= 0:
                print(f"GAME OVER! Kamu sampai level {self.level}")
                break


if __name__ == "__main__":
    game = GameGBK()
    game.mulai()
