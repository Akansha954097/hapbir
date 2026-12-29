/**
 * Birthday Celebration & Romantic Memories Interactive JS
 */

// ==========================================
// 1. Floating Hearts Canvas Background
// ==========================================
(function initFloatingHearts() {
    const canvas = document.getElementById('hearts-canvas');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');

    let width = canvas.width = window.innerWidth;
    let height = canvas.height = window.innerHeight;

    window.addEventListener('resize', () => {
        width = canvas.width = window.innerWidth;
        height = canvas.height = window.innerHeight;
    });

    const hearts = [];
    const heartColors = [
        'rgba(244, 63, 94, ',
        'rgba(236, 72, 153, ',
        'rgba(219, 39, 119, ',
        'rgba(248, 113, 113, '
    ];

    class FloatingHeart {
        constructor() {
            this.reset();
        }

        reset() {
            this.x = Math.random() * width;
            this.y = height + 20 + Math.random() * 50;
            this.size = 10 + Math.random() * 16;
            this.speed = 0.6 + Math.random() * 1.4;
            this.opacity = 0.2 + Math.random() * 0.5;
            this.color = heartColors[Math.floor(Math.random() * heartColors.length)];
            this.sway = Math.random() * 2 - 1;
            this.swaySpeed = 0.02 + Math.random() * 0.03;
            this.angle = 0;
        }

        update() {
            this.y -= this.speed;
            this.angle += this.swaySpeed;
            this.x += Math.sin(this.angle) * this.sway;

            if (this.y < -30) {
                this.reset();
            }
        }

        draw() {
            ctx.save();
            ctx.translate(this.x, this.y);
            ctx.beginPath();
            ctx.fillStyle = this.color + this.opacity + ')';

            const d = this.size;
            ctx.moveTo(0, 0);
            ctx.bezierCurveTo(-d / 2, -d / 2, -d, d / 3, 0, d);
            ctx.bezierCurveTo(d, d / 3, d / 2, -d / 2, 0, 0);
            ctx.fill();
            ctx.restore();
        }
    }

    for (let i = 0; i < 28; i++) {
        hearts.push(new FloatingHeart());
    }

    function animate() {
        ctx.clearRect(0, 0, width, height);
        hearts.forEach(h => {
            h.update();
            h.draw();
        });
        requestAnimationFrame(animate);
    }

    animate();
})();

// ==========================================
// 2. Confetti Blast Effect
// ==========================================
function triggerConfettiCannon() {
    if (typeof confetti !== 'function') return;

    // School-pride style double blast
    const count = 200;
    const defaults = {
        origin: { y: 0.7 },
        colors: ['#e83e8c', '#ff69b4', '#ffd700', '#ff1493', '#7b1fa2']
    };

    function fire(particleRatio, opts) {
        confetti(Object.assign({}, defaults, opts, {
            particleCount: Math.floor(count * particleRatio)
        }));
    }

    fire(0.25, {
        spread: 26,
        startVelocity: 55,
    });
    fire(0.2, {
        spread: 60,
    });
    fire(0.35, {
        spread: 100,
        decay: 0.91,
        scalar: 0.8
    });
    fire(0.1, {
        spread: 120,
        startVelocity: 25,
        decay: 0.92,
        scalar: 1.2
    });
    fire(0.1, {
        spread: 120,
        startVelocity: 45,
    });
}

// ==========================================
// 3. Cake Candle Blowing Action
// ==========================================
let candleBlown = false;

function blowCandle() {
    if (candleBlown) {
        // Re-ignite if clicked again for fun!
        const flame = document.getElementById('candleFlame');
        const smoke = document.getElementById('candleSmoke');
        const hint = document.getElementById('cakeHint');
        const wish = document.getElementById('wishMessage');

        if (flame) flame.classList.remove('blown-out');
        if (smoke) smoke.classList.remove('puff');
        if (hint) hint.innerHTML = '<i class="fa-solid fa-wand-magic-sparkles text-warning me-2"></i> Click the candle flame to blow it out & make a wish! 🕯️';
        if (wish) wish.classList.add('d-none');
        candleBlown = false;
        return;
    }

    const flame = document.getElementById('candleFlame');
    const smoke = document.getElementById('candleSmoke');
    const hint = document.getElementById('cakeHint');
    const wish = document.getElementById('wishMessage');

    if (flame) flame.classList.add('blown-out');
    if (smoke) smoke.classList.add('puff');
    if (hint) hint.innerHTML = '✨ <strong>Candle Blown Out! Make a Wish!</strong> ✨ (Click cake to light again)';
    if (wish) wish.classList.remove('d-none');

    candleBlown = true;

    // Trigger celebratory confetti burst!
    triggerConfettiCannon();
    setTimeout(triggerConfettiCannon, 800);
}

