// Screenshots of the presenter view at a stage monitor's size, fed with real notes from the decks.
// node presenter-shot.mjs <out dir> <width> <height> <slide,step> [<slide,step> ...]     slide: f6 = flight 6, o11 = opening 11
import { spawn } from 'node:child_process';
import { writeFileSync, mkdirSync } from 'node:fs';
const [outDir, W, H, ...wants] = process.argv.slice(2);
const port = 9351; mkdirSync(outDir, { recursive: true });
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, '--hide-scrollbars', `--user-data-dir=/tmp/claude-pres-profile-${port}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
try {
  let targets;
  for (let i = 0; i < 40; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); break; } catch { await sleep(250); } }
  const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
  await new Promise(r => ws.addEventListener('open', r));
  let id = 0; const pending = new Map();
  ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); } });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  const ev = async expr => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result?.value;
  await send('Emulation.setDeviceMetricsOverride', { width: +W, height: +H, deviceScaleFactor: 1, mobile: false });
  await send('Page.enable'); await send('Page.navigate', { url: 'http://localhost:4180/presenter.html?stage=1&t=' + Date.now() }); await sleep(1500);
  await ev(`(async function(){
    async function load(u){ var d = new DOMParser().parseFromString(await fetch(u).then(r=>r.text()), 'text/html'); return [].slice.call(d.querySelectorAll('body > section.slide, #stage > section.slide, section.slide')).filter(function(s){ return !s.closest('template'); }); }
    var F = await load('index.html'), O = await load('opening/index.html');
    window.__st = function(code, step){ var op = code[0] === 'o', k = +code.slice(1), S = op ? O : F, sl = S[k-1], nx = S[k];
      var notes = op ? (sl.querySelector('template.spk') ? sl.querySelector('template.spk').innerHTML : '') : sl.querySelector('aside.notes').innerHTML;
      var box = document.createElement('div'); box.innerHTML = notes; [].forEach.call(box.querySelectorAll('[data-s]'), function(p){ if (+p.dataset.s === (step||0)) p.classList.add('cur'); });
      var steps = op ? Math.max.apply(null, [0].concat([].map.call(box.querySelectorAll('[data-s]'), function(p){ return +p.dataset.s; }))) : Math.max.apply(null, [0].concat([].map.call(sl.querySelectorAll('[data-step]'), function(e){ return +e.dataset.step; })));
      return { type:'deck-state', deck: op ? 'opening' : 'flight', deckLen: 645, index:k-1, total:S.length, at: op ? sl.dataset.time : sl.dataset.at, title: sl.dataset.title, steps: steps, step: step||0, notes: box.innerHTML, next: nx ? nx.dataset.title : '', nextAt: nx ? (op ? nx.dataset.time : nx.dataset.at) : '' }; };
    window.postMessage(window.__st('o1',0),'*'); await new Promise(r=>setTimeout(r,200)); window.postMessage(window.__st('o2',0),'*');
  })()`);
  await sleep(600);
  for (const w of wants) {
    const [code, step] = w.split(',');
    await ev(`window.postMessage(window.__st('${code}', ${+step || 0}), '*')`); await sleep(process.env.NOSHOTS ? 180 : 700);
    const info = await ev(`(function(){ var m=document.querySelector('main'); return {px: Math.round(parseFloat(getComputedStyle(document.body).getPropertyValue('--fs'))), vh: +document.body.dataset.fs, fits: m.scrollHeight <= m.clientHeight + 1, chars: document.getElementById('notes').textContent.length - [].reduce.call(document.querySelectorAll('#notes .todo-n'), function(a, e){ return a + e.textContent.length; }, 0)}; })()`);
    const { data } = await send('Page.captureScreenshot', { format: 'jpeg', quality: 85 });
    if (!process.env.NOSHOTS) writeFileSync(`${outDir}/${code}${step ? '-' + step : ''}.jpg`, Buffer.from(data, 'base64'));
    console.log(code, JSON.stringify(info));
  }
  ws.close();
} finally { chrome.kill(); }
