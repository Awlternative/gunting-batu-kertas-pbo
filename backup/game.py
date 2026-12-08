ronde = int(input("Masukkan jumlah ronde : "))
pilihan_cpu = ["gunting", "batu", "kertas"]

def game(pemain, ronde): # Ini menentukan menang atau kalah
    if pilihan == cpu:
        print(f"Ronde ke-{ronde+1}, Hasilnya: Seimbang")
    elif pilihan == "gunting" and cpu == "kertas":
        print(f"CPU --> {cpu}")
        print(f"Anda --> {pilihan}")
        print(f"Ronde ke-{ronde+1}, Anda Menang")
    elif pilihan == "kertas" and cpu == "batu":
        print(f"CPU --> {cpu}")
        print(f"Anda --> {pilihan}")
        print(f"Ronde ke-{ronde+1}, Anda Menang")
    elif pilihan == "batu" and cpu == "gunting":
        print(f"CPU --> {cpu}")
        print(f"Anda --> {pilihan}")
        print(f"Ronde ke-{ronde+1}, Anda Menang")
    else:
        print(f"Ronde ke-{ronde+1}, Anda kalah")
