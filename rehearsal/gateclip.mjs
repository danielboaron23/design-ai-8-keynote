// Records one slide of the local deck as a short clip: frames through Chrome's debugging port, with the clicks pressed at given times.
// node gateclip.mjs <url#slide> <out dir> <seconds> <click at s,...>
import { spawn } from 'node:child_process';
import { writeFileSync, mkdirSync } from 'node:fs';
const [url, outDir, secs, clicks] = [process.argv[2], process.argv[3], +process.argv[4], (process.argv[5] || '').split(',').filter(Boolean).map(Number)];
const port = 9347;
mkdirSync(outDir, { recursive: true });
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, '--hide-scrollbars', '--autoplay-policy=no-user-gesture-required', `--user-data-dir=/tmp/claude-clip-profile-${port}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
try {
  let targets;
  for (let i = 0; i < 40; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
  const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
  await new Promise(r => ws.addEventListener('open', r));
  let id = 0; const pending = new Map();
  ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); } });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  await send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 720, deviceScaleFactor: 1, mobile: false });
  await send('Page.enable');
  await send('Page.navigate', { url: 'http://localhost:4180/index-stages.html#1' }); await sleep(2500);   // fonts and art in cache
  await send('Page.navigate', { url }); 
  const t0 = Date.now(); let n = 0; const times = []; const left = [...clicks];
  while ((Date.now() - t0) / 1000 < secs) {
    const t = (Date.now() - t0) / 1000;
    if (left.length && t >= left[0]) { left.shift(); for (const type of ['keyDown', 'keyUp']) await send('Input.dispatchKeyEvent', { type, key: 'ArrowRight', code: 'ArrowRight', windowsVirtualKeyCode: 39 }); }
    const shot = await send('Page.captureScreenshot', { format: 'jpeg', quality: 82 });
    if (!shot || !shot.data) { await sleep(30); continue; }   // the page is still navigating
    writeFileSync(`${outDir}/f${String(n++).padStart(4, '0')}.jpg`, Buffer.from(shot.data, 'base64')); times.push(t);
  }
  console.log('frames', n, 'fps', (n / secs).toFixed(1));
} finally { chrome.kill(); }
