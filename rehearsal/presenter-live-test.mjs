// Two real windows in one browser: stage.html (opening, then flight) and presenter.html in stage mode. Presses the clicker keys in the
// deck window and reads what the presenter window shows. node presenter-live-test.mjs <out dir>
import { spawn } from 'node:child_process';
import { writeFileSync, mkdirSync } from 'node:fs';
const outDir = process.argv[2]; mkdirSync(outDir, { recursive: true });
const port = 9353;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, '--hide-scrollbars', '--autoplay-policy=no-user-gesture-required', `--user-data-dir=/tmp/claude-live-profile-${port}-${Date.now()}`, 'about:blank'], { stdio: 'ignore' });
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
    shot: async name => writeFileSync(`${outDir}/${name}.jpg`, Buffer.from((await send('Page.captureScreenshot', { format: 'jpeg', quality: 80 })).data, 'base64')) };
}
try {
  let list; for (let i = 0; i < 40; i++) { try { list = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
  const deck = await attach(list.find(t => t.type === 'page'));
  const t2 = await (await fetch(`http://127.0.0.1:${port}/json/new?http://localhost:4180/presenter.html?stage=1`, { method: 'PUT' })).json();
  const pres = await attach(t2); await sleep(1200);
  await deck.send('Page.navigate', { url: 'http://localhost:4180/stage.html?t=' + Date.now() }); await sleep(3500);
  const read = () => pres.ev(`(function(){ var b=document.body, m=document.querySelector('main'); return { slide: document.getElementById('n').textContent + ' ' + document.getElementById('of').textContent, clock: document.getElementById('elapsed').textContent, target: document.getElementById('at').textContent, delta: document.getElementById('delta').textContent, steps: document.getElementById('steps2').textContent, next: document.getElementById('next').textContent + ' ' + document.getElementById('nextAt').textContent, notesChars: document.getElementById('notes').textContent.length, fs: Math.round(parseFloat(getComputedStyle(b).getPropertyValue('--fs'))), over: b.classList.contains('over'), fits: m.scrollHeight <= m.clientHeight + 1, stage: b.classList.contains('stage') }; })()`);
  const log = [];
  log.push(['start', await read()]);
  await deck.key('ArrowRight'); await sleep(1500); log.push(['opening 2', await read()]); await pres.shot('1-opening-2');
  for (let i = 0; i < 8; i++) { await deck.key('ArrowRight'); await sleep(350); }
  await sleep(600); log.push(['opening 10', await read()]);
  await deck.key('ArrowRight'); await sleep(600); log.push(['opening 10 + click', await read()]); await pres.shot('2-opening-10-click');
  await deck.ev(`location.hash = '#o18'`); await sleep(1500); log.push(['opening 18', await read()]);
  await deck.key('ArrowRight'); await sleep(4500); log.push(['flight 1', await read()]);
  await deck.ev(`location.hash = '#f6'`); await sleep(1800); log.push(['flight 6', await read()]);
  await deck.key('ArrowRight'); await sleep(700); log.push(['flight 6 + click', await read()]); await pres.shot('3-flight-6-click');
  for (const [n, r] of log) console.log(n, JSON.stringify(r));
  console.log('errors deck:', deck.errors.length, deck.errors.slice(0, 2), '| presenter:', pres.errors.length, pres.errors.slice(0, 2));
} finally { chrome.kill(); }
