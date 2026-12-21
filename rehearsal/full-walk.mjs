// The whole show forward with the clicker key in the deck window (opening slide 1 to the flight's last slide, every click),
// then all the way back with the back key. Checks: every forward press moves exactly one click or one slide and never skips;
// every back press moves back and never forward; the show ends where it started; the presenter view follows on every press, with notes on show;
// no sound from the meeting clip anywhere but its own slide; no script errors.   node rehearsal/full-walk.mjs <scratch dir> [base]   (written 7.12.2026)
import { spawn } from 'node:child_process';
import { mkdirSync, writeFileSync } from 'node:fs';
const [outDir, base = 'http://localhost:4180'] = process.argv.slice(2); mkdirSync(outDir, { recursive: true });
const port = 9391, CLIP = 'v1-meeting.mp4', CLIP_SLIDE = 14;   // 12.12: the room slide came in before it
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
// where the show is: which deck, which slide, which click; is any clip making sound; is anything broken on the slide (an image that did not load)
// only these two files carry a sound track (checked with ffmpeg, 7.12.2026); the other clips are silent, so they cannot be heard even when they play unmuted
const SHOW = `(function(){ var SOUND=['v1-meeting.mp4','captain-wave.mp4']; try { var w=document.getElementById('deck').contentWindow, d=w.document, a=d.querySelector('.slide.active'); if(!a) return {err:'no active slide'};
  var all=[].slice.call(d.querySelectorAll('section.slide')), vids=[].slice.call(d.querySelectorAll('video'));
  var loud=vids.filter(function(v){return !v.paused && !v.muted && v.volume>0}).map(function(v){return (v.currentSrc||'').split('/').pop()}).filter(function(f){return SOUND.indexOf(f)>=0});
  var broken=[].slice.call(a.querySelectorAll('img')).filter(function(i){return i.complete && i.naturalWidth===0 && i.getAttribute('src')}).map(function(i){return i.getAttribute('src')});
  var verr=[].slice.call(a.querySelectorAll('video')).filter(function(v){return v.error}).map(function(v){return (v.currentSrc||'').split('/').pop()+' code '+v.error.code});
  var st = a.dataset.s!==undefined ? +a.dataset.s : +(a.dataset.step||0);
  return { deck: /opening/.test(w.location.pathname)?'o':'f', n: all.indexOf(a)+1, step: st, title: a.dataset.title||'', loud: loud, broken: broken, verr: verr,
    over: d.documentElement.scrollWidth>d.documentElement.clientWidth+2 || a.scrollLeft!==0 || a.scrollTop!==0 }; } catch(e){ return { err: String(e) }; } })()`;
const PRES = `(function(){ var q=function(i){var e=document.getElementById(i);return e?e.textContent.trim():''};
  var shown=[].map.call(document.querySelectorAll('#notes p'),function(p){ return getComputedStyle(p).display==='none'?null:p.textContent.replace(/\\s+/g,' ').trim()}).filter(Boolean);
  var m=document.querySelector('main'); return { n: q('n'), title: q('title'), chip: q('steps2'), notes: shown.length, words: shown.join(' ').split(' ').length, first: (shown[0]||'').slice(0,60), fits: !m || m.scrollHeight<=m.clientHeight+1 }; })()`;
