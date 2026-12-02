class Leveling:
    def __init__(self):
        self.level = 1

    def naik_level(self):
        # Menang: level naik
        self.level += 1

    def reset_level(self):
        # Kalah: level kembali ke 1
        self.level = 1

    def hp_bot(self):
        # Base HP Bot 10, +2 per level, maks 100
        return min(10 + 2 * (self.level - 1), 100)

    def atk_player(self):       
        # Base ATK Player 2, +1 per level, maks 10
        return min(2 + (self.level - 1), 10)


# Contoh pakai
if __name__ == "__main__":
    lv = Leveling()
    print(lv.level)
    lv.naik_level()
    print(lv.level)
    lv.naik_level()
    print(lv.level, lv.hp_bot(), lv.atk_player())   # 3 14 4  (menang 2x)
    lv.reset_level()
    print(lv.level, lv.hp_bot(), lv.atk_player())   # 1 10 2  (kalah, reset)