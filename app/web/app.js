/* pre-MVP v3 web app: the v2 screens, fed by the backend (app/api/main.py).
   No health logic here: the backend decides, checks and explains. This file only shows state and sends input.
   Fictional personas only (Lena, Anna). */

var ORDER = ['breakfast', 'snack1', 'lunch', 'snack2', 'dinner'];
var GREEN = '#245B48';
var ISSUE = 'https://github.com/Dhanyacode12/adaptive-health-coach/issues/';
// What is not real yet in this prototype. Keep in step with app/README.md ("What is real and what is sample").
var MOCKS = [
  { part: 'Users', mock: 'Lena and Anna are fictional personas; no real health data', real: 'Real users only after the capstone', issue: '—', n: '' },
  { part: 'Recipes, nutrients, workouts', mock: '32 hand-made sample recipes with approximate nutrient values', real: 'Food.com recipes with USDA / BLS 4.0 nutrient data', issue: 'SB-020', n: 21 },
  { part: 'Plan, chat and logs', mock: 'Seed data in a local SQLite demo database; "Reset demo data" restores it', real: 'Data entered by the user', issue: '—', n: '' },
  { part: 'Guideline library (RAG)', mock: 'Only 7 open web pages are indexed', real: 'The full guideline corpus from SB-003', issue: 'SB-025', n: 26 },
  { part: 'Meal recommender', mock: 'Simple scoring (cuisine, protein, fibre, vegetables, time)', real: 'Recommender trained on Food.com ratings', issue: 'SB-024', n: 25 },
  { part: 'Thresholds', mock: 'Calorie floor and dish scan levels are provisional', real: 'Values from the safety rule spec and the nutrient mapping', issue: 'SB-011 · SB-020', n: 11 },
  { part: 'Test questions', mock: 'Invented questions for the model comparison (data/eval/MOCK_chat_questions.csv)', real: 'The team\u2019s test set', issue: 'SB-038', n: 55 }
];

function api(path, opts) {
  opts = opts || {};
  var init = { method: opts.method || 'GET', headers: {} };
  if (opts.json) { init.method = opts.method || 'POST'; init.headers['Content-Type'] = 'application/json'; init.body = JSON.stringify(opts.json); }
  if (opts.form) { init.method = 'POST'; init.body = opts.form; }
  return fetch(path, init).then(function (r) {
    if (!r.ok) return r.text().then(function (t) { throw new Error(r.status + ' ' + t.slice(0, 200)); });
    return r.json();
  });
}

function sourceLine(sources) {
  return (sources || []).map(function (s) { return (s.n ? '[' + s.n + '] ' : '') + s.source; }).join(' · ');
}

function toMsg(m) { // backend message -> v2 message shape
  return { from: m.from || 'coach', type: m.type || m.kind || 'text', title: m.title || '', text: m.text, source: sourceLine(m.sources), by: m.answered_by || '' };
}

