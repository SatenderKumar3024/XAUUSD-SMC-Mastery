'use strict';
(() => {
  const D = window.CURRICULUM, KEY = 'xauusd-smc-progress-v1', $ = id => document.getElementById(id);
  const COLORS = { blue: '--blue', teal: '--teal', purple: '--purple', amber: '--amber', green: '--green', navy: '--navyc' };
  const LEVELS = ['Not started', 'Can define it', 'Can find it on a chart', 'Can apply it alone', 'Passed the checkpoint'];
  const blank = () => ({ topics: {}, days: {}, assignments: {}, reminders: [] });
  const clean = x => { const s = blank(); if (x && typeof x === 'object') { for (const k of ['topics', 'days', 'assignments']) if (x[k] && typeof x[k] === 'object' && !Array.isArray(x[k])) s[k] = x[k]; if (Array.isArray(x.reminders)) s.reminders = x.reminders.filter(r => r && typeof r.text === 'string' && /^\d{4}-\d\d-\d\d$/.test(r.date)); } return s; };
  let S, day;
  try { S = clean(JSON.parse(localStorage.getItem(KEY))); } catch { S = blank(); }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch { $('msg').textContent = 'This browser is not saving data. Export your progress before you close the page.'; } };
  const topic = id => { // always return the same object, so open cards and the totals stay in step
    const t = S.topics[id] && typeof S.topics[id] === 'object' ? S.topics[id] : (S.topics[id] = {});
    if (!Array.isArray(t.subs)) t.subs = []; if (typeof t.note !== 'string') t.note = ''; if (!Number.isInteger(t.level)) t.level = 0; t.done = !!t.done; return t;
  };
  const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
  const today = () => { const d = new Date(); return new Date(d - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10); };

  function progress() {
    const t = D.topics.filter(x => topic(x.id).done).length, p = D.practical.filter(x => S.days[x.day]).length, all = Math.round((t + p) / (D.topics.length + D.practical.length) * 100);
    $('pct').textContent = all + '%'; $('arc').style.strokeDashoffset = 326.7 * (1 - all / 100); document.querySelector('.ring').setAttribute('aria-label', `Overall progress ${all} percent`);
    const a = D.modules.filter(m => S.assignments[m.day]).length, cl = D.topics.reduce((n, x) => n + x.claims.C, 0);
    $('stats').replaceChildren(...[[`${Math.round(t / 30 * 100)}%`, `theory: ${t} done, ${30 - t} left`], [`${p * 25}%`, `practice: ${p} done, ${4 - p} left`], [`${a} of 6`, 'assignments done'], [cl, 'claims to test yourself (grade C)']].map(([n, l]) => el('div', { className: 'stat' }, el('b', { textContent: n }), l)));
    const n = D.topics.find(x => !topic(x.id).done), q = D.practical.find(x => !S.days[x.day]);
    if (n) { $('nextTitle').textContent = `${n.id}. ${n.q}`; $('nextText').textContent = `Day ${n.day} · ${n.title}`; $('nextLink').href = `../03-curriculum/${n.file}`; }
    else if (q) { $('nextTitle').textContent = `Day ${q.day}: ${q.title}`; $('nextText').textContent = q.subtitle; $('nextLink').href = `../04-practical-training/${q.folder}/README.md`; }
    else { $('nextTitle').textContent = 'Every step is finished'; $('nextText').textContent = 'Keep testing your rules on new data.'; $('nextLink').href = '../07-trading-system/performance-review.md'; }
    document.querySelectorAll('.days button').forEach(b => { const k = +b.dataset.day, m = D.topics.filter(x => x.day === k); b.setAttribute('aria-pressed', k === day); b.querySelector('small').textContent = k < 7 ? `${m.filter(x => topic(x.id).done).length}/5` : (S.days[k] ? 'Done' : 'Practice'); });
    return n ? n.day : q ? q.day : 1;
  }
  const color = k => `var(${k < 7 ? COLORS[D.modules[k - 1].color] : '--navyc'})`;

  function showDay(k) {
    day = k; const box = $('day'); box.replaceChildren(); box.style.setProperty('--c', color(k));
    if (k > 6) {
      const d = D.practical.find(x => x.day === k), c = el('input', { type: 'checkbox', checked: !!S.days[k] });
      c.onchange = () => { S.days[k] = c.checked; save(); progress(); };
      box.append(el('div', { className: 'dayhead' }, el('h3', { textContent: `Day ${k}: ${d.title}` }), el('p', { textContent: d.subtitle }), el('a', { href: `../04-practical-training/${d.folder}/README.md`, textContent: 'Open the practice guide' }), el('label', { className: 'big' }, c, 'I finished this practice day')));
    } else {
      const m = D.modules[k - 1], c = el('input', { type: 'checkbox', checked: !!S.assignments[k] });
      c.onchange = () => { S.assignments[k] = c.checked; save(); progress(); };
      box.append(el('div', { className: 'dayhead' }, el('h3', { textContent: `Day ${k}: ${m.title}` }), el('label', { className: 'big' }, c, `Assignment: ${m.assignment}`)));
      D.topics.filter(x => x.day === k).forEach(t => box.append(card(t)));
    }
    progress();
  }

  function card(t) {
    const s = topic(t.id), d = el('details'), badge = el('span', { className: 'badge' }), doneBox = el('input', { type: 'checkbox', checked: s.done });
    const mark = () => { d.classList.toggle('done', s.done); badge.textContent = s.done ? 'Finished' : `${s.subs.length}/${t.subs.length}`; };
    const subs = el('div', { className: 'subs' }, ...t.subs.map(n => { const c = el('input', { type: 'checkbox', checked: s.subs.includes(n) }); c.onchange = () => { s.subs = c.checked ? [...new Set([...s.subs, n])] : s.subs.filter(x => x !== n); save(); mark(); }; return el('label', {}, c, n); }));
    doneBox.onchange = () => { s.done = doneBox.checked; save(); mark(); progress(); };
    const lev = el('select', {}, ...LEVELS.map((l, i) => el('option', { value: i, textContent: l, selected: i === s.level }))); lev.onchange = () => { s.level = +lev.value; save(); };
    const note = el('textarea', { value: s.note, placeholder: 'What is still unclear?', maxLength: 4000 }); note.oninput = () => { s.note = note.value; save(); };
    d.append(el('summary', {}, el('span', { className: 'n', textContent: t.id }), el('span', { className: 't' }, el('strong', { textContent: t.q }), el('span', { textContent: `${t.title} · ${t.level}` })), badge),
      el('div', { className: 'body' }, el('p', { textContent: t.a }), el('p', {}, el('strong', { textContent: 'Goal: ' }), t.goal), el('a', { href: `../03-curriculum/${t.file}`, textContent: 'Open the full lesson' }), subs, el('p', {}, el('strong', { textContent: 'Practice: ' }), t.task), el('p', {}, el('strong', { textContent: 'Checkpoint: ' }), t.check), el('p', { className: 'small', textContent: `Evidence: ${t.claims.A} established, ${t.claims.B} practitioner, ${t.claims.C} unproven claims` }), el('div', { className: 'row' }, el('label', {}, 'My level', lev)), el('label', { className: 'big' }, doneBox, 'I can explain this topic in my own words'), el('label', {}, 'My notes', note)));
    mark(); return d;
  }

  function reminders() {
    S.reminders.sort((a, b) => a.date.localeCompare(b.date));
    $('rems').replaceChildren(...S.reminders.map((r, i) => { const x = el('button', { className: 'btn alt', textContent: 'Done', type: 'button' }); x.onclick = () => { S.reminders.splice(i, 1); save(); reminders(); }; return el('li', {}, el('strong', { textContent: r.date, className: r.date <= today() ? 'due' : '' }), el('span', { textContent: r.text }), x); }));
  }

  $('days').append(...Array.from({ length: 10 }, (_, i) => { const b = el('button', { type: 'button' }, `Day ${i + 1}`, el('small')); b.dataset.day = i + 1; b.style.setProperty('--c', color(i + 1)); b.onclick = () => showDay(i + 1); return b; }));
  $('remForm').onsubmit = e => { e.preventDefault(); S.reminders.push({ date: $('remDate').value, text: $('remText').value.trim() }); save(); e.target.reset(); reminders(); };
  $('exp').onclick = () => {
    const out = { ...S, exported: new Date().toISOString(), curriculum_version: D.version, for_progress_json: { topics: D.topics.map(t => ({ id: t.id, status: topic(t.id).done ? 'completed' : topic(t.id).subs.length ? 'in_progress' : 'not_started' })), practical_days: D.practical.map(d => ({ day: d.day, status: S.days[d.day] ? 'completed' : 'not_started' })) } };
    const a = el('a', { href: URL.createObjectURL(new Blob([JSON.stringify(out, null, 1)], { type: 'application/json' })), download: `xauusd-progress-${today()}.json` }); a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000); $('msg').textContent = 'Backup file created.';
  };
  $('imp').onchange = async e => { const f = e.target.files[0]; if (!f) return; try { const x = JSON.parse(await f.text()); if (!x || !x.topics || typeof x.topics !== 'object') throw 0; S = clean(x); save(); showDay(progress()); reminders(); $('msg').textContent = 'Progress imported.'; } catch { $('msg').textContent = 'That file is not a progress backup. Nothing was changed.'; } e.target.value = ''; };
  $('reset').onclick = () => { if (confirm('Delete all progress and notes saved in this browser?')) { S = blank(); save(); showDay(1); reminders(); $('msg').textContent = 'Progress cleared.'; } };
  $('ver').textContent = `Curriculum and book version ${D.version}, updated ${D.updated}. Research: ${D.research.sources} sources checked ${D.research.checked}; ${D.research.claims.A} claims established, ${D.research.claims.B} practitioner, ${D.research.claims.C} unproven.`;
  showDay(progress()); reminders();
})();
