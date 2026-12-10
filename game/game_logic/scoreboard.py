class Scoreboard:
    def __init__(self):
        self.menang_level = 0
        self.seimbang_level = 0
        self.kalah_level = 0

        self.total_menang = 0
        self.total_seimbang = 0
        self.total_kalah = 0

    def catat_hasil(self, hasil):
        if hasil == "menang":
            self.menang_level += 1
            self.total_menang += 1
        elif hasil == "kalah":
            self.kalah_level += 1
            self.total_kalah += 1
        else:
            self.seimbang_level += 1
            self.total_seimbang += 1

    def reset_level(self):
        self.menang_level = 0
        self.seimbang_level = 0
        self.kalah_level = 0

    def reset_semua(self):
        self.reset_level()
        self.total_menang = 0
        self.total_seimbang = 0
        self.total_kalah = 0

    def tampilkan_level(self):
        return (
            f"Untuk hasil level ini yaitu menang {self.menang_level} kali, "
            f"seimbang {self.seimbang_level} kali, kalah {self.kalah_level} kali."
        )

    def tampilkan_total(self):
        return (
            f"Total keseluruhan yaitu menang {self.total_menang} kali, "
            f"seimbang {self.total_seimbang} kali, kalah {self.total_kalah} kali."
        )