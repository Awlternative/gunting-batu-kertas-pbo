import random
from django.http import JsonResponse
from django.shortcuts import render
from .game_logic.leveling import Leveling
from .game_logic.rules import game, pilihan
from .game_logic.scoreboard import Scoreboard



def mulai_permainan(request):
    leveling = Leveling()
    scoreboard = Scoreboard()

    leveling.level = request.session.get("level", leveling.level)
    leveling.maks_level = request.session.get("maks_level", leveling.maks_level)
    scoreboard.menang_level = request.session.get("menang_level", scoreboard.menang_level)
    scoreboard.seimbang_level = request.session.get("seimbang_level", scoreboard.seimbang_level)
    scoreboard.kalah_level = request.session.get("kalah_level", scoreboard.kalah_level)
    scoreboard.total_menang = request.session.get("total_menang", scoreboard.total_menang)
    scoreboard.total_seimbang = request.session.get("total_seimbang", scoreboard.total_seimbang)
    scoreboard.total_kalah = request.session.get("total_kalah", scoreboard.total_kalah)
    status_level = request.session.get("status_level", leveling.buat_status_level())
    nomor_ronde = request.session.get("nomor_ronde", 0)

    # Pengganti input(): nilai dibaca dari form
    jumlah = request.POST.get("jumlah", "")
    pilihan_player = request.POST.get("pilihan_player", "").lower().strip()
    konfirmasi_ulang = request.POST.get("konfirmasi_ulang", "").lower().strip()
    pilihan_bot = random.choice(pilihan)
    hasil_ronde = game(pilihan_player, pilihan_bot, nomor_ronde)
    total_damage = 0

    if leveling.maks_level == 0:
        # Awal permainan / main lagi
        leveling.atur_jumlah_level(jumlah)
        leveling.reset_level()
        scoreboard.reset_semua()
        status_level = leveling.buat_status_level()
        nomor_ronde = 0
    elif konfirmasi_ulang != "":
        leveling.maks_level = 0
    elif pilihan_player == "keluar":
        leveling.maks_level = 0
    elif status_level["hp_bot"] <= 0 and pilihan_player == "" and request.method == "POST":
        leveling.naik_level()
        status_level = leveling.buat_status_level()
        scoreboard.reset_level()
        nomor_ronde = 0
    elif (
        pilihan_player == ""
        or leveling.sudah_tamat()
        or status_level["hp_player"] <= 0
        or status_level["hp_bot"] <= 0
    ):
        pilihan_player = ""
    elif hasil_ronde == "menang":
        nomor_ronde += 1
        scoreboard.catat_hasil(hasil_ronde)
        total_damage = leveling.hitung_damage(
            status_level["atk_player"], status_level["streak_player"]
        )
        status_level["streak_player"] += 1
        status_level["streak_bot"] = 0
        status_level["hp_bot"] = max(0, status_level["hp_bot"] - total_damage)
    elif hasil_ronde == "kalah":
        nomor_ronde += 1
        scoreboard.catat_hasil(hasil_ronde)
        total_damage = leveling.hitung_damage(
            status_level["atk_bot"], status_level["streak_bot"]
        )
        status_level["streak_bot"] += 1
        status_level["streak_player"] = 0
        status_level["hp_player"] = max(0, status_level["hp_player"] - total_damage)
    else:
        nomor_ronde += 1
        scoreboard.catat_hasil(hasil_ronde)

    request.session["level"] = leveling.level
    request.session["maks_level"] = leveling.maks_level
    request.session["menang_level"] = scoreboard.menang_level
    request.session["seimbang_level"] = scoreboard.seimbang_level
    request.session["kalah_level"] = scoreboard.kalah_level
    request.session["total_menang"] = scoreboard.total_menang
    request.session["total_seimbang"] = scoreboard.total_seimbang
    request.session["total_kalah"] = scoreboard.total_kalah
    request.session["status_level"] = status_level
    request.session["nomor_ronde"] = nomor_ronde

    if request.method == "POST":
        # Dipanggil JavaScript: kirim hasil dari game_logic
        return JsonResponse({
            "level": leveling.level,
            "sudah_tamat": leveling.sudah_tamat(),
            "status_level": status_level,
            "pilihan_bot": pilihan_bot,
            "hasil_ronde": hasil_ronde,
            "total_menang": scoreboard.total_menang,
            "total_seimbang": scoreboard.total_seimbang,
            "total_kalah": scoreboard.total_kalah,
        })
    else:
        return render(
            request,
            "game.html",
            {
                "leveling": leveling,
                "scoreboard": scoreboard,
                "status_level": status_level,
                "nomor_ronde": nomor_ronde,
                "jumlah": jumlah,
                "pilihan_player": pilihan_player,
                "pilihan_bot": pilihan_bot,
                "hasil_ronde": hasil_ronde,
                "total_damage": total_damage,
                "konfirmasi_ulang": konfirmasi_ulang,
            },
        )