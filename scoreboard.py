skor = {"menang": 0, "seimbang": 0, "kalah": 0}

def catat(hasil):
    # Mencatat hasil satu ronde: "menang", "seimbang", atau "kalah"
    skor[hasil] += 1

def scoreboard():
    # Menampilkan hasil akhir setelah semua ronde selesai
    print(f"Untuk hasil Anda yaitu menang {skor['menang']} kali, "
          f"seimbang {skor['seimbang']} kali, kalah {skor['kalah']} kali.")