class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = {
      persona: Number(localStorage.getItem('ahc-persona') || 1), s: null, error: '',
      screen: 'coach', openMeal: null, draft: '', typing: false, messages: [], whyLoading: {}, aiNote: '', aiBusy: false,
      ci: { energy: null, cravings: null, meals: null }, cyc: { periodToday: false, flow: null, symptoms: {} },
      act: { type: null, min: null, feel: null }, mocksOpen: false, phone: localStorage.getItem('ahc-phone') === '1',
      scan: { phase: 'idle', dish: '', ingredients: [], typed: '', note: '', result: null }
    };
    this.load(this.state.persona);
  }
  componentDidUpdate() { if (this.chatEl) this.chatEl.scrollTop = this.chatEl.scrollHeight; }

  load(pid) {
    var self = this;
    api('/api/state?persona=' + pid).then(function (s) {
      localStorage.setItem('ahc-persona', String(pid));
      var c = s.cycle;
      self.setState({ persona: pid, s: s, error: '', messages: s.messages.map(toMsg), openMeal: null,
        cyc: { periodToday: c.period_today, flow: null, symptoms: c.today_symptoms.reduce(function (a, k) { a[k.charAt(0).toUpperCase() + k.slice(1)] = true; return a; }, {}) } });
    }).catch(function (e) { self.setState({ error: 'The backend is not reachable (' + e.message + '). Is scripts/dev.sh running?' }); });
  }

  // one round trip that adds a user line and the coach's answer to the chat
  turn(userText, request) {
    var self = this;
    if (this.state.typing) return;
    this.setState({ screen: 'coach', openMeal: null, typing: true, messages: this.state.messages.concat([{ from: 'user', type: 'text', text: userText }]) });
    request.then(function (r) {
      self.setState({ typing: false, s: r.state, messages: self.state.messages.concat([toMsg(r.message)]) });
    }).catch(function () {
      self.setState({ typing: false, messages: self.state.messages.concat([{ from: 'coach', type: 'text', text: 'Sorry, something went wrong on my side. Please try again in a moment.' }]) });
    });
  }

  send(text) {
    if (!text || !text.trim()) return;
    this.setState({ draft: '' });
    this.turn(text.trim(), api('/api/chat', { json: { persona: this.state.persona, text: text.trim() } }));
  }

  // Facilitator switch for the whole app: cloud or local, and optionally another model ({answers} or {photos})
  setAi(mode, models) {
    var self = this;
    this.setState({ aiBusy: true, aiNote: '' });
    api('/api/ai-mode', { json: Object.assign({ mode: mode }, models) }).then(function (ai) {
      self.setState({ aiBusy: false, s: Object.assign({}, self.state.s, { ai: ai }) });
    }).catch(function (e) {
      var note = e.message; try { note = JSON.parse(e.message.replace(/^\d+ /, '')).detail || note; } catch (x) { /* keep the raw text */ }
      self.setState({ aiBusy: false, aiNote: 'Not switched. ' + note });
    });
  }

  openMeal(id) {
    var self = this, s = this.state.s;
    this.setState({ openMeal: id });
    if (s.meals[id] && !s.meals[id].health && !this.state.whyLoading[id]) {
      var wl = Object.assign({}, this.state.whyLoading); wl[id] = true;
      this.setState({ whyLoading: wl });
      api('/api/meals/' + id + '/why?persona=' + this.state.persona).then(function (r) {
        var ns = Object.assign({}, self.state.s); ns.meals = Object.assign({}, ns.meals);
        ns.meals[id] = Object.assign({}, ns.meals[id], { health: r.health, source: r.source });
        var w = Object.assign({}, self.state.whyLoading); delete w[id];
        self.setState({ s: ns, whyLoading: w });
      }).catch(function () { var w = Object.assign({}, self.state.whyLoading); delete w[id]; self.setState({ whyLoading: w }); });
    }
  }

  // ---------- dish scan ----------
  setScan(patch) { this.setState({ scan: Object.assign({}, this.state.scan, patch) }); }
  onPhoto(e) {
    var self = this, f = e.target.files && e.target.files[0];
    if (!f) return;
    e.target.value = '';
    var fd = new FormData(); fd.append('image', f);
    this.setScan({ phase: 'busy', note: '', busyText: 'Looking at your photo…' });
    api('/api/scan?persona=' + this.state.persona, { form: fd }).then(function (r) {
      if (r.unsure || !r.dish) return self.setScan({ phase: 'idle', note: 'I couldn’t recognise the dish. Please type its name below.', typed: r.dish || '' });
      self.setScan({ phase: 'confirm', dish: r.dish, ingredients: r.ingredients, typed: r.dish });
    }).catch(function () { self.setScan({ phase: 'idle', note: 'The scan didn’t work. Please type the dish below.' }); });
  }
  confirmScan() {
    var self = this, sc = this.state.scan, dish = (sc.typed || sc.dish || '').trim();
    if (dish.length < 2) return this.setScan({ note: 'Please type the name of the dish.' });
    this.setScan({ phase: 'busy', busyText: 'Checking how balanced it is…' });
    api('/api/scan/confirm', { json: { persona: this.state.persona, dish: dish, ingredients: dish === sc.dish ? sc.ingredients : [] } }).then(function (r) {
      self.setScan({ phase: 'result', result: r, dish: dish });
    }).catch(function () { self.setScan({ phase: 'idle', note: 'Something went wrong. Please try again.' }); });
  }

  cycleVals() {
    var self = this, c = this.state.cyc, sc = this.state.s.cycle;
    var pick = function (isOn, rose) { return { bg: isOn ? (rose ? '#9B3B2E' : GREEN) : '#FFFFFF', fg: isOn ? '#FFFFFF' : '#203D32', border: isOn ? (rose ? '#9B3B2E' : GREEN) : '#D3DDD0' }; };
    var cells = [];
    for (var b = 0; b < sc.first_weekday; b++) cells.push({ label: '', bg: 'transparent', fg: '#203D32', border: 'transparent', dot: 'transparent' });
    var anySym = Object.keys(c.symptoms).some(function (k) { return c.symptoms[k]; });
    for (var d = 1; d <= sc.days_in_month; d++) {
      var isToday = d === sc.today, future = d > sc.today;
      var period = sc.period_days.indexOf(d) >= 0 || (isToday && c.periodToday);
      var hasSym = sc.symptom_days.indexOf(d) >= 0 || (isToday && anySym);
      cells.push({ label: String(d), bg: period ? '#F6D5D0' : (future ? '#FAFBF9' : '#F2F6F0'), fg: future ? '#7C8A80' : (period ? '#7A2E22' : '#203D32'), border: isToday ? GREEN : 'transparent', dot: hasSym ? '#D9A441' : 'transparent' });
    }
    var lens = sc.history.map(function (h) { return h.len; });
    var avg = lens.length ? Math.round(lens.reduce(function (a, x) { return a + x; }, 0) / lens.length) : null;
    var symCount = sc.symptom_days.length + (anySym && sc.symptom_days.indexOf(sc.today) < 0 ? 1 : 0);
    return {
      day: c.periodToday ? 1 : (sc.day || '–'), since: c.periodToday ? 'new cycle started today' : (sc.last_start ? 'since ' + new Date(sc.last_start).toLocaleDateString('en-GB', { day: 'numeric', month: 'long' }) : 'no period logged yet'),
      rangeLabel: lens.length ? Math.min.apply(null, lens) + '–' + Math.max.apply(null, lens) + ' days' : '–',
      avgLabel: avg ? 'average ' + avg + ' days' + (avg > 35 ? ' · irregular' : '') : 'log a few cycles to see patterns',
      symCount: symCount, month: sc.month, todayLabel: sc.today + ' ' + sc.month.split(' ')[0],
      weekdays: ['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su'], cells: cells,
      periodToday: c.periodToday, periodLabel: c.periodToday ? 'Period started today (tap to undo)' : 'My period started today',
      periodBg: c.periodToday ? '#9B3B2E' : '#FFFFFF', periodFg: c.periodToday ? '#FFFFFF' : '#9B3B2E', periodBorder: '#9B3B2E',
      flows: ['None', 'Light', 'Medium', 'Heavy'].map(function (f) { var on = c.flow === f; return Object.assign({ label: f, on: on, pick: function () { var n = Object.assign({}, self.state.cyc); n.flow = on ? null : f; self.setState({ cyc: n }); } }, pick(on, true)); }),
      symptoms: ['Cramps', 'Bloating', 'Cravings', 'Fatigue', 'Low mood', 'Acne', 'Headache', 'Good day'].map(function (sy) { var on = !!c.symptoms[sy]; return Object.assign({ label: sy, on: on, pick: function () { var n = Object.assign({}, self.state.cyc); n.symptoms = Object.assign({}, n.symptoms); n.symptoms[sy] = !on; self.setState({ cyc: n }); } }, pick(on, false)); }),
      history: sc.history.map(function (h) { return { month: h.month, len: h.len, h: (h.len * 1.8) + 'px', color: h.len <= 35 ? GREEN : '#D9A441' }; })
    };
  }

  // demo-only frame: phone preview and the mockups table (also shown while loading)
  frameVals() {
    var self = this, st = this.state;
    var shell = 'margin: 0 auto; background: #F4F6F1; box-sizing: border-box; position: relative; ';
    return {
      shellStyle: st.phone
        ? shell + 'width: 390px; max-width: 100%; min-height: 780px; margin-bottom: 24px; padding: 16px; border: 10px solid #1F2D26; border-radius: 40px; overflow: hidden'
        : shell + 'max-width: 1120px; min-height: 100vh; padding: 22px',
      phoneOn: st.phone ? 'true' : 'false', phoneBg: st.phone ? GREEN : '#FFFFFF', phoneFg: st.phone ? '#FFFFFF' : '#6B5320',
      togglePhone: function () { localStorage.setItem('ahc-phone', st.phone ? '0' : '1'); self.setState({ phone: !st.phone }); },
      mocks: MOCKS.map(function (m) { return Object.assign({}, m, { url: m.n ? ISSUE + m.n : '#' }); }),
      mockCount: MOCKS.length, showMocks: st.mocksOpen, mocksOpen: st.mocksOpen ? 'true' : 'false',
      mocksHint: st.mocksOpen ? 'hide' : 'show what is not real yet',
      toggleMocks: function () { self.setState({ mocksOpen: !st.mocksOpen }); }
    };
  }

  renderVals() {
    var self = this, st = this.state, s = st.s;
    if (!s) {
      return Object.assign(this.frameVals(), { tabs: [], personaBtns: [], aiBtns: [], aiNote: '', name: '…', initial: '', modelLine: st.error || 'Loading…', isCoach: true, messages: [{ isCoachText: true, text: st.error || 'Loading your plan…' }],
        chips: [], mb: {}, sel: { checks: [], alts: [] }, cyc: { weekdays: [], cells: [], flows: [], symptoms: [], history: [] }, workout: { steps: [] }, act: { types: [], mins: [], feels: [] },
        scan: { levels: [] }, coachKnows: '', chatRef: function (el) { self.chatEl = el; } });
    }
    var p = s.persona;
    var go = function (x) { return function () { self.setState({ screen: x, openMeal: null }); }; };
    var pickStyle = function (isOn) { return { bg: isOn ? GREEN : '#FFFFFF', fg: isOn ? '#FFFFFF' : '#203D32', border: isOn ? GREEN : '#D3DDD0' }; };
    var mb = {};
    var meals = ORDER.filter(function (id) { return s.meals[id]; }).map(function (id) {
      var m = s.meals[id];
      var v = Object.assign({}, m, { id: id, hasTag: !!m.tag, tag: m.tag || '', open: function () { self.openMeal(id); } });
      mb[id] = v;
      return v;
    });
    var messages = st.messages.map(function (m) {
      return Object.assign({}, m, {
        isUser: m.from === 'user', isCoachText: m.from === 'coach' && m.type === 'text', hasSource: !!m.source, hasBy: !!m.by,
        isMeals: m.type === 'meals', isSafety: m.type === 'safety', isAdapt: m.type === 'adapt',
        source: m.source || (m.type === 'adapt' ? 'checked by your plan rules' : ''), meals: m.type === 'meals' ? meals : []
      });
    });
    var sel = null;
    if (st.openMeal && s.meals[st.openMeal]) {
      var m = s.meals[st.openMeal];
      var pk = m.p * 4, ck = m.c * 4, fk = m.f * 9, sum = pk + ck + fk || 1;
      sel = Object.assign({}, m, {
        healthText: m.health || (st.whyLoading[st.openMeal] ? 'Looking this up in the guidelines…' : '—'),
        source: m.source || (st.whyLoading[st.openMeal] ? '…' : 'none yet'),
        alts: (s.alts[st.openMeal] || []).map(function (a) { return { name: a[0], note: a[2], icon: a[1] ? '✓' : '✕', color: a[1] ? '#203D32' : '#8A958D', deco: a[1] ? 'none' : 'line-through' }; }),
        pW: (pk / sum * 100).toFixed(1) + '%', cW: (ck / sum * 100).toFixed(1) + '%', fW: (fk / sum * 100).toFixed(1) + '%',
        checks: s.checks
      });
    }
    var tabDefs = [['coach', 'Coach'], ['meals', 'Today’s meals'], ['cycle', 'Cycle'], ['plan', 'Weekly plan'], ['scan', 'Scan food'], ['activity', 'Activity'], ['shop', 'Shopping'], ['progress', 'Progress']];
    var tabs = tabDefs.map(function (t) {
      var on = st.screen === t[0];
      return { label: t[1], go: go(t[0]), current: on ? 'page' : 'false', bg: on ? GREEN : '#E8EDE6', fg: on ? '#FFFFFF' : '#4E6156' };
    });
    var weekMin = 0;
    var week = s.week.map(function (d, i) { weekMin += d[1]; return { day: d[0], h: Math.max(4, Math.min(d[1], 60) * 1.5) + 'px', color: i === 6 ? '#D9A441' : (d[1] ? GREEN : '#E2E8DF') }; });
    var actPick = function (key, list) { return list.map(function (o) { var isOn = st.act[key] === o; return Object.assign({ label: key === 'min' ? o + ' min' : o, on: isOn, pick: function () { var a = Object.assign({}, self.state.act); a[key] = isOn ? null : o; self.setState({ act: a }); } }, pickStyle(isOn)); }); };
    var doneCount = 0, allCount = 0;
    var shopGroups = s.shop.map(function (g) {
      return { name: g.name, items: g.items.map(function (it) {
        var checked = it[2];
        allCount++; if (checked) doneCount++;
        return { name: it[0], qty: it[1], checked: checked, box: checked ? GREEN : '#FFFFFF', deco: checked ? 'line-through' : 'none', color: checked ? '#7C8A80' : '#203D32',
          toggle: function () { api('/api/shop/toggle', { json: { persona: st.persona, item: it[0] } }).then(function (r) { self.setState({ s: r.state }); }); } };
      }) };
    });
    var qdefs = [['energy', 'How was your energy?', ['Low', 'OK', 'Great']], ['cravings', 'How often did you have sugar cravings?', ['Often', 'Sometimes', 'Rarely']], ['meals', 'How many planned meals did you eat?', ['Few', 'Most', 'All']]];
    var questions = qdefs.map(function (q) {
      return { label: q[1], options: q[2].map(function (o) {
        var isOn = st.ci[q[0]] === o;
        return Object.assign({ label: o, on: isOn, pick: function () { var c = Object.assign({}, self.state.ci); c[q[0]] = isOn ? null : o; self.setState({ ci: c }); } }, pickStyle(isOn));
      }) };
    });
    var isLena = p.cuisine === 'German';
    var chipDefs = [
      'What should I eat for lunch?', 'I have strong sugar cravings in the afternoon.', 'I’m feeling low on energy.',
      'Is there a best diet for PCOS?', isLena ? 'I don’t like salmon, can you swap my dinner?' : 'Can I have a dal for dinner instead?',
      'How much exercise should I do with PCOS?', 'Should I take inositol?', 'Demo: I just found out I’m pregnant.'
    ];
    var sc = st.scan, r = sc.result || {};
    var short = function (n) { return n.split('/').pop(); };
    var ai = s.ai.options.filter(function (o) { return o.mode === s.ai.mode; })[0];
    var routerName = ai.routing === 'local' ? ai.answers : ai.routing;
    var routerAway = ai.mode === 'local' && ai.routing !== 'local';
    var aiLine = 'Now using: ' + (ai.mode === 'local' ? 'LOCAL, on this laptop' : 'CLOUD') + ' · ' +
      (ai.answers === routerName && ai.answers === ai.photos ? 'answers, routing and photos ' + short(ai.answers)
        : 'answers ' + short(ai.answers) + ' · routing ' + short(routerName) + (routerAway ? ' (on Groq, US: messages leave this laptop)' : '') + ' · photos ' + short(ai.photos));
    var pickLabel = function (n, ready) {
      if (n === 'local') return 'same model, on this laptop';
      return short(n) + (ai.mode === 'local' && n.indexOf('/') >= 0 ? ' (Groq, US)' : '') + (ready ? '' : ' (not installed)');
    };
    // no switching in the middle of an answer, a scan or a "why this meal"
    var aiLocked = st.typing || st.aiBusy || sc.phase === 'busy' || Object.keys(st.whyLoading).length > 0;
    var today = new Date().getDay(); // 0 = Sunday
    var done = today === 0 ? 7 : today;
    var allergy = p.allergies.length ? 'Allergy: ' + p.allergies.join(', ') : 'No allergy' + (p.assumptions.indexOf('no allergy') >= 0 ? ' (assumption)' : '');
    var aiPick = function (label, job) {
      return { label: label, value: ai[job], busy: aiLocked,
        options: ai.choices[job].map(function (m) { return { value: m.name, label: pickLabel(m.name, m.ready) }; }),
        pick: function (e) { var c = {}; c[job] = e.target.value; self.setAi(ai.mode, c); } };
    };
    return Object.assign(this.frameVals(), {
      aiPicks: [aiPick('Answers', 'answers'), aiPick('Photos', 'photos'), aiPick('Routing', 'routing')],
      tabs: tabs, name: p.name, age: p.age, initial: p.name.charAt(0), budget: p.budget,
      modelLine: aiLine + (s.index_ready ? '' : ' · guideline index missing'), aiNote: st.aiNote, hasAiNote: !!st.aiNote,
      aiBtns: s.ai.options.map(function (o) {
        var on = o.mode === s.ai.mode;
        return { label: (o.mode === 'local' ? '💻 ' : '☁ ') + o.where + ' · ' + short(o.answers) + ' (' + o.provider + ')', on: on ? 'true' : 'false', busy: aiLocked,
          bg: on ? GREEN : '#FFFFFF', fg: on ? '#FFFFFF' : '#6B5320', border: on ? GREEN : '#D9A441', opacity: aiLocked && !on ? '.5' : '1',
          go: function () { if (!on && !aiLocked) self.setAi(o.mode); } };
      }),
      personaBtns: s.personas.map(function (x) { var on = x.id === st.persona; return { label: x.name, on: on ? 'true' : 'false', bg: on ? '#D9A441' : '#FFFFFF', fg: on ? '#FFFFFF' : '#6B5320', go: function () { if (!on) self.load(x.id); } }; }),
      resetPersona: function () { if (confirm('Reset all demo data for ' + p.name + '?')) api('/api/persona/' + st.persona + '/reset', { method: 'POST' }).then(function () { self.load(st.persona); }); },
      coachKnows: 'Knows your PCOS, ' + (p.allergies.length ? 'your ' + p.allergies.map(function (x) { return x.replace(/ nuts$/, '-nut'); }).join(', ') + ' allergy' : 'your ' + p.diet + ' diet') + ' and your love of ' + p.cuisine + ' food',
      mealsIntro: p.cuisine + ' favourites with steady blood sugar in mind.',
      isCoach: st.screen === 'coach', isMealsTab: st.screen === 'meals', isCycle: st.screen === 'cycle', isPlan: st.screen === 'plan', isScan: st.screen === 'scan', isActivity: st.screen === 'activity', isShop: st.screen === 'shop', isProgress: st.screen === 'progress',
      goCoach: go('coach'), goScan: go('scan'),
      messages: messages, meals: meals, mb: mb,
      dayProtein: meals.reduce(function (a, x) { return a + x.p; }, 0), dayFibre: meals.reduce(function (a, x) { return a + x.fibre; }, 0),
      typing: st.typing, adapted: s.workout.adapted, draft: st.draft,
      chatRef: function (el) { self.chatEl = el; },
      onDraft: function (e) { self.setState({ draft: e.target.value }); },
      onKey: function (e) { if (e.key === 'Enter') { e.preventDefault(); self.send(self.state.draft); } },
      sendDraft: function () { self.send(self.state.draft); },
      chips: chipDefs.map(function (c) { return { label: c.replace(/^Demo: /, 'Demo: ').replace(/\.$/, ''), go: function () { self.send(c.replace(/^Demo: /, '')); } }; }),
      showSheet: !!sel, sel: sel || { checks: [], alts: [] },
      closeMeal: function () { self.setState({ openMeal: null }); },
      swapSel: function () {
        var id = self.state.openMeal, label = { snack1: 'morning snack', snack2: 'afternoon snack' }[id] || id;
        self.turn('Swap my ' + label + ', please.', api('/api/meals/' + id + '/swap', { json: { persona: st.persona } }));
      },
      days: s.days, planDone: done, planPct: Math.round(done / 7 * 100) + '%',
      scan: { dish: sc.dish, ingredientsLine: sc.ingredients.length ? 'I can see: ' + sc.ingredients.join(', ') + '.' : '',
              matched: !!r.matched, levels: r.levels || [], verdict: r.verdict || '', summary: r.summary || '', tip: r.tip || '', source: sourceLine(r.sources) },
      scanIdle: sc.phase === 'idle', scanBusy: sc.phase === 'busy', scanConfirm: sc.phase === 'confirm', scanResult: sc.phase === 'result',
      scanBusyText: sc.busyText || 'Working…', scanNote: sc.note, scanTyped: sc.typed,
      onPhoto: function (e) { self.onPhoto(e); },
      onScanTyped: function (e) { self.setScan({ typed: e.target.value }); },
      onScanKey: function (e) { if (e.key === 'Enter') { e.preventDefault(); self.confirmScan(); } },
      confirmTyped: function () { self.confirmScan(); },
      resetScan: function () { self.setScan({ phase: 'idle', dish: '', ingredients: [], typed: '', note: '', result: null }); },
      askScan: function () { self.send('I just had ' + (sc.dish || 'this meal') + '. How does it fit my plan?'); },
      askWorkout: function () { self.send('I feel tired today, can you adapt my workout?'); },
      workout: s.workout, week: week, weekMin: weekMin,
      act: { types: actPick('type', ['Walking', 'Strength', 'Yoga', 'Pilates', 'Swimming', 'Cycling', 'Dancing', 'Aerobics', 'Other']), mins: actPick('min', [10, 20, 30, 45, 60]), feels: actPick('feel', ['Easy', 'OK', 'Hard']) },
      saveActivity: function () {
        var a = self.state.act;
        if (!a.type || !a.min) return;
        self.setState({ act: { type: null, min: null, feel: null } });
        self.turn('Activity log: ' + a.type + ', ' + a.min + ' min' + (a.feel ? ', felt ' + a.feel.toLowerCase() : ''),
          api('/api/activity', { json: { persona: st.persona, type: a.type, minutes: a.min, feeling: a.feel } }));
      },
      shopGroups: shopGroups, shopDone: doneCount + ' of ' + allCount + ' items ticked',
      questions: questions,
      submitCheckin: function () {
        var ci = self.state.ci, parts = [];
        if (ci.energy) parts.push('Energy: ' + ci.energy);
        if (ci.cravings) parts.push('Sugar cravings: ' + ci.cravings);
        if (ci.meals) parts.push('Meals followed: ' + ci.meals);
        self.setState({ ci: { energy: null, cravings: null, meals: null } });
        self.turn(parts.length ? 'My weekly check-in\n' + parts.join('\n') : 'My weekly check-in (I skipped the questions)',
          api('/api/checkin', { json: { persona: st.persona, energy: ci.energy, cravings: ci.cravings, meals: ci.meals } }));
      },
      changes: s.changes, changeCount: s.changes.length, cravings7: s.cravings_7d,
      profileChips: [{ label: 'PCOS', bg: '#E5F1E4', fg: '#2E5C3F' }, { label: p.cuisine + ' food · ' + p.diet, bg: '#E5F1E4', fg: '#2E5C3F' },
                     { label: allergy, bg: '#FBEAE6', fg: '#7A3527' }, { label: 'Budget €' + p.budget + '/week', bg: '#EEF1EC', fg: '#4E6156' }],
      profileLine: 'goals: ' + p.goals + ' · weight not tracked · ' + p.fitness + ' fitness' + (p.assumptions.length ? ' · assumptions to confirm: ' + p.assumptions.join(', ') : ''),
      cyc: this.cycleVals(),
      togglePeriod: function () { var c = Object.assign({}, self.state.cyc); c.periodToday = !c.periodToday; if (!c.periodToday) c.flow = null; else if (!c.flow) c.flow = 'Medium'; self.setState({ cyc: c }); },
      saveCycle: function () {
        var c = self.state.cyc, parts = [];
        var syms = Object.keys(c.symptoms).filter(function (k) { return c.symptoms[k]; });
        if (c.periodToday) parts.push('Period started today' + (c.flow ? ' (' + c.flow.toLowerCase() + ' flow)' : ''));
        if (syms.length) parts.push('Symptoms: ' + syms.join(', '));
        self.turn('Cycle log for today\n' + (parts.length ? parts.join('\n') : 'Nothing special today'),
          api('/api/cycle', { json: { persona: st.persona, period_today: c.periodToday, flow: c.flow, symptoms: syms } }));
      },
      askCycle: function () { self.send('How does my cycle affect my plan?'); }
    });
  }
}

mountDC(Component, document.getElementById('tpl'), document.getElementById('app'));
