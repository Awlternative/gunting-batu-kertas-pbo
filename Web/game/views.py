import random
from django.shortcuts import render
from .models import GameHistory

def home(request):
    return render(request, 'game/home.html')

def play(request):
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
    }
    return render(request, 'game/play.html', context)

def credits(request):
    return render(request, 'game/credits.html')