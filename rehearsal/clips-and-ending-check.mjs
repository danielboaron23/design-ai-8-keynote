// 1) every clip slide of the talk, through the stage file: arrive from the slide before with the clicker key, wait for the clip to end, read what the clip and the presenter view did.
// 2) the ending: team slide -> walkers -> thank-you -> handshake -> QR, with a picture of each.   node clips-and-ending.mjs <out dir>
import { spawn } from 'node:child_process';
import { mkdirSync, writeFileSync } from 'node:fs';
const [outDir, base = 'http://localhost:4180'] = process.argv.slice(2); mkdirSync(outDir, { recursive: true });
const port = 9399;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, '--hide-scrollbars',
  '--autoplay-policy=no-user-gesture-required', `--user-data-dir=${outDir}/profile-ce-${Date.now()}`, '--window-size=1920,1080', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function attach(target) {
  const ws = new WebSocket(target.webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r));
  let id = 0; const pending = new Map(); const errors = [];
  ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
    if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error' && !/favicon/.test(m.params.entry.url || '')) errors.push(m.params.entry.text + ' ' + (m.params.entry.url || '')); });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  await send('Runtime.enable'); await send('Page.enable'); await send('Log.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
  return { send, errors, go: url => send('Page.navigate', { url }),
    ev: async x => (await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true })).result?.value,
    shot: async name => { const r = await send('Page.captureScreenshot', { format: 'jpeg', quality: 80 }); writeFileSync(`${outDir}/${name}.jpg`, Buffer.from(r.data, 'base64')); },
    key: async k => { for (const type of ['keyDown', 'keyUp']) await send('Input.dispatchKeyEvent', { type, key: k, code: k, windowsVirtualKeyCode: k === 'ArrowRight' ? 39 : 37 }); } };
}
const STATE = `(function(){ try { var w=document.getElementById('deck').contentWindow, d=w.document, a=d.querySelector('.slide.active'); var all=[].slice.call(d.querySelectorAll('section.slide'));
  var v=a.querySelector('[data-video] video') || a.querySelector('video'); var st = a.dataset.s!==undefined ? +a.dataset.s : 0;
  return { n: all.indexOf(a)+1, step: st, clip: v ? (v.currentSrc||'').split('/').pop() : null, t: v ? +v.currentTime.toFixed(1) : null, dur: v && v.duration ? +v.duration.toFixed(1) : null, ended: v ? v.ended : null, paused: v ? v.paused : null, err: v && v.error ? v.error.code : 0, muted: v ? v.muted : null }; } catch(e){ return { err:String(e) }; } })()`;
const PRES = `(function(){ var shown=[].map.call(document.querySelectorAll('#notes p'),function(p){ return getComputedStyle(p).display==='none'?null:p.textContent.replace(/\\s+/g,' ').trim()}).filter(Boolean); var q=function(i){var e=document.getElementById(i);return e?e.textContent.trim():''}; return { n: q('n'), first: (shown[0]||'').slice(0,46), lines: shown.length }; })()`;
const fails = [];
try {
  let list; for (let i = 0; i < 40; i++) { try { list = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
  const show = await attach(list.find(t => t.type === 'page'));
  const pres = await attach(await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' })).json());
  await pres.go(`${base}/presenter.html?stage=1`); await sleep(1000);
  async function arrive(from, to){ await show.go('about:blank'); await show.go(`${base}/stage.html#f${from}`); await show.send('Page.bringToFront'); await sleep(3000);
    for (let k = 0; k < 12; k++){ const s = await show.ev(STATE); if (s.n === to) return; await show.key('ArrowRight'); await sleep(700); } }
  for (const n of [14, 16, 18, 20, 22, 24, 26, 28, 31, 34]) {
    await arrive(n - 1, n); await sleep(1500);
    const a = await show.ev(STATE), pa = await pres.ev(PRES);
    let s = a; for (let k = 0; k < 60 && !(s.ended || (s.dur && s.t >= s.dur - 0.3 && s.paused)); k++){ await sleep(1000); s = await show.ev(STATE); }
    await sleep(1200); const pe = await pres.ev(PRES); s = await show.ev(STATE);
    const ok = a.n === n && a.clip && !a.err && a.t > 0 && (s.ended || s.t >= s.dur - 0.5) && pa.lines > 0 && pe.lines > 0;
    if (!ok) fails.push('clip slide ' + n);
    console.log((ok ? 'ok   ' : 'FAIL ') + n, a.clip, `starts playing at ${a.t}s of ${s.dur}s, ended ${s.ended}, at ${s.t}s | presenter during: "${pa.first}" | after: "${pe.first}"`);
    await show.key('ArrowRight'); await sleep(900); const nx = await show.ev(STATE); if (nx.n !== n + 1){ fails.push('after clip ' + n + ' the next press went to ' + nx.n); console.log('  FAIL next press went to', nx.n, 'step', nx.step); }
  }
  console.log('--- the ending');
  await arrive(36, 37); await sleep(1500); await show.key('ArrowRight'); await sleep(1500); let s = await show.ev(STATE); console.log('team slide after its click', JSON.stringify({ n: s.n, step: s.step })); await show.shot('end-1-team');
  await show.key('ArrowRight'); await sleep(9000); s = await show.ev(STATE); console.log('walkers / They lead', JSON.stringify({ n: s.n, step: s.step })); await show.shot('end-2-lead');
  for (let k = 0; k < 6; k++){ await show.key('ArrowRight'); await sleep(4500); s = await show.ev(STATE); const p = await pres.ev(PRES); console.log(`press ${k + 1}:`, JSON.stringify({ n: s.n, step: s.step }), '| presenter:', p.n, p.first); await show.shot(`end-${k + 3}-f${s.n}-s${s.step}`); }
  console.log(fails.length ? 'FAILED: ' + fails.join('; ') : 'ALL OK', '| errors:', JSON.stringify(show.errors.concat(pres.errors)));
} finally { chrome.kill(); }
