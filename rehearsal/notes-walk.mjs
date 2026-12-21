// Walks the flight deck inside stage.html with the clicker keys, in a real second window with presenter.html in stage mode,
// and records for every state what the slide shows and what the presenter window shows.
// node notes-walk.mjs <out dir> <from slide> <to slide> [deck|presenter = which window gets the keys] [novideo]
import { spawn } from 'node:child_process';
import { writeFileSync, mkdirSync } from 'node:fs';
const [outDir, from = '9', to = '34', driver = 'deck', novideo = ''] = process.argv.slice(2); mkdirSync(outDir, { recursive: true });
const port = 9361;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, '--hide-scrollbars', '--autoplay-policy=no-user-gesture-required', `--user-data-dir=/tmp/claude-walk-profile-${port}-${Date.now()}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function attach(target) {
  const ws = new WebSocket(target.webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r));
  let id = 0; const pending = new Map(); const errors = [];
  ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text); });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  await send('Runtime.enable'); await send('Page.enable'); await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
  return { send, errors, ev: async x => (await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true })).result?.value,
    key: async k => { for (const type of ['keyDown', 'keyUp']) await send('Input.dispatchKeyEvent', { type, key: k, code: k, windowsVirtualKeyCode: k === 'ArrowRight' ? 39 : 37 }); },
    shot: async name => writeFileSync(`${outDir}/${name}.jpg`, Buffer.from((await send('Page.captureScreenshot', { format: 'jpeg', quality: 70, clip: { x: 0, y: 0, width: 1920, height: 1080, scale: 0.5 } })).data, 'base64')) };
}
const DECK = `(function(){ var d=document.getElementById('deck').contentWindow.document, all=[].slice.call(d.querySelectorAll('.slide')), a=d.querySelector('.slide.active'), s=+(a.dataset.s||0), v=a.querySelector('[data-video] video');
  var t=function(e){return e.textContent.replace(/\\s+/g,' ').trim().slice(0,70)};
  var max=0; [].forEach.call(a.querySelectorAll('[data-step]'),function(e){max=Math.max(max,+e.dataset.step)}); if(a.hasAttribute('data-quiet')) max=0;
  return { n: all.indexOf(a)+1, title: a.dataset.title, step: s, max: max, now: [].filter.call(a.querySelectorAll('[data-step]'),function(e){return +e.dataset.step===s}).map(t),
    video: v&&v.src ? {t:+v.currentTime.toFixed(1), d:+(v.duration||0).toFixed(1), paused:v.paused, ended:v.ended} : null, cap: (a.querySelector('.vcap .vt')||{}).textContent||'' }; })()`;
const PRES = `(function(){ var q=function(i){return document.getElementById(i).textContent.trim()}; var cur=[].map.call(document.querySelectorAll('#notes p'),function(p){ var cs=getComputedStyle(p); return cs.display==='none'?null:p.textContent.replace(/\\s+/g,' ').trim().slice(0,90)}).filter(Boolean);
  return { n: q('n'), title: q('title'), chip: q('steps2'), on: q('onscreen'), shown: cur, up: q('upnext').slice(0,90), next: q('next'), fits: document.querySelector('main').scrollHeight <= document.querySelector('main').clientHeight+1 }; })()`;
try {
  let list; for (let i = 0; i < 40; i++) { try { list = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
  const deck = await attach(list.find(t => t.type === 'page'));
  const pres = await attach(await (await fetch(`http://127.0.0.1:${port}/json/new?http://localhost:4180/presenter.html?stage=1`, { method: 'PUT' })).json()); await sleep(1200);
  await deck.send('Page.bringToFront'); await deck.send('Page.navigate', { url: `http://localhost:4180/stage.html?t=${Date.now()}#f${from}` }); await sleep(4000);
  const drive = driver === 'presenter' ? pres : deck, rows = [];
  const rec = async (label, shots) => { const d = await deck.ev(DECK), p = await pres.ev(PRES); rows.push({ label, d, p });
    const name = `${String(d.n).padStart(2, '0')}-${label}`; if (shots) { await deck.shot(name + '-deck'); }
    console.log(`\n[${d.n}] ${d.title} | ${label} | deck step ${d.step}/${d.max} | presenter: slide ${p.n} "${p.chip}"${String(p.n) !== String(d.n) ? '  <<< SLIDE MISMATCH' : ''}${d.video ? (/^(סרטון|הסרטון נגמר)/.test(p.chip) ? '' : '  <<< CLIP CHIP MISSING') : (d.max && !p.chip.includes('קליק ' + d.step + ' ') ? '  <<< STEP MISMATCH' : '')}${d.video && d.cap && !d.step && !d.video.ended && !p.on.includes(d.cap) ? '  <<< CAPTION MISMATCH' : ''}${d.now.length && !p.on.startsWith('על המסך עכשיו') ? '  <<< ON-SCREEN LINE MISSING' : ''}`);
    if (p.on) console.log('   ON SCREEN LINE:', p.on);
    if (d.video) console.log('   video', JSON.stringify(d.video), '| caption:', d.cap);
    if (d.now.length) console.log('   appears now on slide:', d.now.join(' ¦ '));
    for (const s of p.shown) console.log('   note:', s);
    if (p.up) console.log('   upnext:', p.up); if (!p.fits) console.log('   <<< DOES NOT FIT'); };
  let guard = 0;
  while (guard++ < 200) {
    let d = await deck.ev(DECK); if (d.n > +to) break;
    await sleep(d.title.startsWith('Stage') || d.title.startsWith('What is a gate') ? 9000 : 2200);
    d = await deck.ev(DECK); await rec('s' + d.step, true);
    if (d.video && !novideo) {            // let the clip run to its end, the way it does on stage
      for (let k = 0; k < 140; k++) { const x = await deck.ev(DECK); if (!x.video || x.video.ended || x.video.paused) break; if (k === 14 || k === 30) await rec('clip-mid' + k, k === 14); await sleep(500); }
      await sleep(600); await rec('clip-ended', true);
    }
    let x = await deck.ev(DECK);
    while (x.step < x.max) { await drive.key('ArrowRight'); await sleep(1300); x = await deck.ev(DECK); await rec('s' + x.step, true); }
    await drive.key('ArrowRight'); await sleep(700);
    const y = await deck.ev(DECK); if (y.n === x.n) { console.log('   (did not advance, pressing again)'); await drive.key('ArrowRight'); await sleep(700); }
  }
  writeFileSync(`${outDir}/walk-${driver}.json`, JSON.stringify(rows, null, 1));
  console.log('\nerrors deck:', deck.errors.length, deck.errors.slice(0, 3), '| presenter:', pres.errors.length, pres.errors.slice(0, 3));
} finally { chrome.kill(); }