const fails = [], fail = m => { fails.push(m); console.log('  <<< FAIL', m); };
const pos = s => (s.deck === 'o' ? 0 : 1000) + s.n + s.step / 100;
try {
  let list; for (let i = 0; i < 40; i++) { try { list = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
  const show = await attach(list.find(t => t.type === 'page'), 'show');
  const pres = await attach(await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' })).json(), 'presenter');
  await pres.go(`${base}/presenter.html?stage=1`); await sleep(1200);
  await show.go(`${base}/stage.html#o1`); await show.send('Page.bringToFront'); await sleep(3500);
  const read = async () => { for (let k = 0; k < 8; k++) { const s = await show.ev(SHOW); if (s && !s.err) return s; await sleep(500); } return await show.ev(SHOW); };
  const fwd = [], back = [], noNotes = [], noFit = [];
  let s = await read(), stuck = 0, presses = 0;
  const look = async (dir, list) => { const p = await pres.ev(PRES), here = s.deck + s.n + '.' + s.step;
    if (String(parseInt(p.n, 10)) !== String(s.n)) fail(`${dir} ${here}: the presenter view shows slide "${p.n}"`);
    if (!p.notes) { noNotes.push(dir + ' ' + here + ' ' + s.title); }
    if (!p.fits) noFit.push(dir + ' ' + here);
    if (s.loud.length && !(s.deck === 'f' && s.n === CLIP_SLIDE)) fail(`${dir} ${here}: sound is playing from ${s.loud.join(',')}`);
    if (s.broken.length) fail(`${dir} ${here}: image did not load: ${s.broken.join(', ')}`);
    if (s.verr.length) fail(`${dir} ${here}: clip error: ${s.verr.join(', ')}`);
    if (s.over) fail(`${dir} ${here}: the slide is scrolled or wider than the stage`);
    list.push({ ...s, pres: p }); };
  await look('forward', fwd);
  while (presses < 400 && stuck < 3) {
    const before = s; await show.key('ArrowRight'); presses++; await sleep(750); s = await read();
    if (!s || s.err) { fail('forward: the show did not answer: ' + JSON.stringify(s)); break; }
    if (pos(s) === pos(before)) { stuck++; continue; } stuck = 0;
    if (pos(s) < pos(before)) fail(`forward press ${presses}: went back from ${before.deck}${before.n}.${before.step} to ${s.deck}${s.n}.${s.step}`);
    const sameSlide = s.deck === before.deck && s.n === before.n;
    if (sameSlide && s.step !== before.step + 1) fail(`forward press ${presses}: skipped a click on ${s.deck}${s.n} (${before.step} to ${s.step})`);
    if (!sameSlide && !(s.deck === before.deck ? s.n === before.n + 1 : (before.deck === 'o' && s.deck === 'f' && s.n === 1))) fail(`forward press ${presses}: skipped from ${before.deck}${before.n} to ${s.deck}${s.n}`);
    await look('forward', fwd);
    if (presses % 25 === 0) console.log(`forward press ${presses}: ${s.deck}${s.n}.${s.step}`);
  }
  const end = s; console.log(`forward: ${presses} presses, ${fwd.length} states, ended on ${end.deck}${end.n}.${end.step} "${end.title}"`);
  let bp = 0; stuck = 0;
  while (bp < 400 && stuck < 3) {
    const before = s; await show.key('ArrowLeft'); bp++; await sleep(750); s = await read();
    if (!s || s.err) { fail('back: the show did not answer: ' + JSON.stringify(s)); break; }
    if (pos(s) === pos(before)) { stuck++; continue; } stuck = 0;
    if (pos(s) > pos(before)) fail(`back press ${bp}: went forward from ${before.deck}${before.n}.${before.step} to ${s.deck}${s.n}.${s.step}`);
    if (!(s.deck === before.deck && (s.n === before.n || s.n === before.n - 1)) && !(before.deck === 'f' && before.n === 1 && s.deck === 'o')) fail(`back press ${bp}: jumped from ${before.deck}${before.n} to ${s.deck}${s.n}`);
    await look('back', back);
    if (bp % 25 === 0) console.log(`back press ${bp}: ${s.deck}${s.n}.${s.step}`);
  }
  console.log(`back: ${bp} presses, ${back.length} states, ended on ${s.deck}${s.n}.${s.step} "${s.title}"`);
  if (!(s.deck === 'o' && s.n === 1)) fail(`the walk back ended on ${s.deck}${s.n}, not on the first slide of the opening`);
  const slidesSeen = new Set(fwd.map(x => x.deck + x.n));
  for (const pg of [show, pres]) if (pg.errors.length) fail(`${pg.name}: ${pg.errors.length} error(s): ${pg.errors.slice(0, 3).join(' | ')}`);
  if (noNotes.length) fail(`no notes in the presenter view on: ${noNotes.join(' ; ')}`);
  console.log(`slides seen going forward: ${slidesSeen.size} | states with notes in the presenter view: ${fwd.length - noNotes.filter(x => x.startsWith('forward')).length}/${fwd.length} | notes that do not fit the presenter window: ${noFit.length ? noFit.join(', ') : 'none'}`);
  writeFileSync(`${outDir}/backwalk.json`, JSON.stringify({ fwd, back, fails }, null, 1));
  console.log(fails.length ? `FAILED: ${fails.length}` : 'PASSED: forward and back, one step per press, presenter follows with notes, no stray sound, no broken image or clip, no errors');
} finally { chrome.kill(); }
