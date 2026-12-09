import random

print("Game Gunting Batu Kertas Dimulai")
jumlah_ronde = int(input("Masukkan Jumlah Ronde : "))

opsi = ["gunting", "batu", "kertas"]
Menang = 0
Imbang = 0
Kalah = 0

for ronde in range(1, jumlah_ronde + 1):
    pilihan_user = input("Masukkan Pilihan Kamu (Gunting/Batu/Kertas) : ")
    pilihan_cpu = random.choice(opsi)

    print(f"* Bot --> {pilihan_cpu}")
    print(f"* Kamu --> {pilihan_user}")

    user_lower = pilihan_user.lower()

    if user_lower == pilihan_cpu:
        print(f"Ronde ke-{ronde}, Hasil Seimbang")
        Imbang += 1
    elif (
        (user_lower == "gunting" and pilihan_cpu == "kertas")
        or (user_lower == "batu" and pilihan_cpu == "gunting")
        or (user_lower == "kertas" and pilihan_cpu == "batu")
    ):
        print(f"Ronde ke-{ronde}, Kamu Menang")
        Menang += 1
    elif user_lower in opsi:
        print(f"Ronde ke-{ronde}, Kamu Kalah")
        Kalah += 1
    else:
        print(f"{user_lower}")
        print(f"Ronde ke-{ronde}, Pilihan Tidak Valid")

print(f"Untuk Hasil Yaitu Menang {Menang} kali, Imbang {Imbang} kali, Kalah {Kalah} kali.")