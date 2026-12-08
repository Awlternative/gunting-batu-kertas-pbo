import random

PILIHAN_VALID = {
    'g': 'gunting',
    'b': 'batu',
    'k': 'kertas'
}

def pilihan_bot():
    return random.choice(list(PILIHAN_VALID.values()))

def cek_pemenang(player, bot):

    while True:
        if player == bot:
            return "seri"
        
        elif 
            (player == 'batu' and bot == 'gunting') or
            (player == 'gunting' and bot == 'kertas') or
            (player == 'kertas' and bot == 'batu')
            return "menang"

        else:
            return "kalah"
