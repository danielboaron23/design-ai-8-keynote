// One slide, every click of it, at full stage size (1920x1080). node rehearsal/slideshot.mjs <slide number> <out prefix> [base url] [wait ms]
import { spawn } from 'node:child_process';
import { writeFileSync } from 'node:fs';
const [n, out, base = 'http://localhost:4180/index.html', wait = '2600'] = process.argv.slice(2);
const port = 9377;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, '--hide-scrollbars', '--autoplay-policy=no-user-gesture-required', `--user-data-dir=/tmp/claude-shot-profile-${port}`, '--window-size=1920,1080', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
try {
  let t; for (let i = 0; i < 40; i++) { try { t = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
  const ws = new WebSocket(t.find(x => x.type === 'page').webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r));
  let id = 0; const pending = new Map(); const errors = [];
  ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
    if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error' && !/favicon/.test(m.params.entry.url || '')) errors.push(m.params.entry.text + ' ' + (m.params.entry.url || '')); });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  const ev = async x => (await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true })).result?.value;
  await send('Runtime.enable'); await send('Log.enable'); await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
  await send('Page.navigate', { url: `${base}#${n}` }); await sleep(+wait + 1500);
  const steps = await ev(`(function(){ var sl=document.querySelectorAll('section.slide')[${n - 1}], m=0; sl.querySelectorAll('[data-step]').forEach(function(e){ m=Math.max(m,+e.dataset.step); }); return sl.hasAttribute('data-quiet')?0:m; })()`);
  for (let s = 0; s <= steps; s++) {
    if (s) { for (const type of ['keyDown', 'keyUp']) await send('Input.dispatchKeyEvent', { type, key: 'ArrowRight', code: 'ArrowRight', windowsVirtualKeyCode: 39 }); await sleep(+wait); }
    const shot = await send('Page.captureScreenshot', { format: 'jpeg', quality: 88 });
    writeFileSync(`${out}-${s}.jpg`, Buffer.from(shot.data, 'base64'));
    console.log(`${out}-${s}.jpg`, await ev(`location.hash + ' s=' + (document.querySelector('.slide.active').dataset.s||'')`));
  }
  console.log(errors.length ? 'ERRORS: ' + errors.join(' | ') : 'no errors');
} finally { chrome.kill(); }
