skor = {"menang": 0, "seimbang": 0, "kalah": 0}

def catat(hasil):
    # Mencatat hasil satu ronde: "menang", "seimbang", atau "kalah"
    skor[hasil] += 1

def scoreboard():
    # Menampilkan hasil akhir setelah semua ronde selesai
    print(f"Untuk hasil Anda yaitu menang {skor['menang']} kali, "
          f"seimbang {skor['seimbang']} kali, kalah {skor['kalah']} kali.")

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