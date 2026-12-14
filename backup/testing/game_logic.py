import random

pilihan_valid = ["gunting", "batu", "kertas"]


def acak_pilihan_bot():
    return random.choice(pilihan_valid)


def cek_pemenang(player, bot):
    """Mengembalikan hasil pertandingan: 'seri', 'menang', atau 'kalah'."""
    if player == bot:
        return "seri"
    elif (
        (player == "gunting" and bot == "kertas")
        or (player == "batu" and bot == "gunting")
        or (player == "kertas" and bot == "batu")
    ):
        return "menang"
    else:
        return "kalah"