// ==========================================
// 4. Romantic Web Audio Music Box
// ==========================================
class RomanticMusicBox {
    constructor() {
        this.isPlaying = false;
        this.audioCtx = null;
        this.timeoutId = null;
    }

    init() {
        const AudioContext = window.AudioContext || window.webkitAudioContext;
        this.audioCtx = new AudioContext();
    }

    playTone(freq, start, duration) {
        if (!this.audioCtx) return;
        const osc = this.audioCtx.createOscillator();
        const gain = this.audioCtx.createGain();

        // Warm music box bell timbre
        osc.type = 'sine';
        osc.frequency.setValueAtTime(freq, start);

        gain.gain.setValueAtTime(0.0001, start);
        gain.gain.exponentialRampToValueAtTime(0.18, start + 0.05);
        gain.gain.exponentialRampToValueAtTime(0.0001, start + duration);

        osc.connect(gain);
        gain.connect(this.audioCtx.destination);

        osc.start(start);
        osc.stop(start + duration);
    }

    startMelody() {
        if (!this.audioCtx) this.init();
        if (this.audioCtx.state === 'suspended') {
            this.audioCtx.resume();
        }
        this.isPlaying = true;
        this.scheduleNotes();
    }

    scheduleNotes() {
        if (!this.isPlaying) return;

        // Soft, romantic birthday music-box melody notes (frequencies in Hz)
        const melody = [
            { f: 261.63, d: 0.4 }, // C4
            { f: 261.63, d: 0.4 }, // C4
            { f: 293.66, d: 0.8 }, // D4
            { f: 261.63, d: 0.8 }, // C4
            { f: 349.23, d: 0.8 }, // F4
            { f: 329.63, d: 1.4 }, // E4

            { f: 261.63, d: 0.4 }, // C4
            { f: 261.63, d: 0.4 }, // C4
            { f: 293.66, d: 0.8 }, // D4
            { f: 261.63, d: 0.8 }, // C4
            { f: 392.00, d: 0.8 }, // G4
            { f: 349.23, d: 1.4 }, // F4

            { f: 261.63, d: 0.4 }, // C4
            { f: 261.63, d: 0.4 }, // C4
            { f: 523.25, d: 0.8 }, // C5
            { f: 440.00, d: 0.8 }, // A4
            { f: 349.23, d: 0.8 }, // F4
            { f: 329.63, d: 0.8 }, // E4
            { f: 293.66, d: 1.4 }, // D4

            { f: 466.16, d: 0.4 }, // Bb4
            { f: 466.16, d: 0.4 }, // Bb4
            { f: 440.00, d: 0.8 }, // A4
            { f: 349.23, d: 0.8 }, // F4
            { f: 392.00, d: 0.8 }, // G4
            { f: 349.23, d: 2.0 }, // F4
        ];

        let now = this.audioCtx.currentTime + 0.1;
        let totalDuration = 0;

        melody.forEach(note => {
            this.playTone(note.f, now + totalDuration, note.d);
            totalDuration += note.d * 0.9;
        });

        // Loop the melody gently
        this.timeoutId = setTimeout(() => {
            if (this.isPlaying) {
                this.scheduleNotes();
            }
        }, totalDuration * 1000 + 1500);
    }

    stop() {
        this.isPlaying = false;
        if (this.timeoutId) clearTimeout(this.timeoutId);
    }
}

const musicBox = new RomanticMusicBox();

// ==========================================
// 5. Multi-Track Romantic Music Player
// ==========================================
let currentPlayingType = null;

const SONGS = {
    'panditji': {
        title: 'Happy Birthday Pandit Ji 🎂',
        localSrc: '/static/celebration/audio/happy_birthday_pandit_ji.mp3',
        ytEmbed: 'https://www.youtube.com/embed/JvwKw8a-Gjw?autoplay=1&enablejsapi=1'
    },
    'agartum': {
        title: 'Agar Tum Saath Ho 💖',
        localSrc: '/static/celebration/audio/agar_tum_saath_ho.mp3',
        ytEmbed: 'https://www.youtube.com/embed/xRb8hxwN5zc?autoplay=1&enablejsapi=1'
    }
};

