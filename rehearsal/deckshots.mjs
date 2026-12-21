// Walks the local deck slide by slide through Chrome's debugging port: reveals every step, saves a thumbnail, and collects a health report.
import { spawn } from 'node:child_process';
import { writeFileSync } from 'node:fs';
const [base, outDir] = [process.argv[2], process.argv[3]];
const port = 9341;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, '--hide-scrollbars', '--autoplay-policy=no-user-gesture-required', `--user-data-dir=/tmp/claude-shot-profile-${port}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
try {
  let targets;
  for (let i = 0; i < 40; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
  const page = targets.find(t => t.type === 'page');
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  await new Promise(r => ws.addEventListener('open', r));
  let id = 0; const pending = new Map(); const errors = [];
  ws.addEventListener('message', e => { const m = JSON.parse(e.data);
    if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.text + ' ' + (m.params.exceptionDetails.exception?.description || '').slice(0, 160));
    if (m.method === 'Log.entryAdded' && m.params.entry.level === 'error') errors.push(m.params.entry.text + ' ' + (m.params.entry.url || '')); });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  const ev = async expr => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result?.value;
  await send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 720, deviceScaleFactor: 1, mobile: false });
  await send('Runtime.enable'); await send('Log.enable'); await send('Page.enable');
  await send('Page.navigate', { url: base + '?motion=off&shots=1#1' }); await sleep(3500);
  const n = await ev(`document.querySelectorAll('section.slide').length`);
  const report = [];
  for (let k = 1; k <= n; k++) {
    await send('Page.navigate', { url: base + '?motion=off&shots=' + k + '#' + k }); await sleep(1600);
    const info = await ev(`(function(){ var sl=document.querySelectorAll('section.slide')[${k - 1}]; var m=0; sl.querySelectorAll('[data-step]').forEach(function(e){ m=Math.max(m,+e.dataset.step); });
      if (sl.hasAttribute('data-quiet')) m=0;   /* 6.12: on these slides a press goes straight on, their only clicks belonged to the removed line under the clip */
      return {active: sl.classList.contains('active'), steps: m, title: sl.dataset.title}; })()`);
    if (k > 1) for (let s = 0; s < info.steps; s++) { await send('Input.dispatchKeyEvent', { type: 'keyDown', key: 'ArrowRight', code: 'ArrowRight', windowsVirtualKeyCode: 39 }); await send('Input.dispatchKeyEvent', { type: 'keyUp', key: 'ArrowRight', code: 'ArrowRight', windowsVirtualKeyCode: 39 }); await sleep(120); }
    await sleep(info.steps ? 1300 : 900);
    const st = await ev(`(function(){ var sl=document.querySelector('section.slide.active'); var idx=[].indexOf.call(document.querySelectorAll('section.slide'), sl)+1;
      var imgs=[].slice.call(sl.querySelectorAll('img')); var broken=imgs.filter(function(i){return i.complete && !i.naturalWidth}).map(function(i){return i.getAttribute('src')});
      var v=sl.querySelector('video[src], .vbox video, .vfull video'); return {idx: idx, on: sl.querySelectorAll('[data-step].on').length, all: sl.querySelectorAll('[data-step]').length, broken: broken, video: v ? {src: (v.currentSrc||'').split('/').pop(), ready: v.readyState, w: v.videoWidth} : null}; })()`);
    const { data } = await send('Page.captureScreenshot', { format: 'jpeg', quality: 78 });
    writeFileSync(`${outDir}/${String(k).padStart(2, '0')}.jpg`, Buffer.from(data, 'base64'));
    report.push({ k, ...info, ...st });
  }
  writeFileSync(`${outDir}/report.json`, JSON.stringify({ n, errors, report }, null, 1)); console.log('slides', n, 'errors', errors.length);
  ws.close();
} finally { chrome.kill(); }
