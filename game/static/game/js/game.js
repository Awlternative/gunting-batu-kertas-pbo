(function () {
    "use strict";

    // ===== Konfigurasi =====
    const MAX_HP        = 10;
    const TRANSITION_MS = 2800;   // samakan dengan durasi pixel-slide di CSS
    const ENTER_MS      = 600;    // tangan masuk  (samakan dengan .hand transition di CSS)
    const EXIT_MS       = 600;    // tangan keluar (samakan dengan .hand transition di CSS)
    const REVEAL_MS     = 1500;   // lama hasil ronde ditampilkan (termasuk kedip masuk & keluar)
    const BLINK_MS      = 300;    // lama kedip hasil (samakan dengan animasi retro-blink di CSS)
    const PRESS_BLINK_MS = 300;   // lama kedip saat tombol pause ditekan (samakan dengan CSS)
    const MIN_SHAKE_MS  = 1000;   // lama mengocok minimal (ketukan cepat tetap mengocok dulu)

    // Gambar tangan. Tahap: idle -> satsitsut (ditahan) -> pilihan (saat dilepas)
    const IMG = document.body.dataset.img;
    const HAND = {
        player: {
            idle:      IMG + "idlePlayer.png",
            satsitsut: IMG + "satsitsutPlayer.png",
            kertas:    IMG + "kertasPlayer.png",
            batu:      IMG + "batuPlayer.png",
            gunting:   IMG + "guntingPlayer.png"
        },
        bot: {
            idle:      IMG + "idleBot.png",
            satsitsut: IMG + "satsitsutBot.png",
            kertas:    IMG + "kertasBot.png",
            batu:      IMG + "batuBot.png",
            gunting:   IMG + "guntingBot.png"
        }
    };
    const RESULT_IMG = {
        win:  IMG + "menang.png",
        lose: IMG + "kalah.png",
        draw: IMG + "seri.png"
    };

    // ===== Audio (BGM & SFX) =====
    const AUDIO = document.body.dataset.audio || IMG.replace(/img\/?$/, "audio/");
    const bgm = new Audio(AUDIO + "bgm/" + encodeURIComponent("Choose Your Way.ogg"));
    bgm.loop = true;
    bgm.autoplay = true;
    bgm.volume = 0.5;

    const SFX = {
        win:  new Audio(AUDIO + "sfx/menang.ogg"),
        lose: new Audio(AUDIO + "sfx/kalah.ogg"),
        draw: new Audio(AUDIO + "sfx/seri.ogg")
    };
    Object.keys(SFX).forEach(function (k) { SFX[k].preload = "auto"; });

    function playBgm() {
        if (!bgm.paused) return;
        bgm.play().then(function () {
            document.removeEventListener("pointerdown", playBgm);
            document.removeEventListener("keydown", playBgm);
            document.removeEventListener("click", playBgm);
        }).catch(function () {});
    }

    function playSfx(type) {
        const sound = SFX[type];
        if (!sound) return;
        sound.pause();
        sound.currentTime = 0;
        sound.play().catch(function () {});
    }

    playBgm();
    window.addEventListener("load", playBgm);

    document.addEventListener("pointerdown", playBgm);
    document.addEventListener("keydown", playBgm);
    document.addEventListener("click", playBgm);

    const KEY_TO_MOVE = { a: "kertas", w: "batu", d: "gunting" };
    const RESULT_TYPE = { menang: "win", kalah: "lose", seimbang: "draw" };  // hasil dari rules.py

    // ===== State =====
    // phase: idle | entering | ready | charging | revealing | leaving
    const state = {
        targetLevel: 0,
        currentLevel: 0,
        playerHp: MAX_HP,
        botHp: MAX_HP,
        playerStreak: 0,
        botStreak: 0,
        phase: "idle",
        holdMove: null,        // pilihan yang sedang ditahan
        holdSource: null,      // "pointer" atau "key:a" / "key:w" / "key:d"
        chargeStart: 0,        // waktu mulai ditahan (untuk hitung minimal mengocok)
        paused: false,
        queue: [],             // callback yang tertunda saat pause
        session: 0,            // naik tiap game baru/keluar, untuk membatalkan timer lama
        stats: { win: 0, lose: 0, draw: 0 }
    };

    // ===== Elemen =====
    const el = {
        hpPlayer:       document.getElementById("hp-player"),
        hpBot:          document.getElementById("hp-bot"),
        levelIndicator: document.getElementById("level-indicator"),
        streakPlayer:   document.getElementById("streak-player"),
        streakBot:      document.getElementById("streak-bot"),
        result:         document.getElementById("round-result"),
        arena:          document.getElementById("arena"),
        handPlayer:     document.getElementById("hand-player"),
        handBot:        document.getElementById("hand-bot"),
        ctrls:          document.querySelectorAll(".ctrl"),
        levelInput:     document.getElementById("level-input"),
        error:          document.getElementById("input-error"),
        pause:          document.getElementById("pause-overlay")
    };

    // ===== Komunikasi ke views.py (game_logic) =====
    let antrian = Promise.resolve();   // request dikirim berurutan agar session tidak bentrok
    function kirim(isi, fn) {
        const session = state.session;
        const form = new FormData();
        form.append("csrfmiddlewaretoken", document.querySelector("[name=csrfmiddlewaretoken]").value);
        Object.keys(isi).forEach(function (nama) { form.append(nama, isi[nama]); });

        antrian = antrian.then(function () {
            return fetch(window.location.href, { method: "POST", body: form });
        }).then(function (response) {
            if (!response.ok) throw new Error("HTTP " + response.status);
            return response.json();
        }).then(function (data) {
            if (session !== state.session) return;            // game sudah di-reset
            const status = data.status_level || {};
            state.currentLevel = data.level ?? state.currentLevel;
            state.playerHp = status.hp_player ?? state.playerHp;
            state.botHp = status.hp_bot ?? state.botHp;
            state.playerStreak = status.streak_player ?? data.streak_player ?? 0;
            state.botStreak = status.streak_bot ?? data.streak_bot ?? 0;
            state.stats = { win: data.total_menang, lose: data.total_kalah, draw: data.total_seimbang };
            if (fn) after(0, function () { fn(data); });
        }).catch(function (error) {
            console.error(error);
            el.error.textContent = "Gagal menghubungi server";
            el.arena.classList.remove("charging");
            clearPressed();
            setHands("idle", "idle");
            state.phase = "ready";
        });
    }

    // ===== Timer yang sadar pause & sesi =====
    function after(ms, fn) {
        const session = state.session;
        setTimeout(function run() {
            if (session !== state.session) return;            // game sudah di-reset
            if (state.paused) { state.queue.push(run); return; }  // tunda sampai lanjut
            fn();
        }, ms);
    }

    function newSession() {
        state.session += 1;
        state.queue = [];
        state.paused = false;
        state.phase = "idle";
        state.holdMove = null;
        state.holdSource = null;
        el.pause.classList.remove("active");
        el.arena.classList.remove("charging");
        clearPressed();
    }

    // ===== Navigasi layar =====
    function showScreen(name) {
        document.querySelectorAll(".screen").forEach(function (s) {
            s.classList.toggle("active", s.dataset.screen === name);
        });
    }
    function isGameActive() {
        return document.getElementById("screen-game").classList.contains("active") && !state.paused;
    }

    // ===== 1. Main Menu -> Input Level =====
    document.getElementById("screen-menu").addEventListener("click", function () {
        playBgm();
        showScreen("input");
        el.levelInput.focus();
    });

    const CREDITS_SPEED = 60;     // kecepatan gulir (piksel per detik)
    const creditsRoll = document.getElementById("credits-roll");
    const creditsView = document.getElementById("credits-viewport");
    let creditsFrom = "menu";

    function startCreditsRoll() {
        if (!creditsRoll.naturalHeight) return;       // gambar belum selesai dimuat
        creditsRoll.classList.remove("playing");
        const gap = creditsView.clientHeight * 0.15;  // jeda sebelum mengulang
        const distance = creditsView.clientHeight + creditsRoll.offsetHeight + gap;
        creditsRoll.style.setProperty("--roll-distance", distance + "px");
        creditsRoll.style.setProperty("--roll-duration", (distance / CREDITS_SPEED) + "s");
        void creditsRoll.offsetWidth;                 // restart animasi dari awal
        creditsRoll.classList.add("playing");
    }
    function isCreditsActive() {
        return document.getElementById("screen-credits").classList.contains("active");
    }

    function openCredits(source) {
        creditsFrom = source;                         // "menu" atau "pause"
        el.pause.classList.remove("active");          // sembunyikan overlay pause (status pause tetap)
        showScreen("credits");
        startCreditsRoll();
    }
    function closeCredits() {
        creditsRoll.classList.remove("playing");
        if (creditsFrom === "pause") {
            showScreen("game");                         // kembali ke menu pause
            el.pause.classList.add("active");
        } else {
            showScreen("menu");
        }
    }
    const btnCreditsBack = document.getElementById("btn-credits-back");
    btnCreditsBack.addEventListener("click", function () { pressBlink(btnCreditsBack, closeCredits); });
    creditsRoll.addEventListener("load", function () {
        if (isCreditsActive()) startCreditsRoll();    // jika gambar baru selesai dimuat saat Credits terbuka
    });
    window.addEventListener("resize", function () {
        if (isCreditsActive()) startCreditsRoll();
    });
    const btnCreditsMenu = document.getElementById("btn-credits");
    btnCreditsMenu.addEventListener("click", function (e) {
        e.stopPropagation();   // jangan ikut memicu pindah ke layar input
        playBgm();
        pressBlink(btnCreditsMenu, function () { openCredits("menu"); });
    });

    // ===== 3. Input Level =====
    function submitLevel() {
        const value = parseInt(el.levelInput.value, 10);
        if (!Number.isInteger(value) || value < 1) {
            el.error.textContent = "Masukkan angka minimal 1";
            return;
        }
        el.error.textContent = "";
        newSession();
        state.targetLevel = value;
        mulaiGame();
    }
    el.levelInput.addEventListener("input", function () {
        el.levelInput.value = el.levelInput.value.replace(/\D/g, "");   // hanya angka
    });
    const btnStart = document.getElementById("btn-start");
    btnStart.addEventListener("click", function () { pressBlink(btnStart, submitLevel); });
    el.levelInput.addEventListener("keydown", function (e) {
        if (e.key === "Enter") submitLevel();
    });

    // ===== 4. Transisi Level =====
    function showTransition(level) {
        const screen = document.getElementById("screen-transition");
        document.getElementById("transition-text").textContent = "LEVEL " + level;

        screen.classList.remove("playing");
        showScreen("transition");
        void screen.offsetWidth;          // paksa animasi mulai ulang
        screen.classList.add("playing");

        after(TRANSITION_MS, function () {
            startLevel(level);
        });
    }

    function mulaiGame() {
        kirim({ konfirmasi_ulang: "ya" });                  // akhiri game lama di session
        kirim({ jumlah: state.targetLevel }, function () {  // mulai dari Level 1
            renderStats();
            showTransition(state.currentLevel);
        });
    }

    function nextLevel() {
        state.phase = "idle";
        kirim({}, function (data) {     // tanpa pilihan: views.py memanggil naik_level()
            if (data.sudah_tamat) {
                renderStats();
                playSfx("win");
                showScreen("win");          // semua level selesai
            } else {
                showTransition(state.currentLevel);
            }
        });
    }

    // ===== 5. Permainan =====
    function renderHp() {
        el.hpPlayer.textContent = state.playerHp;   // angka dinamis di dalam heart
        el.hpBot.textContent = state.botHp;
        if (el.levelIndicator) {
            el.levelIndicator.textContent = "LEVEL " + (state.currentLevel || 1);
        }
        if (el.streakPlayer) {
            el.streakPlayer.textContent = state.playerStreak;
        }
        if (el.streakBot) {
            el.streakBot.textContent = state.botStreak;
        }
    }

    function setHands(playerPose, botPose) {
        el.handPlayer.src = HAND.player[playerPose];
        el.handBot.src = HAND.bot[botPose];
    }

    function showResult(type) {
        el.result.src = RESULT_IMG[type];
        el.result.classList.remove("show", "blink-in", "blink-out");
        void el.result.offsetWidth;                       // restart animasi
        el.result.classList.add("show", "blink-in");      // muncul dengan kedip retro
    }
    function blinkOutResult() {
        el.result.classList.remove("blink-in");
        void el.result.offsetWidth;
        el.result.classList.add("blink-out");             // kedip lalu padam
    }
    function hideResult() {
        el.result.classList.remove("show", "blink-in", "blink-out");
    }

    function renderStats() {
        document.querySelectorAll("[data-stat]").forEach(function (node) {
            node.textContent = state.stats[node.dataset.stat];
        });
    }
    function resetStats() {
        state.stats = { win: 0, lose: 0, draw: 0 };
        state.playerStreak = 0;
        state.botStreak = 0;
        renderStats();
    }

    function clearPressed() {
        el.ctrls.forEach(function (b) { b.classList.remove("pressed"); });
    }

    // --- Animasi tangan masuk / keluar samping layar ---
    function placeOffscreen() {         // taruh di luar layar TANPA animasi
        el.arena.classList.add("instant", "out");
        void el.arena.offsetWidth;
        el.arena.classList.remove("instant");
        void el.arena.offsetWidth;
    }
    function slideIn() {
        state.phase = "entering";
        el.arena.classList.remove("out");
        after(ENTER_MS, function () { state.phase = "ready"; });
    }
    function slideOut(done) {
        state.phase = "leaving";
        el.arena.classList.add("out");
        after(EXIT_MS, done);
    }

    function startLevel(level) {
        state.currentLevel = level || state.currentLevel || 1;
        renderHp();
        hideResult();
        showScreen("game");
        setHands("idle", "idle");
        placeOffscreen();
        slideIn();                        // tangan masuk ke posisi standby
    }

    // --- Tahan tombol = satsitsut berulang; lepas = pilihan dikunci ---
    function startCharge(move, btn, source) {
        if (state.phase !== "ready" || state.paused) return;
        state.phase = "charging";
        state.chargeStart = performance.now();
        state.holdMove = move;
        state.holdSource = source;
        if (btn) btn.classList.add("pressed");
        hideResult();
        setHands("satsitsut", "satsitsut");
        el.arena.classList.add("charging");   // ayunan looping
    }

    function cancelCharge() {            // batal tanpa mempertandingkan (pause / blur)
        state.holdMove = null;
        state.holdSource = null;
        if (state.phase !== "charging") return;
        el.arena.classList.remove("charging");
        clearPressed();
        setHands("idle", "idle");
        state.phase = "ready";
    }

    function releaseCharge() {
        if (state.phase !== "charging") return;
        const playerMove = state.holdMove;      // pilihan terkunci saat dilepas
        state.holdMove = null;
        state.holdSource = null;
        state.phase = "locked";                 // input ditolak, ayunan tetap jalan

        const elapsed = performance.now() - state.chargeStart;
        after(Math.max(0, MIN_SHAKE_MS - elapsed), function () {
            revealRound(playerMove);
        });
    }

    function revealRound(playerMove) {
        kirim({ pilihan_player: playerMove }, function (data) {
            el.arena.classList.remove("charging");
            state.phase = "revealing";

            const resultType = RESULT_TYPE[data.hasil_ronde];
            setHands(playerMove, data.pilihan_bot);   // tampil gunting / batu / kertas
            renderHp();
            showResult(resultType);
            playSfx(resultType);

            after(REVEAL_MS - BLINK_MS, blinkOutResult);   // kedip di akhir sebelum hilang
            after(REVEAL_MS, endRound);
        });
    }

    function endRound() {
        hideResult();
        clearPressed();
        if (state.botHp <= 0) { nextLevel(); return; }                       // menang level
        if (state.playerHp <= 0) {                                           // kalah
            state.phase = "idle";
            renderStats();
            playSfx("lose");
            showScreen("lose");
            return;
        }
        slideOut(function () {
            setHands("idle", "idle");         // ganti gambar saat tangan di luar layar
            slideIn();
        });
    }

    // --- Input mouse / sentuh ---
    el.ctrls.forEach(function (btn) {
        btn.addEventListener("pointerdown", function (e) {
            e.preventDefault();
            startCharge(btn.dataset.move, btn, "pointer");
        });
    });
    document.addEventListener("pointerup", function () {
        if (state.holdSource === "pointer") releaseCharge();
    });
    document.addEventListener("pointercancel", function () {
        if (state.holdSource === "pointer") cancelCharge();
    });

    // --- Input keyboard: A = kertas, W = batu, D = gunting (tahan lalu lepas) ---
    document.addEventListener("keydown", function (e) {
        if (e.key === "Escape") {
            if (isCreditsActive()) closeCredits(); else togglePause();
            return;
        }
        if (!isGameActive() || e.repeat) return;
        const key = e.key.toLowerCase();
        const move = KEY_TO_MOVE[key];
        if (!move) return;
        const btn = document.querySelector('.ctrl[data-move="' + move + '"]');
        startCharge(move, btn, "key:" + key);
    });
    document.addEventListener("keyup", function (e) {
        if (state.holdSource === "key:" + e.key.toLowerCase()) releaseCharge();
    });
    window.addEventListener("blur", cancelCharge);   // jendela tidak aktif: batalkan tahanan

    // ===== Pause (ESC) =====
    function pauseGame() {
        if (state.paused) return;
        cancelCharge();
        state.paused = true;
        el.pause.classList.add("active");
    }
    function resumeGame() {
        if (!state.paused) return;
        state.paused = false;
        el.pause.classList.remove("active");
        const q = state.queue;
        state.queue = [];
        q.forEach(function (fn) { fn(); });   // lanjutkan timer yang tertunda
    }
    function togglePause() {
        if (state.paused) { resumeGame(); return; }
        if (document.getElementById("screen-game").classList.contains("active")) pauseGame();
    }

    // Feedback tombol: kedip dulu, baru aksinya jalan (setTimeout biasa agar tetap jalan saat pause)
    function pressBlink(btn, action) {
        if (btn.dataset.busy) return;          // cegah klik ganda saat kedip
        btn.dataset.busy = "1";
        btn.classList.add("blink-press");
        setTimeout(function () {
            btn.classList.remove("blink-press");
            delete btn.dataset.busy;
            action();
        }, PRESS_BLINK_MS);
    }

    const btnResume = document.getElementById("btn-resume");
    const btnCreditsPause = document.getElementById("btn-credits-pause");
    const btnQuit = document.getElementById("btn-quit");

    btnResume.addEventListener("click", function () {
        pressBlink(btnResume, resumeGame);
    });
    btnCreditsPause.addEventListener("click", function () {
        pressBlink(btnCreditsPause, function () { openCredits("pause"); });
    });
    btnQuit.addEventListener("click", function () {
        pressBlink(btnQuit, function () {
            newSession();
            kirim({ pilihan_player: "keluar" }, function () {
                renderStats();
                showScreen("quit");
            });
        });
    });

    // ===== Tombol layar akhir =====
    function backToMenu() {
        newSession();
        state.currentLevel = 0;
        state.targetLevel = 0;
        el.levelInput.value = "";
        resetStats();
        showScreen("menu");
    }
    const btnBackMenu = document.getElementById("btn-back-menu");            // layar menang
    const btnBackMenuQuit = document.getElementById("btn-back-menu-quit");   // layar tidak ada hasil
    btnBackMenu.addEventListener("click", function () { pressBlink(btnBackMenu, backToMenu); });
    btnBackMenuQuit.addEventListener("click", function () { pressBlink(btnBackMenuQuit, backToMenu); });

    const btnBackInput = document.getElementById("btn-back-input");
    const btnBackGame = document.getElementById("btn-back-game");
    btnBackInput.addEventListener("click", function () { pressBlink(btnBackInput, backToMenu); });
    btnBackGame.addEventListener("click", togglePause);

    // Layar KALAH: ulang game dari Level 1 (target level tetap sama)
    const btnRetry = document.getElementById("btn-retry");
    btnRetry.addEventListener("click", function () {
        pressBlink(btnRetry, function () {
            newSession();
            mulaiGame();
        });
    });

    // ===== Layar menang/kalah/keluar: card dibuat sebesar mungkin sesuai rasio gambar =====
    function fitResultCards() {
        document.querySelectorAll(".result-card").forEach(function (card) {
            const img = card.querySelector(".result-art");
            if (!img.naturalWidth) return;
            const ratio = img.naturalWidth / img.naturalHeight;
            card.style.width = Math.min(window.innerWidth, window.innerHeight * ratio) + "px";
        });
    }
    document.querySelectorAll(".result-art").forEach(function (img) {
        img.addEventListener("load", fitResultCards);
    });
    window.addEventListener("resize", fitResultCards);
    fitResultCards();

    // ===== API untuk tahap berikutnya =====
    window.GBK = { state: state, showScreen: showScreen, pause: pauseGame, resume: resumeGame };
})();