function saveMusicState(t) {
    try {
        if (!currentPlayingType) return;
        sessionStorage.setItem('bgMusic', JSON.stringify({ type: currentPlayingType, t: t || 0 }));
    } catch (e) {}
}

// When autoplay is blocked after a page change, resume on the first click/tap/key press
function resumeOnFirstGesture(type, resumeAt) {
    const go = () => {
        ['click', 'keydown', 'touchstart'].forEach(ev => document.removeEventListener(ev, go, true));
        if (currentPlayingType === type || currentPlayingType === null) playSelectedSong(type, { resumeAt });
    };
    ['click', 'keydown', 'touchstart'].forEach(ev => document.addEventListener(ev, go, true));
}

function playSelectedSong(type, opts) {
    opts = opts || {};
    stopAllMusic(true);
    currentPlayingType = type;
    saveMusicState(opts.resumeAt || 0);

    const titleEl = document.getElementById('currentSongTitle');
    const menuBtn = document.getElementById('musicMenuBtn');
    const localPlayer = document.getElementById('localAudioPlayer');
    const floatingBox = document.getElementById('floatingMusicBox');
    const miniTitle = document.getElementById('miniPlayerTitle');
    const miniContent = document.getElementById('miniPlayerContent');

    if (type === 'musicbox') {
        musicBox.startMelody();
        if (titleEl) titleEl.innerHTML = 'Playing: Music Box ✨';
        if (menuBtn) menuBtn.classList.add('btn-playing');
        if (miniTitle) miniTitle.innerText = 'Romantic Music Box ✨';
        if (miniContent) {
            miniContent.innerHTML = '<div class="p-3 text-center text-muted"><div class="heart-pulse fs-3 mb-1">🎶</div><div>Playing soft romantic chime melody...</div></div>';
        }
        if (floatingBox) floatingBox.classList.remove('d-none');
        return;
    }

    const song = SONGS[type];
    if (!song) return;

    if (titleEl) titleEl.innerHTML = `Playing: ${song.title} 🎶`;
    if (menuBtn) menuBtn.classList.add('btn-playing');
    if (miniTitle) miniTitle.innerText = song.title;

    // 1) If a real mp3 is placed in static/celebration/audio/, it plays as pure background music.
    // 2) Otherwise the YouTube song plays through the embedded player on this same screen (no redirect).
    if (floatingBox) floatingBox.classList.remove('d-none');
    const vid = song.ytEmbed.split('/embed/')[1].split('?')[0];

    const useYouTube = () => {
        if (currentPlayingType !== type) return;
        if (miniContent) miniContent.innerHTML = '<div id="ytPlayerHolder"></div>';
        loadYouTubeAPI(() => {
            if (currentPlayingType !== type) return;
            window.ytPlayer = new YT.Player('ytPlayerHolder', {
                width: '100%', height: '175', videoId: vid,
                playerVars: { autoplay: 1, start: Math.floor(opts.resumeAt || 0), loop: 1, playlist: vid, playsinline: 1, rel: 0, origin: location.origin },
                events: {
                    onReady: (e) => {
                        e.target.playVideo();
                        clearInterval(window.ytSaveTimer);
                        window.ytSaveTimer = setInterval(() => {
                            try { if (currentPlayingType === type) saveMusicState(e.target.getCurrentTime()); } catch (err) {}
                        }, 1000);
                    },
                    onError: () => {
                        if (miniContent) miniContent.innerHTML = `
                            <div class="p-3 text-center small">
                                <div class="fw-bold text-danger mb-1">Ye video embed nahi ho sakta 😕</div>
                                Static audio folder me mp3 daalo ya dusra YouTube link do.<br>
                                <a href="https://www.youtube.com/watch?v=${vid}" target="_blank" rel="noopener">YouTube par kholo</a>
                            </div>`;
                    }
                }
            });
        });
    };

    if (localPlayer) {
        const tryLocal = (src) => {
            localPlayer.src = src;
            if (opts.resumeAt) {
                localPlayer.addEventListener('loadedmetadata', () => {
                    try { localPlayer.currentTime = opts.resumeAt; } catch (e) {}
                }, { once: true });
            }
            const p = localPlayer.play();
            return p !== undefined ? p : Promise.reject();
        };
        const blocked = (err) => err && err.name === 'NotAllowedError';
        const pp = tryLocal(song.localSrc).catch((err) => {
            if (blocked(err)) throw err;
            return tryLocal(song.localSrc.replace(/\.mp3$/, '.mp4'));
        });
        pp.then(() => {
            if (miniContent) miniContent.innerHTML = '<div class="p-3 text-center"><div class="heart-pulse fs-3 mb-1">🎶</div><div class="fw-bold text-danger"><i class="fa-solid fa-volume-high me-1"></i> Playing in background</div></div>';
        }).catch((err) => {
            if (blocked(err)) {
                // Browser blocked autoplay on the new page: continue at first click/tap
                if (miniContent) miniContent.innerHTML = '<div class="p-3 text-center small text-muted">🎶 Music continue karne ke liye kahin bhi ek baar click karo</div>';
                resumeOnFirstGesture(type, opts.resumeAt || 0);
            } else {
                useYouTube();
            }
        });
    } else { useYouTube(); }
}

