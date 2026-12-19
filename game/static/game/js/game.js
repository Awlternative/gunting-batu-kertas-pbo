(function () {
    "use strict";

    // ===== A. Blokir drag gambar & klik kanan =====
    document.addEventListener("dragstart", function (e) {
    e.preventDefault();
    });
    document.addEventListener("contextmenu", function (e) {
    if (e.target.closest("#level-input")) return;
    e.preventDefault();
    });
    document.querySelectorAll("img").forEach(function (img) {
    img.draggable = false;
    });

    // ===== Konfigurasi =====
    const MAX_HP        = 10;
    const TRANSITION_MS = 2800;
    const ENTER_MS      = 600;
    const EXIT_MS       = 600;
    const REVEAL_MS     = 1500;
    const BLINK_MS      = 300;
    const PRESS_BLINK_MS = 300;
    const MIN_SHAKE_MS  = 1000;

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
    const BGM = {
        main:    new Audio(AUDIO + "bgm/" + encodeURIComponent("Choose Your Way.ogg")),
        credits: new Audio(AUDIO + "bgm/credits.ogg")
    };
    Object.keys(BGM).forEach(function (k) {
        BGM[k].loop = true;
        BGM[k].volume = 0.5;
        BGM[k].preload = "auto";
    });
    let currentBgm = BGM.main;

    const SFX = {
        win:  new Audio(AUDIO + "sfx/menang.ogg"),
        lose: new Audio(AUDIO + "sfx/kalah.ogg"),
        draw: new Audio(AUDIO + "sfx/seri.ogg")
    };
    Object.keys(SFX).forEach(function (k) { SFX[k].preload = "auto"; });

    function playBgm() {
        if (!currentBgm.paused) return;
        currentBgm.play().then(function () {
            document.removeEventListener("pointerdown", playBgm);
            document.removeEventListener("keydown", playBgm);
            document.removeEventListener("click", playBgm);
        }).catch(function () {});
    }

    function switchBgm(name) {
        const next = BGM[name];
        if (!next || next === currentBgm) return;
        currentBgm.pause();
        currentBgm.currentTime = 0; // reset agar nanti mulai dari awal
        currentBgm = next;
        currentBgm.currentTime = 0;
        currentBgm.play().catch(function () {});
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
    const RESULT_TYPE = { menang: "win", kalah: "lose", seimbang: "draw" };

    // ===== State =====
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

    // ===== Komunikasi ke views.py =====
    let antrian = Promise.resolve();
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

    // ===== Timer sadar pause & sesi =====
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

    // ===== B. Credits (auto-scroll + bisa di-scroll manual) =====
    const CREDITS_SPEED = 60;
    const CREDITS_RESUME_MS = 1800;
    const creditsRoll = document.getElementById("credits-roll");
    const creditsView = document.getElementById("credits-viewport");
    let creditsFrom = "menu";
    let creditsRafId = null;
    let creditsLastTs = 0;
    let creditsPauseUntil = 0;
    let creditsUserDragging = false;

    function pauseCreditsAutoScroll(ms) {
    creditsPauseUntil = performance.now() + (ms || CREDITS_RESUME_MS);
    }

    function stopCreditsLoop() {
    if (creditsRafId !== null) {
        cancelAnimationFrame(creditsRafId);
        creditsRafId = null;
    }
    creditsLastTs = 0;
    }

    function stepCreditsRoll(ts) {
    if (!isCreditsActive()) {
        stopCreditsLoop();
        return;
    }
    if (!creditsLastTs) creditsLastTs = ts;
    const dt = (ts - creditsLastTs) / 1000;
    creditsLastTs = ts;

    const maxScroll = Math.max(0, creditsView.scrollHeight - creditsView.clientHeight);
    if (maxScroll > 0 && !creditsUserDragging && ts >= creditsPauseUntil) {
        creditsView.scrollTop += CREDITS_SPEED * dt;
        if (creditsView.scrollTop >= maxScroll - 1) {
            creditsView.scrollTop = 0;
        }
    }
    creditsRafId = requestAnimationFrame(stepCreditsRoll);
    }

    function startCreditsRoll(resetPos) {
        stopCreditsLoop();
        if (resetPos) {
            const maxScroll = Math.max(0, creditsView.scrollHeight - creditsView.clientHeight);
            creditsView.scrollTop = Math.min(maxScroll, creditsView.clientHeight * 0.9);
        }
        creditsPauseUntil = 0;
        creditsRafId = requestAnimationFrame(stepCreditsRoll);
    }

    function isCreditsActive() {
        return document.getElementById("screen-credits").classList.contains("active");
    }

    function openCredits(source) {
        creditsFrom = source;
        el.pause.classList.remove("active");
        showScreen("credits");
        startCreditsRoll(true);
        switchBgm("credits");
    }
    function closeCredits() {
        stopCreditsLoop();
        switchBgm("main");
        if (creditsFrom === "pause") {
            showScreen("game");
            el.pause.classList.add("active");
        } else {
            showScreen("menu");
        }
    }

    creditsView.addEventListener("wheel", function () { pauseCreditsAutoScroll(); }, { passive: true });
    creditsView.addEventListener("touchstart", function () {
    creditsUserDragging = true;
    pauseCreditsAutoScroll();
    }, { passive: true });
    creditsView.addEventListener("touchend", function () {
    creditsUserDragging = false;
    pauseCreditsAutoScroll();
    }, { passive: true });
    creditsView.addEventListener("pointerdown", function (e) {
    if (e.button === 0) {
        creditsUserDragging = true;
        pauseCreditsAutoScroll();
    }
    });
    document.addEventListener("pointerup", function () {
    if (!creditsUserDragging) return;
    creditsUserDragging = false;
    pauseCreditsAutoScroll();
    });
    creditsView.addEventListener("mouseenter", function () { pauseCreditsAutoScroll(1200); });

    const btnCreditsBack = document.getElementById("btn-credits-back");
    btnCreditsBack.addEventListener("click", function () { pressBlink(btnCreditsBack, closeCredits); });
    creditsRoll.addEventListener("load", function () {
    if (isCreditsActive()) startCreditsRoll(false);
    });
    window.addEventListener("resize", function () {
    if (isCreditsActive()) startCreditsRoll(false);
    });
    const btnCreditsMenu = document.getElementById("btn-credits");
    btnCreditsMenu.addEventListener("click", function (e) {
    e.stopPropagation();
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
    el.levelInput.value = el.levelInput.value.replace(/\D/g, "");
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

    function placeOffscreen() {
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
    window.addEventListener("blur", cancelCharge);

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
    const btnBackMenu = document.getElementById("btn-back-menu");
    const btnBackMenuQuit = document.getElementById("btn-back-menu-quit");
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

    window.GBK = { state: state, showScreen: showScreen, pause: pauseGame, resume: resumeGame };
})();