import random

class GameGBK:
    def __init__(self):
        # Singkatan ke kata aslinya
        self.pilihan_dict = {
            'g': 'gunting',
            'b': 'batu',
            'k': 'kertas'
        }
        self.skor = 0

    def mulai(self):
        print("=== GAME GUNTING BATU KERTAS ===")
        print("Keterangan: g = gunting, b = batu, k = kertas")
        
        while True:
            # Input dari pemain menggunakan singkatan
            input_pemain = input("\nPilih (g/b/k) atau ketik 'keluar': ").lower().strip()
            
            if input_pemain == 'keluar':
                print(f"\nGame selesai! Skor akhir kamu: {self.skor}")
                break
                
            if input_pemain not in self.pilihan_dict:
                print("Eits, pilihannya cuma 'g', 'b', 'k', atau 'keluar' ya!")
                continue
                
            # Mengubah input singkatan menjadi nama pilihan lengkap
            pemain = self.pilihan_dict[input_pemain]
                
            # Komputer pilih secara acak
            komputer = random.choice(list(self.pilihan_dict.values()))
            print(f"Komputer Memilih  : {komputer}")
            print(f"Anda Memilih : {pemain}")

            # Cek hasil pertandingan
            if pemain == komputer:
                print("Hasil: Seri! 🤝")
            elif (pemain == 'batu' and komputer == 'gunting') or \
                 (pemain == 'gunting' and komputer == 'kertas') or \
                 (pemain == 'kertas' and komputer == 'batu'):
                print("Hasil: Kamu Menang! 🏆")
                self.skor += 1  # Skor nambah 1 kalau menang
            else:
                print("Hasil: Kamu Kalah! 🗿")
                # Kalau kalah atau seri, skor ga nambah

            print(f"Skor kamu sekarang : {self.skor}")

if __name__ == "__main__":
    game = GameGBK()
    game.mulai()