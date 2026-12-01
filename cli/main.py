import random
from core.damage import Damage  # mengambil class Damage dari Damage.py


class GameGBK:
    def __init__(self):
        self.pilihan_dict = {
            'g': 'gunting',
            'b': 'batu',
            'k': 'kertas'
        }
        self.level = 1
        self.player = Damage(base_atk=2)   # damage & streak Player
        self.bot = Damage(base_atk=2)      # damage & streak Bot
        self.mulai_level()

    def mulai_level(self):
        # Atur stat sesuai level
        self.hp_player = 10
        self.hp_bot = min(10 + 2 * (self.level - 1), 100)    # HP Bot +2 per level, maks 100
        self.player.naik_level(min(2 + (self.level - 1), 10))  # ATK Player +1 per level, maks 10
        print(f"\n--- LEVEL {self.level} ---")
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

            # Cek hasil level
            if self.hp_bot <= 0:
                print("Bot kalah! Naik level!")
                self.level += 1
                self.mulai_level()          # streak tetap tersimpan (carry-over)
            elif self.hp_player <= 0:
                print(f"GAME OVER! Kamu sampai level {self.level}")
                break


if __name__ == "__main__":
    game = GameGBK()
    game.mulai()
