
# Mengimpor fungsi dan class dari dua file berbeda
from backup.testing.game_logic import acak_pilihan_bot, cek_pemenang, pilihan_valid
from leveling import SistemLevel

player_stats = SistemLevel()

print("=== Game Gunting, Batu, Kertas ===")
print("Ketik 'status' untuk cek level, atau 'keluar' untuk berhenti.\n")

while True:
    player = input("Pilih (gunting / batu / kertas): ").lower().strip()

    if player == "keluar":
        print("Terima kasih sudah bermain!")
        player_stats.tampilkan_status()
        break

    if player == "status":
        player_stats.tampilkan_status()
        print()
        continue

    if player not in pilihan_valid:
        print("Pilihan tidak valid! Silakan ketik gunting, batu, atau kertas.\n")
        continue

    # Memanggil logika bot & pemenang dari game_logic.py
    bot = acak_pilihan_bot()
    print(f"Bot memilih: {bot}")

    hasil = cek_pemenang(player, bot)

    # Menghubungkan hasil dari game_logic ke sistem leveling
    if hasil == "seri":
        print("Hasil: SERI!")
        player_stats.tambah_xp(10)
    elif hasil == "menang":
        print("Hasil: KAMU MENANG!")
        player_stats.tambah_xp(50)
    else:
        print("Hasil: BOT MENANG!")
        player_stats.tambah_xp(5)

    print()
