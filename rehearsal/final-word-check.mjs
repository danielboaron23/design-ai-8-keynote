// Does the word on the "designers build" slide (flight 36) always get written? Tries the ways of arriving at it.  node twcheck.mjs <out dir> [base]
import { spawn } from 'node:child_process';
import { mkdirSync } from 'node:fs';
const [outDir, base = 'http://localhost:4180'] = process.argv.slice(2); mkdirSync(outDir, { recursive: true });
const port = 9397;
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, '--hide-scrollbars',
  '--autoplay-policy=no-user-gesture-required', `--user-data-dir=${outDir}/profile-${Date.now()}`, '--window-size=1920,1080', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function attach(target) {
  const ws = new WebSocket(target.webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r));
  let id = 0; const pending = new Map(); const errors = [];
  ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); }
    if (m.method === 'Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text); });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  await send('Runtime.enable'); await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false });
  return { send, errors, go: url => send('Page.navigate', { url }),
    ev: async x => (await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true })).result?.value,
    key: async k => { for (const type of ['keyDown', 'keyUp']) await send('Input.dispatchKeyEvent', { type, key: k, code: k, windowsVirtualKeyCode: k === 'ArrowRight' ? 39 : 37 }); } };
}
const STATE = `(function(){ try { var f=document.getElementById('deck'), w=f?f.contentWindow:window, d=w.document, a=d.querySelector('.slide.active'); var all=[].slice.call(d.querySelectorAll('section.slide'));
  var el=a.querySelector('.tw-word'), r=el?el.getBoundingClientRect():null, cs=el?w.getComputedStyle(el):null;
  return { n: all.indexOf(a)+1, word: el?el.textContent:null, w: r?Math.round(r.width):0, color: cs?cs.color:'', op: cs?cs.opacity:'', hidden: d.hidden }; } catch(e){ return { err:String(e) }; } })()`;
const results = [];
const rec = async (page, label, waitMs = 2600) => { await sleep(waitMs); const s = await page.ev(STATE); const ok = s.n === 36 && s.word === 'בונים' && s.w > 50; results.push(ok); console.log((ok ? 'ok   ' : 'FAIL ') + label, JSON.stringify(s)); };
async function until(page, n, key = 'ArrowRight', gap = 350){ for (let k = 0; k < 40; k++){ const s = await page.ev(STATE); if (s.n === n) return; await page.key(key); await sleep(gap); } }
try {
  let list; for (let i = 0; i < 40; i++) { try { list = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
  const show = await attach(list.find(t => t.type === 'page'));
  const pres = await attach(await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' })).json());
  await pres.go(`${base}/presenter.html?stage=1`); await sleep(1000);
  for (const url of ['/stage.html', '/index.html']) {
    const h = n => url === '/stage.html' ? '#f' + n : '#' + n;
    console.log('--- through', url);
    await show.go('about:blank'); await show.go(base + url + h(36)); await show.send('Page.bringToFront'); await rec(show, 'opened straight on 36', 4500);
    await show.go('about:blank'); await show.go(base + url + h(35)); await sleep(3000); await until(show, 36); await rec(show, 'forward from 35, slow presses');
    await show.go('about:blank'); await show.go(base + url + h(33)); await sleep(3000); await until(show, 36, 'ArrowRight', 60); await rec(show, 'forward from 33, fast presses');
    await show.go('about:blank'); await show.go(base + url + h(37)); await sleep(3000); await until(show, 36, 'ArrowLeft'); await rec(show, 'back from 37');
    await show.key('ArrowRight'); await sleep(200); await show.key('ArrowLeft'); await rec(show, '36 -> 37 -> 36 within 0.2 s');
    await show.key('ArrowLeft'); await sleep(300); await until(show, 36); await rec(show, '36 -> 35 -> 36');
    await show.go('about:blank'); await show.go(base + url + h(8)); await sleep(1200); await show.ev(`location.hash='${h(36)}'`); await rec(show, 'jump from 8 while its words are still being typed', 3500);
    // the stage window is behind another window while the slide comes up, then you look at it
    await show.go('about:blank'); await show.go(base + url + h(35)); await sleep(2500); await pres.send('Page.bringToFront'); await sleep(400);
    await until(show, 36); await sleep(2600); const hid = await show.ev(STATE); console.log('     while behind another window, 2.6 s after arriving:', JSON.stringify(hid));
    await sleep(6000); const hid2 = await show.ev(STATE); console.log('     still behind, 8.6 s after arriving:', JSON.stringify(hid2));
    await show.send('Page.bringToFront'); await rec(show, 'arrived while behind another window, then brought to front', 1500);
    results.push(hid.word === 'בונים'); if (hid.word !== 'בונים') console.log('FAIL the word was not whole while behind another window');
    // in front when the slide comes up, covered half a second later, then looked at again
    await show.go('about:blank'); await show.go(base + url + h(35)); await sleep(2500); await until(show, 36); await sleep(500); await pres.send('Page.bringToFront'); await sleep(700);
    const cov = await show.ev(STATE); console.log('     covered 0.5 s after arriving, read 0.7 s later:', JSON.stringify(cov)); results.push(cov.word === 'בונים');
    await show.send('Page.bringToFront'); await rec(show, 'covered half a second after arriving, then brought to front', 800);
    // the typing itself still looks like typing: half-way through, the word is not whole yet
    await show.go('about:blank'); await show.go(base + url + h(35)); await sleep(2500); await until(show, 36, 'ArrowRight', 200); await sleep(900);
    const mid = await show.ev(STATE); console.log('     about 1.1 s after arriving, in front:', JSON.stringify(mid)); results.push(mid.word.length < 5);
  }
  console.log(results.every(Boolean) ? 'ALL OK' : 'SOME FAILED', '| errors:', JSON.stringify(show.errors));
} finally { chrome.kill(); }
