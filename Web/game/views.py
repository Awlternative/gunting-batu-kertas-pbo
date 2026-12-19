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

  player_level = request.session.get('player_level', 1)
  player_streak = request.session.get('player_streak', 0)
  bot_level = request.session.get('bot_level', 1)
  bot_streak = request.session.get('bot_streak', 0)

  if player_choice:
    computer_choice = random.choice(choices)

    if player_choice == computer_choice:
      result = 'SERI'
    elif (
        (player_choice == 'Gunting' and computer_choice == 'Kertas')
        or (player_choice == 'Batu' and computer_choice == 'Gunting')
        or (player_choice == 'Kertas' and computer_choice == 'Batu')
    ):
      result = 'MENANG'
      player_streak += 1
      bot_streak = 0
      player_level += 1
    else:
      result = 'KALAH'
      bot_streak += 1
      player_streak = 0
      bot_level += 1

    request.session['player_level'] = player_level
    request.session['player_streak'] = player_streak
    request.session['bot_level'] = bot_level
    request.session['bot_streak'] = bot_streak

    GameHistory.objects.create(
        player_choice=player_choice,
        computer_choice=computer_choice,
        result=result,
    )

  history = GameHistory.objects.all().order_by('-played_at')[:5]

  context = {
      'player_choice': player_choice,
      'computer_choice': computer_choice,
      'result': result,
      'history': history,
      'player_level': player_level,
      'player_streak': player_streak,
      'bot_level': bot_level,
      'bot_streak': bot_streak,
  }
  return render(request, 'game/play.html', context)


def credits(request):
  return render(request, 'game/credits.html')