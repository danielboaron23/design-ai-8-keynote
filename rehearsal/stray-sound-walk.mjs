// Stray-sound walk (6.12.2026). The whole show, opening slide 1 to flight slide 40, driven from the presenter view
// (the path that sends "next" to every open deck), with two forgotten copies open: a deck on its own and an older stage.html.
// Checks, after every press: only the show moves; the meeting clip (the only clip with sound) plays only in the show
// and only on its own slide; the presenter view shows the show's slide; no script errors anywhere.
// Also open: a copy with OLDER code on the same address (the public copy in _share-vercel/, which still listens on the old channel).
// At the end it tries to break the clip guard on purpose: starts the meeting clip off its slide in the show (must stop at once),
// and sends the forgotten deck to the clip's slide (must have no sound, because it is neither the show nor the window in front).
// node rehearsal/stray-sound-walk.mjs <scratch dir> [base url] [path of an older-code copy, '' to skip]
import { spawn } from 'node:child_process';
import { mkdirSync, writeFileSync } from 'node:fs';
const [outDir, base = 'http://localhost:4180', stalePath = '_share-vercel/index.html'] = process.argv.slice(2); mkdirSync(outDir, { recursive: true });
const port = 9371, CLIP = 'v1-meeting.mp4', CLIP_SLIDE = 14;   // 12.12: the room slide came in before it
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, '--hide-scrollbars',
  '--autoplay-policy=no-user-gesture-required', `--user-data-dir=${outDir}/profile-${Date.now()}`, '--window-size=1920,1080', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function attach(target, name) {
  const ws = new WebSocket(target.webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r));
  let id = 0; const pending = new Map(); const errors = [];
  ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
    if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error' && !/favicon/.test(m.params.entry.url || '')) errors.push(m.params.entry.text + ' ' + (m.params.entry.url || '')); });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  await send('Runtime.enable'); await send('Page.enable'); await send('Log.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
  return { name, send, errors, go: url => send('Page.navigate', { url }),
    ev: async x => (await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true })).result?.value,
    key: async k => { for (const type of ['keyDown', 'keyUp']) await send('Input.dispatchKeyEvent', { type, key: k, code: k, windowsVirtualKeyCode: k === 'ArrowRight' ? 39 : 37 }); } };
}
const newPage = async name => attach(await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' })).json(), name);
// where a page is, and whether the meeting clip is playing in it right now / has ever played in it
const where = framed => `(function(){ try { var w=${framed ? "document.getElementById('deck').contentWindow" : 'window'}, d=w.document;
  var v=[].slice.call(d.querySelectorAll('video')).filter(function(x){return (x.currentSrc||x.getAttribute('src')||'').indexOf('${CLIP}')>=0})[0];
  var a=d.querySelector('.slide.active'), st=a ? +(a.dataset.s||a.dataset.step||0) : 0;
  return { deck: /opening/.test(w.location.pathname)?'o':'f', n: parseInt(w.location.hash.slice(1),10)||1, step: st,
    clipOn: !!(v && !v.paused && !v.muted), clipPlayed: v ? v.played.length : 0 }; } catch(e){ return { err: String(e) }; } })()`;
const PRES = `(function(){ var q=function(i){var e=document.getElementById(i);return e?e.textContent.trim():''}; return { n: q('n'), title: q('title') }; })()`;
const LAST = ((await (await fetch(base + '/index.html')).text()).match(/<section class="slide/g) || []).length;   // the flight deck's last slide, counted from the deck itself
const fails = [], log = [];
const fail = m => { fails.push(m); console.log('  <<< FAIL', m); };
try {
  let list; for (let i = 0; i < 40; i++) { try { list = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
  const lone = await attach(list.find(t => t.type === 'page'), 'forgotten deck');
  const old = await newPage('forgotten stage'), stale = stalePath ? await newPage('older-code copy') : null, pres = await newPage('presenter'), show = await newPage('show');
  // the forgotten copies first, a few slides before the meeting clip, the way they would have been left open
  await lone.go(`${base}/index.html#10`); await old.go(`${base}/stage.html#f12`); if (stale) await stale.go(`${base}/${stalePath}#10`); await sleep(2500);
  if (stale) { await stale.key('ArrowRight'); await sleep(900); await stale.key('ArrowLeft'); await sleep(900); }
  await lone.key('ArrowRight'); await sleep(900); await lone.key('ArrowLeft'); await sleep(900);   // someone used that tab once: it is allowed to play sound, and it took the lead
  const lone0 = await lone.ev(where(false)), old0 = await old.ev(where(true)), stale0 = stale ? await stale.ev(where(false)) : null;
  await pres.go(`${base}/presenter.html?stage=1`); await sleep(1200);
  await show.go(`${base}/stage.html#o1`); await show.send('Page.bringToFront'); await sleep(3500);
  console.log('start | forgotten deck', JSON.stringify(lone0), '| forgotten stage', JSON.stringify(old0));
  let clipSeenOnShow = 0, presses = 0, atEnd = 0, mism = 0, last = '';
  while (presses < 320 && atEnd < 3) {
    await pres.key('ArrowRight'); presses++;
    await sleep(650);
    for (let k = 0; k < 2; k++) {   // two looks per press, so a clip that starts late is still seen
      const s = await show.ev(where(true)), l = await lone.ev(where(false)), o = await old.ev(where(true)), p = await pres.ev(PRES);
      if (!s || s.err) { await sleep(700); continue; }   // the frame is between the opening and the flight
      const here = s.deck + s.n + '.' + s.step;
      if (here !== last) { last = here; log.push({ presses, show: s, lone: l, old: o, pres: p }); }
      if (l.clipOn) fail(`press ${presses}: the meeting clip is playing in the forgotten deck (it is on slide ${l.n}) while the show is on ${here}`);
      if (o.clipOn) fail(`press ${presses}: the meeting clip is playing in the forgotten stage while the show is on ${here}`);
      if (stale) { const t = await stale.ev(where(false)); if (t.clipOn) fail(`press ${presses}: the meeting clip is playing in the older-code copy while the show is on ${here}`); if (t.n !== stale0.n || t.step !== stale0.step) fail(`press ${presses}: the older-code copy moved to slide ${t.n}`); }
      if (l.n !== lone0.n || l.step !== lone0.step) fail(`press ${presses}: the forgotten deck moved to slide ${l.n} step ${l.step}`);
      if (o.n !== old0.n || o.deck !== old0.deck || o.step !== old0.step) fail(`press ${presses}: the forgotten stage moved to ${o.deck}${o.n} step ${o.step}`);
      if (s.clipOn && !(s.deck === 'f' && s.n === CLIP_SLIDE)) fail(`press ${presses}: the meeting clip is playing in the show on ${here}, not on its slide`);
      if (s.clipOn) clipSeenOnShow++;
      if (k === 1 && String(parseInt(p.n, 10)) !== String(s.n)) { mism++; console.log(`  presenter shows "${p.n}" while the show is on ${here}`); }
      if (k === 0) await sleep(450);
    }
    const s = await show.ev(where(true)); if (s && s.deck === 'f' && s.n === LAST) atEnd++;
    if (presses % 20 === 0) console.log(`press ${presses}: show on ${last}`);
  }
  const lEnd = await lone.ev(where(false)), oEnd = await old.ev(where(true)), sEnd = await show.ev(where(true));
  if (!(sEnd.deck === 'f' && sEnd.n === LAST)) fail(`the show stopped on ${sEnd.deck}${sEnd.n}, not on the last slide`);
  if (lEnd.clipPlayed) fail('the meeting clip was played at some point in the forgotten deck');
  if (oEnd.clipPlayed) fail('the meeting clip was played at some point in the forgotten stage');
  if (!clipSeenOnShow) fail('the meeting clip was never seen playing in the show on its own slide');
  if (mism) fail(`the presenter view showed another slide number ${mism} time(s)`);
  if (stale) { const t = await stale.ev(where(false)); if (t.clipPlayed) fail('the meeting clip was played at some point in the older-code copy'); console.log(`older-code copy: slide ${t.n} (started ${stale0.n}), clip played ${t.clipPlayed}`); }
  // ---- the clip guard, attacked on purpose ----
  const CLIPV = "[].slice.call(d.querySelectorAll('video')).filter(function(x){return (x.currentSrc||x.getAttribute('src')||'').indexOf('" + CLIP + "')>=0})[0]";
  const g1 = await show.ev(`(async function(){ var d=document.getElementById('deck').contentWindow.document, v=${CLIPV}; if(!v) return {err:'no clip element'}; v.muted=false; try{ await v.play(); }catch(e){} await new Promise(function(r){setTimeout(r,500)}); return { paused: v.paused }; })()`);
  console.log('guard 1 · the clip started by force in the show, on slide 40:', JSON.stringify(g1));
  if (!g1 || g1.err || !g1.paused) fail('guard 1: a clip started off its slide kept playing');
  const g2 = await lone.ev(`(async function(){ var d=document; window.deck.show(${CLIP_SLIDE - 1}, false); await new Promise(function(r){setTimeout(r,1500)}); var v=${CLIPV}; if(!v) return {err:'no clip element'}; var r={ paused: v.paused, muted: v.muted, focus: document.hasFocus(), hidden: document.hidden }; v.pause(); return r; })()`);
  console.log('guard 2 · the forgotten deck sent to the clip slide:', JSON.stringify(g2));
  if (!g2 || g2.err || (!g2.paused && !g2.muted)) fail('guard 2: the clip played with sound in a copy that is neither the show nor in front');
  for (const pg of [show, pres, lone, old]) if (pg.errors.length) fail(`${pg.name}: ${pg.errors.length} error(s): ${pg.errors.slice(0, 2).join(' | ')}`);
  writeFileSync(`${outDir}/stray-sound-walk.json`, JSON.stringify({ presses, states: log.length, fails, log }, null, 1));
  console.log(`\npresses ${presses} | states of the show ${log.length} | show ended on ${sEnd.deck}${sEnd.n} | meeting clip seen playing on its slide: ${clipSeenOnShow > 0}`);
  console.log(`forgotten deck: slide ${lEnd.n} (started ${lone0.n}), clip played ${lEnd.clipPlayed} | forgotten stage: ${oEnd.deck}${oEnd.n} (started ${old0.deck}${old0.n}), clip played ${oEnd.clipPlayed}`);
  console.log(fails.length ? `FAILED: ${fails.length}` : 'PASSED: no stray sound, only the show moved, no errors');
} finally { chrome.kill(); }
