/* Voice coach with the moving Ovelia orb (pre-MVP v3 prototype).
   Lives outside the template runtime: its own full-screen layer on <body>, so re-renders never reset the animation.
   Flow: microphone → end of speech by volume → /api/voice/turn (Whisper → the normal chat pipeline with safety gates
   and sources) → each sentence → /api/voice/speak (Kokoro voice) → played one after another.
   The audio is used once and never stored. Fictional personas only. */
(function () {
  var SILENCE_MS = 800, MIN_SPEECH_MS = 250, BARGE_MS = 300, MAX_TURN_MS = 30000;
  var COLORS = { green: [36, 91, 72], mint: [104, 170, 140], rose: [232, 166, 160] };

  function el(tag, css, text) { var e = document.createElement(tag); if (css) e.style.cssText = css; if (text) e.textContent = text; return e; }
  function rgba(c, a) { return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a + ')'; }
  function mix(a, b, t) { return [0, 1, 2].map(function (i) { return Math.round(a[i] + (b[i] - a[i]) * t); }); }

  // ---------- the orb ----------
  function Orb(canvas) {
    this.c = canvas; this.ctx = canvas.getContext('2d'); this.state = 'idle'; this.level = 0; this.t0 = performance.now(); this.swirl = 0;
  }
  Orb.prototype.draw = function (now) {
    var c = this.c, ctx = this.ctx, dpr = window.devicePixelRatio || 1, w = c.clientWidth, h = c.clientHeight;
    if (c.width !== w * dpr) { c.width = w * dpr; c.height = h * dpr; }
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, w, h);
    var t = (now - this.t0) / 1000, cx = w / 2, cy = h / 2, R = Math.min(w, h) * 0.27, s = this.state, lv = this.level;
    var breathe = s === 'idle' || s === 'paused' ? Math.sin(t * Math.PI / 2) * 0.04 : 0;   // 4 s in and out
    var pulse = s === 'speaking' ? lv * 0.22 : s === 'listening' ? lv * 0.10 : 0;
    var r = R * (1 + breathe + pulse);
    this.swirl += (s === 'thinking' ? 0.035 : 0.004);
    // soft glow
    var g = ctx.createRadialGradient(cx, cy, r * 0.6, cx, cy, r * 1.9);
    g.addColorStop(0, rgba(COLORS.rose, 0.28)); g.addColorStop(1, rgba(COLORS.rose, 0));
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, r * 1.9, 0, Math.PI * 2); ctx.fill();
    // body: green blending into rose, the blend point turns slowly (fast while thinking)
    var a = this.swirl, gx = cx + Math.cos(a) * r * 0.7, gy = cy + Math.sin(a) * r * 0.7;
    var body = ctx.createLinearGradient(gx, gy, cx - (gx - cx), cy - (gy - cy));
    body.addColorStop(0, rgba(COLORS.green, 1)); body.addColorStop(0.55, rgba(COLORS.mint, 1)); body.addColorStop(1, rgba(COLORS.rose, 1));
    ctx.fillStyle = body; ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill();
    // inner light
    var hl = ctx.createRadialGradient(cx - r * 0.35, cy - r * 0.4, 0, cx - r * 0.35, cy - r * 0.4, r * 0.9);
    hl.addColorStop(0, 'rgba(255,255,255,0.45)'); hl.addColorStop(1, 'rgba(255,255,255,0)');
    ctx.fillStyle = hl; ctx.beginPath(); ctx.arc(cx, cy, r, 0, Math.PI * 2); ctx.fill();
    // three thin wavy rings: a rounded "O"
    for (var k = 0; k < 3; k++) {
      var base = r * (1.12 + k * 0.13), amp = r * (0.018 + (s === 'listening' ? lv * 0.12 : s === 'speaking' ? lv * 0.06 : 0.01)) * (1 + k * 0.4);
      var waves = 3 + k, ph = t * (0.6 + k * 0.25) * (k % 2 ? -1 : 1) + this.swirl * 2;
      ctx.beginPath();
      for (var i = 0; i <= 120; i++) {
        var th = i / 120 * Math.PI * 2, rr = base + amp * Math.sin(waves * th + ph) + amp * 0.5 * Math.sin((waves + 2) * th - ph * 1.3);
        var x = cx + Math.cos(th) * rr, y = cy + Math.sin(th) * rr;
        if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y);
      }
      ctx.strokeStyle = rgba(mix(COLORS.green, COLORS.rose, k / 2), s === 'paused' ? 0.15 : 0.45 - k * 0.1);
      ctx.lineWidth = 1.6; ctx.stroke();
    }
  };

  // ---------- the conversation ----------
  var V = { open: open };
  window.OveliaVoice = V;

  function open(opts) {
    if (V.layer) return;
    var persona = opts.persona, name = opts.name || '';
    var layer = el('div', 'position:fixed;inset:0;z-index:9999;background:#F4F6F1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;font-family:Inter,system-ui,-apple-system,sans-serif;color:#203D32;padding:24px;box-sizing:border-box');
    layer.setAttribute('role', 'dialog'); layer.setAttribute('aria-label', 'Voice conversation with Ovelia');
    var title = el('div', 'font-size:15px;font-weight:700;letter-spacing:.6px;color:#5F6E64', 'OVELIA');
    var canvas = el('canvas', 'width:min(78vw,340px);height:min(78vw,340px);cursor:pointer;touch-action:manipulation');
    canvas.setAttribute('aria-label', 'Ovelia. Tap to interrupt or to start talking.');
    var status = el('div', 'font-size:20px;font-weight:700;min-height:28px;text-align:center', 'Starting…');
    status.setAttribute('aria-live', 'polite');
    var caption = el('div', 'font-size:15px;color:#4E6156;max-width:520px;text-align:center;min-height:44px;line-height:1.45');
    var bar = el('div', 'display:flex;gap:18px;margin-top:10px');
    var pauseB = el('button', 'width:60px;height:60px;border-radius:30px;border:1px solid #D3DDD0;background:#FFFFFF;font-size:22px;cursor:pointer', '⏸');
    pauseB.setAttribute('aria-label', 'Pause the microphone');
    var endB = el('button', 'width:60px;height:60px;border-radius:30px;border:0;background:#9B3B2E;color:#FFFFFF;font-size:24px;cursor:pointer', '✕');
    endB.setAttribute('aria-label', 'End the voice conversation');
    var timing = el('div', 'font-size:12px;color:#7C8A80;min-height:16px;margin-top:6px');
    var note = el('div', 'font-size:12px;color:#7C8A80;max-width:460px;text-align:center;position:absolute;bottom:78px;left:0;right:0;margin:auto;padding:0 18px', 'Your voice is turned into text and is never stored. Answers come from the same coach as the chat, with sources in the written chat.');
    bar.appendChild(pauseB); bar.appendChild(endB);
    [title, canvas, status, caption, bar, timing, note].forEach(function (x) { layer.appendChild(x); });
    document.body.appendChild(layer); V.layer = layer;

    var orb = new Orb(canvas), ac, stream, micAn, outAn, buf, rec, chunks = [], state = 'idle', paused = false, closed = false;
    var speechAt = 0, lastLoud = 0, loudSince = 0, turnStart = 0, noise = 0.01, audio = null, queue = [], playToken = 0;

    function setState(s, text) { state = s; orb.state = paused ? 'paused' : s; if (text !== undefined) status.textContent = text; }
    function rms(an) { an.getFloatTimeDomainData(buf); var x = 0; for (var i = 0; i < buf.length; i++) x += buf[i] * buf[i]; return Math.sqrt(x / buf.length); }

    function frame(now) {
      if (closed) return;
      var mic = micAn ? rms(micAn) : 0, out = outAn && state === 'speaking' ? rms(outAn) : 0;
      if (state !== 'speaking' && mic < noise * 3) noise = noise * 0.995 + mic * 0.005;   // slow noise floor
      var thr = Math.max(0.012, noise * 3.2);
      orb.level += ((state === 'speaking' ? Math.min(1, out * 6) : Math.min(1, mic * 10)) - orb.level) * 0.25;
      if (!paused && state === 'listening') {
        if (mic > thr) { if (!speechAt) speechAt = now; lastLoud = now; }
        if (speechAt && now - lastLoud > SILENCE_MS) {
          if (lastLoud - speechAt >= MIN_SPEECH_MS) finishTurn(); else speechAt = 0;
        }
        if (speechAt && now - speechAt > MAX_TURN_MS) finishTurn();
      }
      if (!paused && state === 'speaking') {     // speak over the coach to interrupt it
        if (mic > thr * 2.6) { if (!loudSince) loudSince = now; if (now - loudSince > BARGE_MS) { interrupt(); } } else loudSince = 0;
      }
      orb.draw(now); requestAnimationFrame(frame);
    }

    function startListening() {
      if (closed) return;
      chunks = []; speechAt = 0; lastLoud = 0;
      try { rec = new MediaRecorder(stream); } catch (e) { setState('idle', 'Recording is not supported in this browser.'); return; }
      rec.ondataavailable = function (e) { if (e.data && e.data.size) chunks.push(e.data); };
      rec.start(250); turnStart = performance.now();
      setState('listening', paused ? 'Microphone paused' : 'Listening…');
      if (state === 'listening' && !paused) caption.textContent = '';
    }

    function finishTurn() {
      if (state !== 'listening') return;
      setState('thinking', 'Thinking…'); caption.textContent = '';
      var r = rec; r.onstop = function () {
        var blob = new Blob(chunks, { type: r.mimeType || 'audio/webm' });
        var fd = new FormData(); fd.append('audio', blob, 'speech.' + ((r.mimeType || '').indexOf('mp4') >= 0 ? 'mp4' : 'webm'));
        var t0 = performance.now();
        fetch('/api/voice/turn?persona=' + persona, { method: 'POST', body: fd }).then(function (res) {
          if (!res.ok) return res.json().catch(function () { return {}; }).then(function (j) { throw new Error(j.detail || res.status); });
          return res.json();
        }).then(function (j) {
          if (closed) return;
          if (!j.heard) { startListening(); status.textContent = 'Sorry, I didn’t catch that. Could you say it again?'; return; }
          if (opts.onState && j.state) opts.onState(j.state);
          var tm = j.timing || {}; V.lastTiming = tm;
          timing.textContent = 'Speech to text ' + tm.stt + ' s (' + j.stt_model + ') · coach ' + tm.coach + ' s';
          caption.textContent = '“' + j.heard + '”';
          speakAll(j.sentences && j.sentences.length ? j.sentences : ['Sorry, I have no answer for that.'], t0, j.message && j.message.kind === 'safety');
        }).catch(function (e) { if (!closed) { caption.textContent = String(e.message || e); startListening(); } });
      };
      r.stop();
    }

    function fetchSpeech(text) {
      return fetch('/api/voice/speak', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ text: text }) })
        .then(function (r) { if (!r.ok) throw new Error('voice ' + r.status); return r.blob(); });
    }

    function speakAll(list, t0, isSafety) {
      var token = ++playToken, firstAt = 0;
      setState('speaking', isSafety ? 'Please read this carefully' : 'Ovelia is speaking'); loudSince = 0;
      queue = list.map(function (s) { return { text: s, blob: null }; });
      var pending = queue.map(function () { return null; });
      function get(i) { if (!pending[i] && i < queue.length) pending[i] = fetchSpeech(queue[i].text); return pending[i]; }
      function play(i) {
        if (token !== playToken || closed) return;
        if (i >= queue.length) { startListening(); return; }
        get(i).then(function (blob) {
          if (token !== playToken || closed) return;
          get(i + 1);                                  // make the next sentence while this one plays
          if (!firstAt) { firstAt = performance.now(); timing.textContent += ' · first words after ' + ((firstAt - t0) / 1000).toFixed(1) + ' s'; if (V.lastTiming) V.lastTiming.first = +((firstAt - t0) / 1000).toFixed(1); if (opts.onTiming) opts.onTiming(V.lastTiming); }
          caption.textContent = queue[i].text;
          audio = new Audio(URL.createObjectURL(blob));
          try { var src = ac.createMediaElementSource(audio); src.connect(outAn); outAn.connect(ac.destination); } catch (e) { /* plays without the pulse */ }
          audio.onended = function () { play(i + 1); };
          audio.play().catch(function () { play(i + 1); });
        }).catch(function () { if (token === playToken) { caption.textContent = 'The voice is not available. Is scripts/get_voice_models.sh done?'; startListening(); } });
      }
      play(0);
    }

    function interrupt() {
      playToken++; if (audio) { audio.pause(); audio = null; }
      loudSince = 0; startListening();
    }

    function close() {
      closed = true; playToken++; if (audio) audio.pause();
      try { if (rec && rec.state !== 'inactive') rec.stop(); } catch (e) {}
      if (stream) stream.getTracks().forEach(function (t) { t.stop(); });
      if (ac) ac.close();
      layer.remove(); V.layer = null;
      if (opts.onClose) opts.onClose();
    }

    canvas.onclick = function () { if (state === 'speaking') interrupt(); else if (state === 'listening' && speechAt) finishTurn(); };
    pauseB.onclick = function () {
      paused = !paused; pauseB.textContent = paused ? '▶' : '⏸'; pauseB.setAttribute('aria-label', paused ? 'Resume the microphone' : 'Pause the microphone');
      if (stream) stream.getAudioTracks().forEach(function (t) { t.enabled = !paused; });
      if (paused && state === 'speaking') interrupt();
      setState(state, paused ? 'Microphone paused' : (state === 'listening' ? 'Listening…' : status.textContent));
    };
    endB.onclick = close;
    layer.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
    requestAnimationFrame(frame);

    navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true } }).then(function (s) {
      stream = s; ac = new (window.AudioContext || window.webkitAudioContext)();
      micAn = ac.createAnalyser(); micAn.fftSize = 1024; ac.createMediaStreamSource(s).connect(micAn);
      outAn = ac.createAnalyser(); outAn.fftSize = 1024; buf = new Float32Array(1024);
      var hello = 'Hi' + (name ? ' ' + name : '') + ', I’m listening. How are you feeling today?';
      speakAll([hello], performance.now(), false);
    }).catch(function () {
      setState('idle', 'I need your microphone to talk.');
      caption.textContent = 'Please allow microphone access in the browser, or use the written chat.';
    });
  }
})();
