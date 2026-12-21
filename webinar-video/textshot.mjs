// Photographs a page at 1080x1920 with a see-through background (for the text layer of the tall video).
//   node webinar-video/textshot.mjs <page url> <out png>
import { spawn } from 'node:child_process';
import { writeFileSync } from 'node:fs';
const [url, out] = process.argv.slice(2);
const port = 9392;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, '--hide-scrollbars', `--user-data-dir=/tmp/claude-shot-profile-${port}`, '--window-size=1080,1920', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
try {
  let t; for (let i = 0; i < 40; i++) { try { t = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
  const ws = new WebSocket(t.find(x => x.type === 'page').webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r));
  let id = 0; const pending = new Map();
  ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); } });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  await send('Runtime.enable'); await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1080, height: 1920, deviceScaleFactor: 1, mobile: false });
  await send('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } });
  await send('Page.navigate', { url }); await sleep(1500);
  const r = await send('Runtime.evaluate', { awaitPromise: true, returnByValue: true, expression: `(async function(){
    var got = await document.fonts.load("600 168px VidAlmoniTzar", "לאן"); await document.fonts.ready;
    if (!document.querySelector('.h')){ await Promise.all([].map.call(document.images, function(im){ return im.decode(); })); var l = document.querySelector('.lock').getBoundingClientRect(); return 'logos ' + Math.round(l.width) + 'x' + Math.round(l.height) + ' at y ' + Math.round(l.top); }
    var h = document.querySelector('.h'), rg = document.createRange(); rg.selectNodeContents(h); var b = rg.getBoundingClientRect(), k = document.querySelector('.k').getBoundingClientRect();
    return (got.length ? 'font loaded' : 'FONT DID NOT LOAD') + ' · small line y ' + Math.round(k.top) + '-' + Math.round(k.bottom) + ' · headline ' + Math.round(b.width) + ' wide, y ' + Math.round(b.top) + '-' + Math.round(b.bottom); })()` });
  console.log(r.result?.value);
  const s = await send('Page.captureScreenshot', { format: 'png' });
  writeFileSync(out, Buffer.from(s.data, 'base64'));
} finally { chrome.kill(); }