// Keep the current position saved so music continues across pages
(function () {
    const lp = document.getElementById('localAudioPlayer');
    if (lp) lp.addEventListener('timeupdate', () => { if (currentPlayingType && lp.src) saveMusicState(lp.currentTime); });
    window.addEventListener('pagehide', () => {
        const l = document.getElementById('localAudioPlayer');
        if (currentPlayingType) {
            if (l && l.src) saveMusicState(l.currentTime);
            else { try { if (window.ytPlayer && window.ytPlayer.getCurrentTime) saveMusicState(window.ytPlayer.getCurrentTime()); } catch (e) {} }
        }
    });
    document.addEventListener('DOMContentLoaded', () => {
        let st = null;
        try { st = JSON.parse(sessionStorage.getItem('bgMusic') || 'null'); } catch (e) {}
        if (!st || !st.type) return;
        playSelectedSong(st.type, { resumeAt: st.t || 0 });
        if (st.type === 'musicbox') resumeOnFirstGestureMusicBox();
    });
    function resumeOnFirstGestureMusicBox() {
        const go = () => {
            ['click', 'keydown', 'touchstart'].forEach(ev => document.removeEventListener(ev, go, true));
            if (musicBox.audioCtx && musicBox.audioCtx.state === 'suspended') musicBox.audioCtx.resume();
        };
        ['click', 'keydown', 'touchstart'].forEach(ev => document.addEventListener(ev, go, true));
    }
})();

let ytApiLoading = false, ytApiCallbacks = [];
function loadYouTubeAPI(cb) {
    if (window.YT && window.YT.Player) { cb(); return; }
    ytApiCallbacks.push(cb);
    if (ytApiLoading) return;
    ytApiLoading = true;
    window.onYouTubeIframeAPIReady = () => { ytApiCallbacks.splice(0).forEach(f => f()); };
    const tag = document.createElement('script');
    tag.src = 'https://www.youtube.com/iframe_api';
    document.head.appendChild(tag);
}

function toggleMiniPlayerMinimize() {
    const box = document.getElementById('floatingMusicBox');
    const content = document.getElementById('miniPlayerContent');
    const icon = document.getElementById('minimizeIcon');
    if (!box || !content) return;

    if (content.style.display === 'none') {
        content.style.display = 'block';
        if (icon) icon.className = 'fa-solid fa-minus';
    } else {
        content.style.display = 'none';
        if (icon) icon.className = 'fa-solid fa-plus';
    }
}

function stopAllMusic(keepState) {
    if (!keepState) { try { sessionStorage.removeItem('bgMusic'); } catch (e) {} }
    musicBox.stop();
    clearInterval(window.ytSaveTimer);
    try { if (window.ytPlayer && window.ytPlayer.destroy) window.ytPlayer.destroy(); } catch (e) {}
    window.ytPlayer = null;


    const localPlayer = document.getElementById('localAudioPlayer');
    if (localPlayer) {
        localPlayer.pause();
        localPlayer.currentTime = 0;
        localPlayer.src = '';
    }

    const floatingBox = document.getElementById('floatingMusicBox');
    const miniContent = document.getElementById('miniPlayerContent');
    if (miniContent) miniContent.innerHTML = '';
    if (floatingBox) floatingBox.classList.add('d-none');

    const titleEl = document.getElementById('currentSongTitle');
    const menuBtn = document.getElementById('musicMenuBtn');
    if (titleEl) titleEl.innerHTML = 'Music: Choose Song 🎵';
    if (menuBtn) menuBtn.classList.remove('btn-playing');
    currentPlayingType = null;
}