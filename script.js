(() => {
  'use strict';

  const DEFAULTS = {
    from: 'Cosmo',
    to: '每一位溫暖的朋友',
    poem: '願這一點微光，\n陪你度過溫暖的聖誕。\n謝謝今年的相遇，\n願新的一年大家，\n業績滿滿！成交不斷！'
  };

  const $ = (id) => document.getElementById(id);

  function clean(v) { return String(v || '').replace(/\s+/g, ' ').trim(); }
  function cleanTo(v) {
    const s = clean(v).replace(/^給\s*/, '').trim();
    return s || DEFAULTS.to;
  }
  function cleanMsg(v) {
    const s = String(v || '').replace(/\r\n?/g, '\n').split('\n')
      .map((l) => l.trim()).filter(Boolean).slice(0, 8).join('\n');
    return s || DEFAULTS.poem;
  }
  function clip(s, n) { return Array.from(s).slice(0, n).join(''); }

  const params = new URLSearchParams(location.search);
  const state = { from: '', to: '', poem: '', sign: '' };
  state.from = clip(clean(params.get('from')) || DEFAULTS.from, 16);
  state.to = clip(cleanTo(params.get('to')), 24);
  state.poem = clip(cleanMsg(params.get('msg')), 220);
  state.sign = clip(clean(params.get('sign')) || state.from, 16);

  // 網址有帶卡片參數 = 朋友收到賀卡；否則首頁只顯示「寫信給朋友」一顆按鈕
  let greeting = ['from', 'to', 'msg', 'sign'].some((k) => (params.get(k) || '').trim() !== '');

  function applyMode() {
    document.body.classList.toggle('create-mode', !greeting);
    $('openBtn').textContent = greeting ? '打開祝福卡' : '寫信給朋友';
  }

  function applyState() {
    const name = `${state.from} 送你一張卡`;
    const sub = `給 ${state.to}`;
    $('envTitle').textContent = name;
    $('cardTitle').textContent = name;
    $('envSub').textContent = sub;
    $('cardSub').textContent = sub;
    $('cardTo').textContent = sub;
    $('cardPoem').textContent = state.poem;
    $('cardSign').textContent = `— ${state.sign}`;

    const lines = state.poem.split('\n');
    const maxLen = Math.max(...lines.map((l) => Array.from(l).length));
    const box = $('cardMessage');
    box.classList.toggle('dense', lines.length > 5 || maxLen > 13);
    box.classList.toggle('x-dense', lines.length > 7 || maxLen > 17);

    document.title = `${state.from} 送你一張聖誕祝福卡｜微光聖誕`;
    const desc = document.querySelector('meta[name="description"]');
    if (desc) desc.setAttribute('content', `${state.from} 送你一張聖誕祝福卡。${lines[0]}`);
  }

  /* ---------- 背景飄雪 ---------- */
  function initSnow() {
    const snow = $('snow');
    const frag = document.createDocumentFragment();
    const symbols = ['❄', '✳', '✦', '❅'];
    for (let i = 0; i < 44; i++) {
      const sp = document.createElement('span');
      sp.className = 'flake';
      const isDot = Math.random() < 0.72;
      if (isDot) {
        const size = 2 + Math.random() * 4;
        sp.classList.add('dot');
        sp.style.width = size.toFixed(1) + 'px';
        sp.style.height = size.toFixed(1) + 'px';
        sp.style.borderRadius = '50%';
        sp.style.background = Math.random() < 0.2 ? '#e8c987' : '#f6f1e4';
      } else {
        sp.classList.add('sym');
        sp.textContent = symbols[Math.floor(Math.random() * symbols.length)];
        sp.style.fontSize = (10 + Math.random() * 12).toFixed(1) + 'px';
      }
      sp.style.left = (Math.random() * 100).toFixed(2) + '%';
      sp.style.setProperty('--drift', (Math.random() * 80 - 40).toFixed(0) + 'px');
      sp.style.setProperty('--spin', (Math.random() * 200 - 100).toFixed(0) + 'deg');
      sp.style.animationDuration = (isDot ? 13 + Math.random() * 16 : 17 + Math.random() * 14).toFixed(1) + 's';
      sp.style.animationDelay = (-Math.random() * 26).toFixed(1) + 's';
      sp.style.opacity = (isDot ? 0.18 + Math.random() * 0.32 : 0.12 + Math.random() * 0.2).toFixed(2);
      frag.appendChild(sp);
    }
    snow.appendChild(frag);
  }

  /* ---------- 打開賀卡 ---------- */
  const envelope = $('envelope');
  const envelopeView = $('envelopeView');
  const cardView = $('cardView');
  let opened = false;
  let opening = false;

  $('openBtn').addEventListener('click', () => {
    if (!greeting) { openComposer(); return; }
    if (opened || opening) return;
    opening = true;
    envelope.classList.add('open');
    setTimeout(() => {
      opening = false;
      opened = true;
      envelopeView.hidden = true;
      cardView.hidden = false;
      window.scrollTo(0, 0);
    }, 760);
  });

  function resetToEnvelope() {
    opened = false;
    opening = false;
    cardView.hidden = true;
    envelopeView.hidden = false;
    envelope.classList.remove('open');
    window.scrollTo(0, 0);
  }

  /* ---------- 提示 ---------- */
  let toastTimer = null;
  function toast(text) {
    const el = $('toast');
    el.textContent = text;
    el.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove('show'), 2300);
  }

  /* ---------- 收藏 ---------- */
  let saved = false;
  try { saved = localStorage.getItem('glow-saved') === '1'; } catch (e) { /* 忽略 */ }
  function renderSaved() {
    const btn = $('collectBtn');
    btn.classList.toggle('saved', saved);
    btn.setAttribute('aria-pressed', String(saved));
    btn.textContent = saved ? '已收藏祝福卡 ♥' : '收藏祝福卡';
  }
  $('collectBtn').addEventListener('click', () => {
    saved = !saved;
    try { localStorage.setItem('glow-saved', saved ? '1' : '0'); } catch (e) { /* 忽略 */ }
    renderSaved();
    toast(saved ? '已收藏這張祝福卡 ♥' : '已取消收藏');
  });

  /* ---------- 分享到 LINE ---------- */
  $('shareBtn').addEventListener('click', async () => {
    if (location.protocol === 'file:') {
      toast('部署成網址後，就能分享到 LINE');
      return;
    }
    const url = location.href;
    const text = `${state.from} 送你一張聖誕祝福卡 🎄`;
    try { await navigator.clipboard.writeText(url); } catch (e) { /* 忽略 */ }
    window.open('https://line.me/R/msg/text/?' + encodeURIComponent(text + '\n' + url), '_blank', 'noopener');
    toast('已開啟 LINE 分享');
  });

  /* ---------- 自製賀卡 ---------- */
  const composer = $('composer');

  function openComposer() {
    $('fFrom').value = '';
    $('fFrom').placeholder = state.from === DEFAULTS.from ? '例如：Cosmo' : `例如：${state.from}`;
    $('fTo').value = DEFAULTS.to;
    $('fMsg').value = DEFAULTS.poem;
    $('fSign').value = '';
    $('fSign').placeholder = 'Cosmo';
    composer.hidden = false;
    document.body.classList.add('modal-open');
    setTimeout(() => $('fFrom').focus({ preventScroll: true }), 60);
  }
  function closeComposer() {
    composer.hidden = true;
    document.body.classList.remove('modal-open');
  }

  $('createBtn').addEventListener('click', openComposer);
  $('closeComposer').addEventListener('click', closeComposer);
  $('cancelComposer').addEventListener('click', closeComposer);
  composer.addEventListener('click', (e) => { if (e.target === composer) closeComposer(); });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !composer.hidden) closeComposer();
  });
  $('fFrom').addEventListener('input', () => {
    if (!$('fSign').value.trim()) $('fSign').placeholder = $('fFrom').value.trim() || 'Cosmo';
  });

  $('composerForm').addEventListener('submit', (e) => {
    e.preventDefault();
    const from = clip(clean($('fFrom').value), 16);
    if (!from) { $('fFrom').focus(); return; }
    state.from = from;
    state.to = clip(cleanTo($('fTo').value), 24);
    state.poem = clip(cleanMsg($('fMsg').value), 220);
    state.sign = clip(clean($('fSign').value) || from, 16);

    const qs = new URLSearchParams();
    if (state.from !== DEFAULTS.from) qs.set('from', state.from);
    if (state.to !== DEFAULTS.to) qs.set('to', state.to);
    if (state.poem !== DEFAULTS.poem) qs.set('msg', state.poem);
    if (state.sign !== state.from) qs.set('sign', state.sign);
    const query = qs.toString();
    try {
      history.replaceState(null, '', location.pathname + (query ? '?' + query : ''));
    } catch (err) { /* file:// 可能不允許改網址，忽略 */ }

    greeting = true;
    applyMode();
    applyState();
    closeComposer();
    resetToEnvelope();
    toast('已完成，按「打開祝福卡」看看吧');
  });

  /* ---------- 聖誕音樂盒（Web Audio 合成，無外部音檔） ---------- */
  const Music = (() => {
    const BEAT = 60 / 76;
    const LOOP_SEC = 24 * BEAT;
    const AC = window.AudioContext || window.webkitAudioContext;
    let ctx = null, bus = null, out = null, timer = null, loopStart = null, playing = false;

    // 原創 3/4 拍音樂盒小品（MIDI 音高）
    const MELODY = [
      [0, 76, 1], [1, 79, 1], [2, 76, 1],
      [3, 72, 1.5], [4.5, 74, 0.5], [5, 76, 1],
      [6, 77, 1], [7, 81, 1], [8, 79, 1],
      [9, 76, 2], [11, 74, 1],
      [12, 72, 0.5], [12.5, 74, 0.5], [13, 76, 1], [14, 79, 1],
      [15, 81, 1.5], [16.5, 79, 0.5], [17, 77, 1],
      [18, 74, 1], [19, 76, 1], [20, 77, 1],
      [21, 76, 3]
    ];
    const CHORDS = [
      [48, 52, 55, 60], [45, 48, 52, 57], [41, 45, 48, 53], [43, 48, 52, 55],
      [48, 52, 55, 60], [41, 45, 48, 53], [43, 47, 50, 55], [48, 52, 55, 60]
    ];
    const mtof = (m) => 440 * Math.pow(2, (m - 69) / 12);

    function makeImpulse(c) {
      const rate = c.sampleRate;
      const len = Math.floor(rate * 2.4);
      const buf = c.createBuffer(2, len, rate);
      for (let ch = 0; ch < 2; ch++) {
        const d = buf.getChannelData(ch);
        for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 2.8);
      }
      return buf;
    }

    function init() {
      ctx = new AC();
      bus = ctx.createGain();
      bus.gain.value = 1;
      out = ctx.createGain();
      out.gain.value = 0.0001;
      bus.connect(out);
      out.connect(ctx.destination);
      const conv = ctx.createConvolver();
      conv.buffer = makeImpulse(ctx);
      const wet = ctx.createGain();
      wet.gain.value = 0.24;
      bus.connect(conv);
      conv.connect(wet);
      wet.connect(ctx.destination);
    }

    function bell(freq, when, dur, vol) {
      const partials = [[1, 1], [2, 0.26], [3.01, 0.08]];
      const g = ctx.createGain();
      g.gain.setValueAtTime(0.0001, when);
      g.gain.linearRampToValueAtTime(vol, when + 0.015);
      g.gain.exponentialRampToValueAtTime(0.0001, when + dur);
      g.connect(bus);
      for (const [ratio, amp] of partials) {
        const o = ctx.createOscillator();
        o.type = 'sine';
        o.frequency.value = freq * ratio;
        const pg = ctx.createGain();
        pg.gain.value = amp;
        o.connect(pg);
        pg.connect(g);
        o.start(when);
        o.stop(when + dur + 0.05);
      }
    }

    function scheduleLoop(t0) {
      for (const [beat, midi, beats] of MELODY) {
        const dur = Math.min(2.6, Math.max(1.2, beats * BEAT * 1.6));
        bell(mtof(midi), t0 + beat * BEAT, dur, 0.11);
      }
      CHORDS.forEach((chord, bar) => {
        const barStart = t0 + bar * 3 * BEAT;
        chord.forEach((midi, i) => {
          bell(mtof(midi), barStart + i * BEAT * 0.75, 1.7, i === 0 ? 0.036 : 0.025);
        });
        bell(mtof(chord[chord.length - 1] + 12), barStart + 2.25 * BEAT, 1.6, 0.02);
      });
    }

    function tick() {
      if (!ctx) return;
      const now = ctx.currentTime;
      if (loopStart === null) loopStart = now + 0.12;
      while (loopStart < now + 1.8) {
        scheduleLoop(loopStart);
        loopStart += LOOP_SEC;
      }
    }

    function fade(target, time) {
      const t = ctx.currentTime;
      out.gain.cancelScheduledValues(t);
      out.gain.setTargetAtTime(target, t, time);
    }

    function start() {
      if (!AC) return false;
      if (!ctx) init();
      if (ctx.state === 'suspended') ctx.resume();
      if (playing) return true;
      playing = true;
      if (loopStart === null || loopStart < ctx.currentTime - 0.3) loopStart = ctx.currentTime + 0.12;
      fade(0.58, 0.12);
      tick();
      timer = setInterval(tick, 450);
      return true;
    }

    function stop() {
      if (!playing) return;
      playing = false;
      if (ctx) fade(0, 0.08);
      if (timer) { clearInterval(timer); timer = null; }
    }

    return {
      toggle() { return playing ? (stop(), false) : start(); },
      isPlaying() { return playing; }
    };
  })();

  $('musicBtn').addEventListener('click', () => {
    const before = Music.isPlaying();
    const after = Music.toggle();
    if (after === before) { toast('此瀏覽器不支援音樂播放'); return; }
    $('musicBtn').classList.toggle('playing', after);
    $('musicBtn').setAttribute('aria-pressed', String(after));
    $('musicLabel').textContent = after ? '音樂播放中 · 靜音' : '開啟聖誕音樂';
    toast(after ? '聖誕音樂播放中 ♪' : '已靜音');
  });

  /* ---------- 初始化 ---------- */
  initSnow();
  applyState();
  applyMode();
  renderSaved();
})();
