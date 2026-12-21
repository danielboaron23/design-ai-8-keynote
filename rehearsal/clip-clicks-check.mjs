// After the footers under the clips were removed (6.12.2026): on every clip slide one press goes on to the next slide and one press back
// returns to the slide before, with no silent click in between; and on one clip that is left to run to its end the presenter view moves
// to the "after the clip" notes by itself. node rehearsal/clip-clicks-check.mjs <scratch dir>
import { spawn } from 'node:child_process';
import { mkdirSync, writeFileSync } from 'node:fs';
const [outDir, base = 'http://localhost:4180'] = process.argv.slice(2); mkdirSync(outDir, { recursive: true });
const port = 9381;
// which slides hold a clip, read from the deck itself (the illustration of /ship keeps its own visible clicks, so it is not in the list)
const SECS = (await (await fetch(base + '/index.html')).text()).match(/<section class="slide[\s\S]*?<\/section>/g);
const CLIPS = SECS.map((x, k) => /data-video=/.test(x) && !/V7a/.test(x) ? k + 1 : 0).filter(Boolean), FULL = SECS.findIndex(x => /data-title="V3 · Three directions/.test(x)) + 1;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, '--hide-scrollbars',
  '--autoplay-policy=no-user-gesture-required', `--user-data-dir=${outDir}/profile-${Date.now()}`, '--window-size=1920,1080', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function attach(target) {
  const ws = new WebSocket(target.webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r));
  let id = 0; const pending = new Map(); const errors = [];
  ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text); });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  await send('Runtime.enable'); await send('Page.enable'); await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
  return { send, errors, go: url => send('Page.navigate', { url }),
    ev: async x => (await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true })).result?.value,
    key: async k => { for (const type of ['keyDown', 'keyUp']) await send('Input.dispatchKeyEvent', { type, key: k, code: k, windowsVirtualKeyCode: k === 'ArrowRight' ? 39 : 37 }); },
    shot: async name => writeFileSync(`${outDir}/${name}.jpg`, Buffer.from((await send('Page.captureScreenshot', { format: 'jpeg', quality: 80 })).data, 'base64')) };
}
const AT = `(function(){ var d=document.getElementById('deck').contentWindow.document, all=[].slice.call(d.querySelectorAll('.slide')), a=d.querySelector('.slide.active'), v=a.querySelector('[data-video] video'), f=a.querySelector('.vfoot');
  var vis=f ? [].filter.call(f.querySelectorAll('*'),function(e){return e.children.length===0 && e.textContent.trim() && e.getClientRects().length}).map(function(e){return e.textContent.trim()}).join(' ') : '';
  return { n: all.indexOf(a)+1, step: +(a.dataset.s||0), under: vis, ended: v ? v.ended : null, box: v ? Math.round(v.getBoundingClientRect().width) : 0 }; })()`;
const PRES = `(function(){ var q=function(i){var e=document.getElementById(i);return e?e.textContent.trim():''}; return { n: q('n'), chip: q('steps2'), on: q('onscreen'), notes: [].map.call(document.querySelectorAll('#notes p'),function(p){return getComputedStyle(p).display==='none'?'':p.textContent.trim().slice(0,60)}).filter(Boolean) }; })()`;
const fails = []; const fail = m => { fails.push(m); console.log('  <<< FAIL', m); };
try {
  let list; for (let i = 0; i < 40; i++) { try { list = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
  const show = await attach(list.find(t => t.type === 'page'));
  const pres = await attach(await (await fetch(`http://127.0.0.1:${port}/json/new?${base}/presenter.html?stage=1`, { method: 'PUT' })).json()); await sleep(1000);
  for (const k of CLIPS) {
    await show.go(`${base}/stage.html?t=${Date.now()}#f${k}`); await show.send('Page.bringToFront'); await sleep(2600);
    const a = await show.ev(AT); if (a.n !== k) fail(`slide ${k}: opened on ${a.n}`);
    
    await show.key('ArrowRight'); await sleep(900); const b = await show.ev(AT);
    if (b.n !== k + 1) fail(`slide ${k}: one press forward landed on slide ${b.n} step ${b.step}, not on ${k + 1}`);
    await show.key('ArrowLeft'); await sleep(900); let c = await show.ev(AT), backs = 1;
    while (c.n === k + 1 && backs < 6) { await show.key('ArrowLeft'); await sleep(900); c = await show.ev(AT); backs++; }   // the slide after may have clicks of its own to undo
    if (c.n !== k) fail(`slide ${k}: going back from ${k + 1} landed on ${c.n}`);
    await show.key('ArrowLeft'); await sleep(900); const d = await show.ev(AT);
    if (d.n !== k - 1) fail(`slide ${k}: one press back landed on slide ${d.n} step ${d.step}, not on ${k - 1}`);
    console.log(`slide ${k}: clip ${a.box}px wide | under the clip: "${a.under}" | forward -> ${b.n} | back -> ${d.n}`);
  }
  // one clip to its end: the presenter view moves to the after-the-clip notes without a press
  await show.go(`${base}/stage.html?t=${Date.now()}#f${FULL}`); await show.send('Page.bringToFront'); await sleep(3000);
  const p0 = await pres.ev(PRES); let s = await show.ev(AT), waited = 0;
  while (!s.ended && waited < 90) { await sleep(1000); waited++; s = await show.ev(AT); }
  await sleep(800); const p1 = await pres.ev(PRES); s = await show.ev(AT); await show.shot(FULL + '-ended');
  console.log(`slide ${FULL} to its end (${waited}s): step ${s.step} | presenter during: ${JSON.stringify(p0.notes)} | presenter after: chip "${p1.chip}", on screen "${p1.on}", notes ${JSON.stringify(p1.notes)}`);
  if (!s.ended) fail('the clip did not end'); if (s.under) fail('text is showing under the clip: ' + s.under);
  if (JSON.stringify(p0.notes) === JSON.stringify(p1.notes)) fail('the presenter notes did not change when the clip ended');
  await show.key('ArrowRight'); await sleep(900); const e = await show.ev(AT); if (e.n !== FULL + 1) fail(`after the clip ended one press landed on ${e.n}`);
  for (const [nm, pg] of [['show', show], ['presenter', pres]]) if (pg.errors.length) fail(`${nm}: ${pg.errors.length} error(s): ${pg.errors[0]}`);
  console.log(fails.length ? `FAILED: ${fails.length}` : 'PASSED: one press forward and one back on every clip slide, nothing under the clips, notes follow the clip');
} finally { chrome.kill(); }
