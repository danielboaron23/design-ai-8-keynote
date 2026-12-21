# Builds draft-real-to-captain.html: a copy of index.html where the intro slide (talk slide 2) opens on the
# real-looking figure and a second click turns it into the lime captain. index.html itself is not touched.
import io, sys
src = sys.argv[1] if len(sys.argv) > 1 else 'index.html'
out = sys.argv[2] if len(sys.argv) > 2 else 'draft-real-to-captain.html'
s = io.open(src, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:70], s.count(old))
    s = s.replace(old, new)

# 1 · styles
rep(""".intro-fig.live img{opacity:0}
""", """.intro-fig.live img{opacity:0}
/* 14.12.2026: the slide opens on the real-looking figure; the click after Design to Code plays the change into the captain
   (a clip made in Higgsfield, on black, same size and place as the loop; its last frame is the loop's first frame) */
.intro-fig[data-morph] .real-still,.intro-fig[data-morph] video.morph{position:absolute;inset:auto;left:-16px;bottom:-31px;width:566px;height:1007px;opacity:0;mix-blend-mode:screen;transition:none}
.intro-fig[data-morph].real .real-still{opacity:1}
.intro-fig[data-morph].real.ready .real-still{opacity:0}
.intro-fig[data-morph].real.ready video.morph,.intro-fig[data-morph].morphing video.morph{opacity:1}
.intro-fig[data-morph].real > img:not(.real-still),.intro-fig[data-morph].morphing > img{opacity:0}
.intro-fig[data-morph].real video:not(.morph),.intro-fig[data-morph].morphing video:not(.morph),.intro-fig[data-morph].live video.morph{opacity:0}
.no-motion .intro-fig[data-morph].real .real-still,.print-mode .intro-fig[data-morph].real .real-still{opacity:1}
""")

# 2 · markup
rep("""<div class="intro-fig"><img src="assets/captain-standing.png" alt="Daniel Boaron, drawn as the captain, holding a tablet"><video muted loop playsinline preload="none" data-src="assets/captain-wave.mp4"></video></div>""",
    """<div class="intro-fig real" data-morph><img src="assets/captain-standing.png" alt="Daniel Boaron, drawn as the captain, holding a tablet"><img class="real-still" src="scenes/drafts/real-to-captain/real-still.png" alt="Daniel Boaron"><video class="morph" muted playsinline preload="auto" src="scenes/drafts/real-to-captain/real-to-captain.mp4"></video><video muted loop playsinline preload="none" data-src="assets/captain-wave.mp4"></video><i data-step="2" hidden></i></div>""")

# 3 · script
rep("""  function figOf(sl){ return sl ? sl.querySelector('.intro-fig video') : null; }
  function enterFig(sl){
    var v = figOf(sl); if (!v || reduce) return;
    if (!v.dataset.on){
      v.dataset.on = '1';
      v.addEventListener('playing', function(){ v.parentNode.classList.add('live'); });
      v.addEventListener('error', function(){ v.parentNode.classList.remove('live'); });
      v.src = v.dataset.src;
    }
    var p = v.play(); if (p && p.catch) p.catch(function(){});
  }
  function leaveFig(sl){ var v = figOf(sl); if (v) v.pause(); }
""", """  function figOf(sl){ return sl ? sl.querySelector('.intro-fig video:not(.morph)') : null; }
  function morphOf(sl){ return sl ? sl.querySelector('.intro-fig[data-morph] video.morph') : null; }
  function loadFig(v){
    if (v.dataset.on) return;
    v.dataset.on = '1';
    v.addEventListener('playing', function(){ v.parentNode.classList.add('live'); v.parentNode.classList.remove('morphing'); });
    v.addEventListener('error', function(){ v.parentNode.classList.remove('live'); });
    v.preload = 'auto'; v.src = v.dataset.src;
  }
  function playFig(v, fromStart){
    loadFig(v);
    if (fromStart){ try { v.currentTime = 0; } catch (e) {} }
    var p = v.play(); if (p && p.catch) p.catch(function(){});
  }
  function enterFig(sl){
    var v = figOf(sl); if (!v || reduce) return;
    if (v.parentNode.classList.contains('real')){ loadFig(v); return; }   /* 14.12: still the real figure. The loop is fetched now and waits for the change. */
    playFig(v);
  }
  function leaveFig(sl){
    var v = figOf(sl); if (v) v.pause();
    var m = morphOf(sl); if (!m) return;
    var f = m.parentNode; f._s = null;
    if (f.classList.contains('morphing')){ m.pause(); f.classList.remove('morphing'); }   /* left in the middle of the change: he is the captain when we come back */
  }
  /* 14.12: the click after Design to Code plays the change. Only a press forward from the click before it plays the clip:
     coming back from the next slide shows the captain straight away, and a press back shows the real figure again. */
  function figStep(sl){
    var m = morphOf(sl); if (!m) return;
    var f = m.parentNode, v = figOf(sl), was = f._s; f._s = step;
    if (!m.dataset.on){
      m.dataset.on = '1';
      m.addEventListener('loadeddata', function(){ if (m.currentTime < .05) f.classList.add('ready'); });
      m.addEventListener('seeked', function(){ if (m.paused && m.currentTime < .05) f.classList.add('ready'); });
      m.addEventListener('ended', function(){ if (f.classList.contains('morphing') && v) playFig(v, true); });
      if (m.readyState >= 2) f.classList.add('ready');
    }
    if (step < 2){
      if (!f.classList.contains('real') || m.currentTime > 0){ f.classList.remove('ready'); m.pause(); try { m.currentTime = 0; } catch (e) {} }
      f.classList.add('real'); f.classList.remove('morphing', 'live'); if (v) v.pause();
      return;
    }
    if (!f.classList.contains('real')) return;
    f.classList.remove('real');
    if (was !== 1 || reduce || m.readyState < 2) return;                                  /* no clip to play: straight to the captain, and enterFig or the line below starts the loop */
    f.classList.add('morphing');
    var p = m.play(); if (p && p.catch) p.catch(function(){ f.classList.remove('morphing'); if (v) playFig(v); });
  }
""")
rep("""    stepScene();
    leadStep(sl);""", """    stepScene();
    figStep(sl);
    leadStep(sl);""")

# 3b · the wall of logos stays hidden on the new click too (it was hidden only on click 1)
rep('.intro[data-s="1"] .wall,.intro[data-s="1"] .wall-cap{opacity:0}', '.intro[data-s="1"] .wall,.intro[data-s="1"] .wall-cap,.intro[data-s="2"] .wall,.intro[data-s="2"] .wall-cap{opacity:0}')

# 4 · notes: the Design to Code line stays up through the change (he has not written words for that click yet)
a = s.index('<section class="slide intro wide"'); b = s.index('</section>', a)
sec = s[a:b]; assert sec.count('<p data-s="1">') >= 1, sec.count('<p data-s="1">')
s = s[:a] + sec.replace('<p data-s="1">', '<p data-s="1" data-e="2">') + s[b:]
io.open(out, 'w', encoding='utf-8').write(s)
print('wrote', out, len(s))
