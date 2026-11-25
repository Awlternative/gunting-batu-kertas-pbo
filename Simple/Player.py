# Muhammad Rizki Fadhil
# C030325029

class Player:
    def __init__(self, base_atk, base_hp):
        self.base_atk = base_atk   # ATK dasar
        self.base_hp = base_hp
        self.streak = 0            # kemenangan beruntun

    def hitung(self):
        # Streak 0-1: damage = ATK dasar
        # Streak 2 ke atas: damage dikali 2 setiap streak
        if self.streak < 2:
            return self.base_atk
        return self.base_atk * 2

    def menang(self):
        self.streak += 1
        return self.hitung()

    def kalah(self):
        self.streak = 0

    def naik_level(self, atk_baru):
        # Streak tidak direset (carry-over)
        self.base_atk = atk_baru


# Contoh pakai
if __name__ == "__main__":
    player = Player(base_atk=2)
    print(player.menang())   # 2
    print(player.menang())   # 4
    print(player.menang())   # 8
    player.naik_level(3)     # pindah level, streak tetap 3
    print(player.hitung())   # 12
    player.kalah()           # streak reset
    print(player.hitung())   # 3