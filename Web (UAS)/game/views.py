import random
from django.shortcuts import render
from .models import GameHistory


def home(request):
    # Halaman 1: judul + tombol START
    return render(request, 'game/home.html')


def level(request):
    # Halaman 3: banner transisi "LEVEL X", auto lanjut ke /play/
    context = {'level': 1}  # TODO: ambil dari session/model kalau sudah ada sistem level
    return render(request, 'game/level.html', context)


def play(request):
    # Halaman 4: arena KAMU vs CPU
    choices = ['Gunting', 'Batu', 'Kertas']
    player_choice = request.POST.get('choice') if request.method == 'POST' else None
    computer_choice = None
    result = None

    if player_choice:
        computer_choice = random.choice(choices)

        if player_choice == computer_choice:
            result = 'SERI'
        elif (
            (player_choice == 'Gunting' and computer_choice == 'Kertas') or
            (player_choice == 'Batu' and computer_choice == 'Gunting') or
            (player_choice == 'Kertas' and computer_choice == 'Batu')
        ):
            result = 'MENANG'
        else:
            result = 'KALAH'

        GameHistory.objects.create(
            player_choice=player_choice,
            computer_choice=computer_choice,
            result=result
        )

    history = GameHistory.objects.all().order_by('-played_at')[:5]

    context = {
        'player_choice': player_choice,
        'computer_choice': computer_choice,
        'result': result,
        'history': history,
        'hp_player': 10,  # TODO: nyawa belum dihitung, sementara tetap 10 sesuai mockup
        'hp_cpu': 10,
    }
    return render(request, 'game/game.html', context)  # ganti ke 'game/play.html' kalau mau pakai nama lama


def credits(request):
    return render(request, 'game/credits.html')