// Films the first slide of the talk (the empty cockpit, "where can the design process go?") frame by frame,
// with the partner's logo next to the Design AI logo, and then the flight into the logos.
// The deck file itself is not changed: the second logo is added only inside this browser session.
//
//   node webinar-video/capture.mjs <folder for the frames> [deck url] [seconds on the slide before the flight] [headline size] [small line size]
//
// Every frame is drawn at an exact time (the animations and the background loop are stopped and moved by hand),
// so the result does not depend on how fast this computer is.
import { spawn } from 'node:child_process';
import { writeFileSync, mkdirSync } from 'node:fs';
const [out, base = 'http://localhost:4193/index.html', holdArg = '3', h1Arg = '128', kArg = '48'] = process.argv.slice(2);
const FPS = 24, HOLD = +holdArg, FLY = 1.6;
const PORTRAIT = process.env.PORTRAIT === '1';   // 9:16: the middle column of the slide, enlarged to 1080x1920, without the two text lines (they are added later, re-set for the tall frame)
const port = 9391;
mkdirSync(out, { recursive: true });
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
  const ev = async x => { const r = await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result?.value; };
  await send('Runtime.enable'); await send('Log.enable'); await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: PORTRAIT ? 16 / 9 : 1, mobile: false });
  await send('Page.navigate', { url: `${base}#1` }); await sleep(5000);

  // the two logos side by side, in the sky inside the big gate; the camera will fly into the middle of them
  console.log(await ev(`(async function(){
    var H1 = %H1%, K = %K%, PORTRAIT = %P%;
    var sl = document.querySelectorAll('section.slide')[0], sc = sl.querySelector('.scene'), v = sc.querySelector('video');
    if (!sl.classList.contains('active') || !sl.hasAttribute('data-fly')) return 'not on the cockpit slide';
    if (!v || v.readyState < 2) return 'the background loop did not load';
    var st = document.createElement('style');
    // for this video only: the two lines of the slide are set in Almoni Tzar DemiBold (the font installed on this Mac), a little larger because it is a narrow font
    st.textContent = "@font-face{font-family:'VidAlmoniTzar';src:local('AlmoniTzarMLv5AAA-DemiBold'),local('Almoni Tzar ML v5 AAA DemiBold');font-weight:600}" +
      "[data-theme='flight'] .f25 .h1,[data-theme='flight'] .f25 .open-k{font-family:'VidAlmoniTzar',var(--sans);font-weight:600;letter-spacing:0}" +
      "[data-theme='flight'] .f25 .h1{font-size:" + H1 + "px;line-height:1}[data-theme='flight'] .f25 .open-k{font-size:" + K + "px;margin-bottom:14px}" +
      (PORTRAIT ? '.f25 .body{visibility:hidden}' : '') + '.scene img.hz-logo{display:none}' +
      '.scene .hz-lock{position:absolute;left:50%;top:38.4%;transform:translate(-50%,-50%);display:flex;align-items:center;gap:20px;direction:ltr;white-space:nowrap;filter:drop-shadow(0 0 10px rgba(5,5,6,.95));transition:transform 1.6s cubic-bezier(.6,0,.9,.4),opacity .32s ease 1.3s}' +
      '.scene .hz-lock img{position:static;inset:auto;display:block;width:auto;object-fit:contain;transform:none}' +
      '.scene .hz-lock .da{height:47px}.scene .hz-lock .el{height:34px}' +
      '.scene .hz-lock i{display:block;font:300 26px/1 var(--sans);font-style:normal;color:#f3f3ff;opacity:.55}' +
      '.slide.fly .hz-lock{transform:translate(-50%,-50%) scale(2.3);opacity:0}';
    document.head.appendChild(st);
    var got = await document.fonts.load("600 " + H1 + "px VidAlmoniTzar", "לאן");
    if (!got.length) return 'Almoni Tzar DemiBold did not load';
    await document.fonts.ready;
    var lock = document.createElement('div'); lock.className = 'hz-lock';
    lock.innerHTML = '<img class="da" src="assets/logo.svg" alt="Design AI"><i>×</i><img class="el" src="webinar-video/else-logo-white.svg" alt="else">';
    sc.appendChild(lock);
    await Promise.all([].map.call(lock.querySelectorAll('img'), function(im){ return im.decode(); }));
    sc.style.transformOrigin = '50% 38.4%';
    v.pause();
    window.__seek = function(sec){ return new Promise(function(res){
      var d = v.duration || 8, tt = sec % d;
      function done(){ requestAnimationFrame(function(){ requestAnimationFrame(function(){ res(1); }); }); }
      if (Math.abs(v.currentTime - tt) < 0.0005){ done(); return; }
      v.addEventListener('seeked', done, { once: true }); v.currentTime = tt; }); };
    window.__anims = [];
    window.__grab = function(){ window.__anims = document.getAnimations(); window.__anims.forEach(function(a){ a.pause(); }); return window.__anims.length; };
    window.__at = function(ms){ window.__anims.forEach(function(a){ try { a.currentTime = ms; } catch(e){} }); };
    // the slide comes in a little closer and settles, as it does on stage
    sc.style.transition = 'none'; sc.style.transform = 'translate(0%,0%) scale(1.07)'; void sc.offsetWidth;
    sc.style.transition = ''; sc.style.transform = 'translate(0%,0%) scale(1)'; getComputedStyle(sc).transform;
    var r = lock.getBoundingClientRect();
    var hr = document.createRange(); hr.selectNodeContents(sl.querySelector('.h1')); hr = hr.getBoundingClientRect();
    return 'headline ' + Math.round(hr.width) + ' wide, y ' + Math.round(hr.top) + '-' + Math.round(hr.bottom) + ' · logos ' + Math.round(r.width) + 'x' + Math.round(r.height) + ' · settle animations: ' + window.__grab();
  })()`.replace('%H1%', +h1Arg).replace('%K%', +kArg).replace('%P%', PORTRAIT)));

  let n = 0;
  const shot = async () => { const s = await send('Page.captureScreenshot', PORTRAIT ? { format: 'png', clip: { x: 656.25, y: 0, width: 607.5, height: 1080, scale: 1 } } : { format: 'png' }); writeFileSync(`${out}/${String(n++).padStart(4, '0')}.png`, Buffer.from(s.data, 'base64')); };
  const holdFrames = Math.round(HOLD * FPS), flyFrames = Math.round(FLY * FPS) + 1;
  for (let k = 0; k < holdFrames; k++) { await ev(`(window.__at(${(k / FPS * 1000).toFixed(3)}), window.__seek(${(k / FPS).toFixed(5)}))`); await shot(); }
  // the click: the camera flies through the gates into the logos
  console.log('fly animations:', await ev(`(function(){ window.__anims.forEach(function(a){ try { a.finish(); } catch(e){} });
    var sl = document.querySelectorAll('section.slide')[0]; sl.classList.add('fly'); getComputedStyle(sl.querySelector('.scene')).transform; getComputedStyle(sl.querySelector('.hz-lock')).opacity; getComputedStyle(sl.querySelector('.body')).opacity;
    return window.__grab(); })()`));
  for (let k = 0; k < flyFrames; k++) { const tt = Math.min(k / FPS, FLY); await ev(`(window.__at(${(tt * 1000).toFixed(3)}), window.__seek(${((holdFrames + k) / FPS).toFixed(5)}))`); await shot(); }
  console.log(`frames: ${n} (${holdFrames} on the slide + ${flyFrames} in flight) at ${FPS} fps`);
  console.log(errors.length ? 'ERRORS: ' + errors.join(' | ') : 'no errors');
} finally { chrome.kill(); }
