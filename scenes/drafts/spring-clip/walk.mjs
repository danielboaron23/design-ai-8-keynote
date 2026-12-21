// node walk.mjs <out dir> <url>  — walks the intro slide of the draft: real figure, Design to Code, the change, and the ways around it
import { spawn } from 'node:child_process'; import { writeFileSync } from 'node:fs';
const [out, url] = process.argv.slice(2); const port = 9400 + Math.floor(Math.random() * 300);
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, '--hide-scrollbars', '--autoplay-policy=no-user-gesture-required', `--user-data-dir=${out}/p-${Date.now()}`, '--window-size=1920,1080', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms)); const errors = [];
try {
  let list; for (let i = 0; i < 40; i++) { try { list = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
  const ws = new WebSocket(list.find(t => t.type === 'page').webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r));
  let id = 0; const pending = new Map();
  ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.text + ' ' + (m.params.exceptionDetails.exception?.description || '').slice(0, 200));
    if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') errors.push('console: ' + m.params.args.map(a => a.value || a.description).join(' ').slice(0, 200));
    if (m.method === 'Network.loadingFailed' && !m.params.canceled) errors.push('net: ' + m.params.errorText); });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  await send('Page.enable'); await send('Runtime.enable'); await send('Network.enable'); await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
  const key = async k => { const c = k === 'ArrowRight' ? 39 : 37; for (const type of ['keyDown', 'keyUp']) await send('Input.dispatchKeyEvent', { type, key: k, code: k, windowsVirtualKeyCode: c }); };
  const state = async () => (await send('Runtime.evaluate', { returnByValue: true, expression: `(function(){ var a=document.querySelector('.slide.active'), f=document.querySelector('.intro-fig'), m=f.querySelector('video.morph'), v=f.querySelector('video:not(.morph)'), c=document.querySelector('.spring video'), o=function(q){ var e=document.querySelector(q); return e? +getComputedStyle(e).opacity : null; }; return {slide:location.hash, s:a.dataset.s, done:a.classList.contains('sp-done'), fig:f.className.replace('intro-fig','').trim(), clipT:+c.currentTime.toFixed(1), clipPaused:c.paused, morphT:+m.currentTime.toFixed(1), loopPaused:v.paused, wall:o('.intro .wall'), spring:o('.intro .spring video'), d2c:o('.intro .d2c')}; })()` })).result.value;
  const shot = async name => { const p = await send('Page.captureScreenshot', { format: 'jpeg', quality: 84 }); writeFileSync(`${out}/${name}.jpg`, Buffer.from(p.data, 'base64')); };
  const log = async (label, name) => { console.log(label.padEnd(50), JSON.stringify(await state())); if (name) await shot(name); };
  await send('Page.navigate', { url: url + '#2' }); await sleep(4000);
  await log('enter: real figure, wall', '1-enter');
  await key('ArrowRight'); await sleep(1500); await log('click 1: Design to Code', '2-d2c');
  await key('ArrowRight'); await sleep(1500); await log('click 2: Spring clip, +1.5 s', '3-spring-01');
  await sleep(1500); await log('+3 s', '3-spring-03');
  await sleep(2700); await log('+5.7 s', '3-spring-05');
  await sleep(2800); await log('+8.5 s', '3-spring-09');
  await sleep(1000);
  await sleep(1500); await log('+11 s (end card)', '3-spring-11');
  await sleep(2500); await log('+13.5 s: clip over, wall back', '4-wall-back');
  await key('ArrowRight'); await sleep(1500); await log('click 3: the change, +1.5 s', '5-morph');
  await sleep(4500); await log('+6 s: captain waving, wall behind', '6-captain');
  await key('ArrowLeft'); await sleep(1200); await log('back one: wall, real figure, no clip', '7-back-to-2');
  await key('ArrowLeft'); await sleep(1200); await log('back one more: Design to Code');
  await key('ArrowRight'); await sleep(2500); await log('forward: clip plays again from 0, +2.5 s');
  await key('ArrowRight'); await sleep(1500); await log('forward in the middle of the clip: the change', '8-skip-clip');
  await key('ArrowRight'); await sleep(1500); await log('forward in the middle of the change: next slide');
  await sleep(3000); await log('3 s later on the next slide (nothing playing)');
  await key('ArrowLeft'); await sleep(1800); await log('back from next slide: captain, wall', '9-back-from-next');
  await key('ArrowLeft'); await sleep(900); await key('ArrowLeft'); await sleep(900); await key('ArrowLeft'); await sleep(900); await log('three presses back: start of the slide');
  await key('ArrowLeft'); await sleep(1500); await key('ArrowRight'); await sleep(2500); await log('to slide 1 and in again', '10-reenter');
  console.log('errors:', JSON.stringify(errors));
} finally { chrome.kill(); }
