# V735 (Martin 29.11. «am PC unbrauchbar»): PC-Ansicht im Handy-Rahmen (desk.html) – gleiche Anordnung wie am Handy, auf Fensterhöhe skaliert
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a)); s = s.replace(a, b)
rep('const GAME_VER = "V734";', 'const GAME_VER = "V735";')
rep('location.replace("/trailer/");}catch(e){}})();</script>',
 'location.replace("/trailer/");}catch(e){}})();</script>'
 '<script>/* V735: PC (Maus, Querformat) → Handy-Rahmen desk.html; im Rahmen: scharfe Grafik passend zur Vergrößerung */(function(){try{'
 'if(window.top!==window.self){var P=window.parent;if(P&&P.__capyZ){var d0=Object.getOwnPropertyDescriptor(Window.prototype,"devicePixelRatio");Object.defineProperty(window,"devicePixelRatio",{configurable:true,get:function(){var b=1;try{b=P.devicePixelRatio||1}catch(e){}return b*(P.__capyZ||1)}});}try{var PD=P.document,rq=function(){return PD.documentElement.requestFullscreen?PD.documentElement.requestFullscreen():Promise.resolve()};Element.prototype.requestFullscreen=rq;Element.prototype.webkitRequestFullscreen=rq;Document.prototype.exitFullscreen=function(){return PD.fullscreenElement&&PD.exitFullscreen?PD.exitFullscreen():Promise.resolve()};Object.defineProperty(Document.prototype,"fullscreenElement",{configurable:true,get:function(){return PD.fullscreenElement?document.documentElement:null}});Object.defineProperty(Document.prototype,"webkitFullscreenElement",{configurable:true,get:function(){return PD.fullscreenElement?document.documentElement:null}});}catch(e){}document.documentElement.classList.add("inPc");return;}'
 'if(/[?&]full=1/.test(location.search))return;'
 'if(!(window.matchMedia&&matchMedia("(pointer: fine)").matches&&matchMedia("(hover: hover)").matches))return;'
 'if(innerWidth<700||innerWidth<innerHeight*1.05)return;'
 'if(window.matchMedia&&(matchMedia("(display-mode: standalone)").matches||matchMedia("(display-mode: fullscreen)").matches))return;'
 'location.replace("/desk.html"+location.search+location.hash);}catch(e){}})();</script>')
open(dst, 'w', encoding='utf-8').write(s)
