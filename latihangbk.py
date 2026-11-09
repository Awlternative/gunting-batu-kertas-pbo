import random

pilihan = ["batu", "kertas", "batu"]
daftar_ambasafat = [
    "Orang yang tidak melihat lubang didepannya, berpotensi melihat lubang yang lebih dalam.",
    "Sehitam-hitamnya orang, keluarnya pasti putih",
    "Ambasafat tidak pernah memaksa siapapun untuk menemukan makna, ia hanya menyediakan ruang bagi mereka yang ingin mencarinya.",
    "Ambativasi tanpa aksi hanyalah muawani 😹",
    "Dihina karena tidak putih, ingat coklat lebih manis daripada muwani loh ya"
]

ronde = 1
skor_anda = 0
skor_komputer = 0

print("\n" + "=" * 50)
print("        WELCOME TO NGAWI SELATAN JANKENPON")
print("=" * 50)

while True:
    print("\n" + "=" * 50)
    print(f"                 RONDE KE-{ronde}")
    print("=" * 50)

    pilihan_acak = random.choice(pilihan)
    pilihan_pemain = input("satsitsut (gunting/batu/kertas): ").lower()
    
    print(f"komputer\t: {pilihan_acak}")
    print(f"anda\t\t: {pilihan_pemain}")

    if pilihan_pemain == pilihan_acak:
        print("Seri Loh Ya")

    elif (pilihan_pemain == "batu" and pilihan_acak == "gunting") or (pilihan_pemain == "kertas" and pilihan_acak == "batu") or (pilihan_pemain == "gunting" and pilihan_acak == "kertas"):
        print("Kelasssss")
        skor_anda += 1

    else:
        print("Kalah Loh ya")
        skor_komputer += 1

    print(f" {skor_anda} - {skor_komputer} ")

    lagi_ga = input("Rematch boss? (y/n): ").lower()

    if lagi_ga != 'y':

        print("\n" + "=" * 50)
        print("        HASIL SKOR AKHIR")
        print(f"Kamu        : {skor_anda} Poin")
        print(f"Komputer    : {skor_komputer} Poin")
        print("=" * 50)
        
        if skor_anda > skor_komputer:
            print("KAMU SANG CHAMPION JUARA JUAWARA NGAWI SELATAN JANKENPON CUP 2069 LOH YA")
        elif skor_komputer > skor_anda:
            print("AMBATRON ROBOT AI PROF. RUSDI MEMENANGKAN JUARA NGAWI SELATAN JANKENPON 2069")
        else:
            print("SETIAP PERTANDINGAN YANG TIDAK TERSELESAIKAN MAKA HARUS DISELESAIKAN DI RANJANG LOH YA")
        print("=" * 50)

        ambasafat = random.choice(daftar_ambasafat)
        print("\n" + "=" * 50)
        print(f'"{ambasafat}"')
        print("\t\t\t\t\t~Ambasafat")
        print("=" * 50)
        break
    else:
        ronde += 1


