import random
import sys                                          # direktori root agar bisa import file core/damage.py
from pathlib import Path
ROOT_DIR = Path(__file__).resolve().parent.parent   # ambil direktori root (folder proyek)
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
from core.damage import Damage  # mengambil class Damage dari Damage.py
from core.leveling import Leveling


class GameGBK:
    def __init__(self):
        self.pilihan_dict = {
            'g': 'gunting',
            'b': 'batu',
            'k': 'kertas'
        }
        self.leveling = Leveling()  memakai core/leveling
        self.player = Damage(base_atk=self.leveling.atk_player()) 
        self.bot = Damage(base_atk=2)
        self.mulai_level()

    def mulai_level(self):
        # 2. Ambil stat HP Bot & ATK Player langsung dari Leveling
        self.hp_player = 10
        self.hp_bot = self.leveling.hp_bot()               
        self.player.naik_level(self.leveling.atk_player()) 
        
        print(f"\n--- LEVEL {self.leveling.level} ---")
        print(f"HP Kamu: {self.hp_player} | HP Bot: {self.hp_bot} | ATK Kamu: {self.player.base_atk}")

    def mulai(self):
        print("=== GAME GUNTING BATU KERTAS ===")
        print("Keterangan: g = gunting, b = batu, k = kertas")

        while True:
            input_player = input("\nPilih (g/b/k) atau ketik 'keluar': ").lower().strip()

            if input_player == 'keluar':
                print(f"\nGame selesai! Kamu sampai level {self.level}")
                break

            if input_player not in self.pilihan_dict:
                print("Eits, pilihannya cuma 'g', 'b', 'k', atau 'keluar' ya!")
                continue

            player = self.pilihan_dict[input_player]
            bot = random.choice(list(self.pilihan_dict.values()))
            print(f"Komputer Memilih : {bot}")
            print(f"Anda Memilih     : {player}")

            if player == bot:
                print("Hasil: Seri! Ronde diulang.")
                continue   # tidak ada perubahan stat

            elif (player == 'batu' and bot == 'gunting') or \
                 (player == 'gunting' and bot == 'kertas') or \
                 (player == 'kertas' and bot == 'batu'):
                damage = self.player.menang()   # streak Player naik
                self.bot.kalah()                # streak Bot reset
                self.hp_bot -= damage
                print(f"Hasil: Kamu Menang! Streak {self.player.streak}, damage {damage}")

            else:
                damage = self.bot.menang()      # streak Bot naik
                self.player.kalah()             # streak Player reset
                self.hp_player -= damage
                print(f"Hasil: Kamu Kalah! Streak Bot {self.bot.streak}, damage {damage}")

            print(f"HP Kamu: {max(self.hp_player, 0)} | HP Bot: {max(self.hp_bot, 0)}")


            # 3. Panggil method naik_level() atau reset_level() saat HP habis
            if self.hp_bot <= 0:
                print("Bot kalah! Naik level!")
                self.leveling.naik_level()
                self.mulai_level()
                
            elif self.hp_player <= 0:
                print(f"GAME OVER! Kamu gugur di level {self.leveling.level}")
                ulang = input("Mau ulang dari Level 1? (y/n): ").lower().strip()
                if ulang == 'y':
                    self.leveling.reset_level()
                    self.player.kalah()  # Reset streak player jika ngulang
                    self.bot.kalah()     # Reset streak bot
                    self.mulai_level()
                else:
                    break




if __name__ == "__main__":
    game = GameGBK()
    game.mulai()
