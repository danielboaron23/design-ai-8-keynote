// Screenshots of the presenter window (stage mode) next to the real deck, at chosen moments.
// node presenter-pair.mjs <out dir> <f-slide>:<clicks>:<wait ms>[:end] ...   (":end" waits for the clip to end)
import { spawn } from 'node:child_process';
import { writeFileSync, mkdirSync } from 'node:fs';
const [outDir, ...jobs] = process.argv.slice(2); mkdirSync(outDir, { recursive: true });
const port = 9362;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, '--hide-scrollbars', '--autoplay-policy=no-user-gesture-required', `--user-data-dir=/tmp/claude-pair-profile-${port}-${Date.now()}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function attach(target) {
  const ws = new WebSocket(target.webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r));
  let id = 0; const pending = new Map(); const errors = [];
  ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text); });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  await send('Runtime.enable'); await send('Page.enable'); await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
  return { send, errors, ev: async x => (await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true })).result?.value,
    key: async k => { for (const type of ['keyDown', 'keyUp']) await send('Input.dispatchKeyEvent', { type, key: k, code: k, windowsVirtualKeyCode: 39 }); },
    shot: async name => writeFileSync(`${outDir}/${name}.jpg`, Buffer.from((await send('Page.captureScreenshot', { format: 'jpeg', quality: 72, clip: { x: 0, y: 0, width: 1920, height: 1080, scale: 0.5 } })).data, 'base64')) };
}
try {
  let list; for (let i = 0; i < 40; i++) { try { list = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
  const deck = await attach(list.find(t => t.type === 'page'));
  const pres = await attach(await (await fetch(`http://127.0.0.1:${port}/json/new?http://localhost:4180/presenter.html?stage=1`, { method: 'PUT' })).json()); await sleep(1000);
  await deck.send('Page.bringToFront'); await deck.send('Page.navigate', { url: `http://localhost:4180/stage.html?t=${Date.now()}#f1` }); await sleep(3000);
  for (const job of jobs) {
    const [n, clicks, wait, end] = job.split(':');
    await deck.ev(`location.hash = '#f${n}'`); await sleep(+wait);
    for (let c = 0; c < +clicks; c++) { await deck.key('ArrowRight'); await sleep(1200); }
    if (end) for (let k = 0; k < 160; k++) { const done = await deck.ev(`(function(){var v=document.getElementById('deck').contentWindow.document.querySelector('.slide.active [data-video] video');return !v||v.ended})()`); if (done) break; await sleep(500); }
    await sleep(500);
    const name = `f${n}-c${clicks}${end ? '-end' : ''}`;
    await deck.shot(name + '-deck'); await pres.send('Page.bringToFront'); await sleep(250); await pres.shot(name + '-pres'); await deck.send('Page.bringToFront');
    console.log(name, await pres.ev(`document.getElementById('steps2').textContent + ' | ' + document.getElementById('onscreen').textContent + ' | fs ' + document.body.dataset.fs`));
  }
  console.log('errors deck:', deck.errors.length, deck.errors.slice(0, 3), '| presenter:', pres.errors.length, pres.errors.slice(0, 3));
} finally { chrome.kill(); }
