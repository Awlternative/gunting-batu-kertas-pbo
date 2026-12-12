pilihan = ["gunting", "batu", "kertas"]


def game(player, bot, ronde):
    player = player.strip().lower()
    bot = bot.strip().lower()

    if player not in pilihan:
        return "Invalid"
    elif player == bot:
        return "seimbang"
    elif (
        (player == "gunting" and bot == "kertas")
        or (player == "kertas" and bot == "batu")
        or (player == "batu" and bot == "gunting")
    ):
        return "menang"
    else:
        return "kalah"