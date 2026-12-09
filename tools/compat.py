"""Aufruf: python3 tools/compat.py src/PneuSim-Quelltext.html index.html   (benötigt esbuild, z. B. npm i -g esbuild)

Macht PneuSim.html kompatibel mit älteren iPads (Safari 11+):
- Hauptskript mit esbuild auf Safari 11 heruntergerechnet (kein ?. / ?? usw.)
- CSS :is() ausgeschrieben
- Polyfills: Pointer Events (aus Touch/Maus), setPointerCapture, Blob.text
- sichtbare Fehleranzeige statt stiller Abbruch
"""
import re, subprocess, sys, shutil

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()

# ---- CSS: :is(...) ausschreiben ----
def expand(m):
    pre, items, post = m.group(1), m.group(2).split(","), m.group(3)
    return ",".join(pre + it.strip() for it in items) + post
s = re.sub(r"([^{}\n]*?\s):is\(([^)]*)\)(\{)", expand, s)
assert ":is(" not in s

# ---- Hauptskript heruntertranspilieren ----
start = s.rindex("<script>\n{")
end = s.index("</script>", start)
code = s[start + len("<script>"):end]
ESBUILD = shutil.which("esbuild") or "/opt/npm-tools/node_modules/esbuild/bin/esbuild"
r = subprocess.run([ESBUILD, "--loader=js", "--target=safari12", "--supported:destructuring=true", "--charset=utf8"],
                   input=code.encode(), capture_output=True)
if r.returncode:
    sys.exit(r.stderr.decode())
s = s[:start] + "<script>\n" + r.stdout.decode() + s[end:]

# ---- Frühes Skript: Fehleranzeige + Polyfills (ES5) ----
early = r"""<script>
(function(){
 window.onerror=function(m,src,l,c){try{var b=document.getElementById('jserr');if(!b){b=document.createElement('div');b.id='jserr';
  b.style.cssText='position:fixed;left:8px;right:8px;bottom:8px;z-index:100;background:#fff3f0;color:#7a1b00;border:2px solid #e2470e;border-radius:8px;padding:10px 12px;font:13px/1.4 -apple-system,system-ui,sans-serif;white-space:pre-wrap';
  (document.body||document.documentElement).appendChild(b)}
  b.textContent='PneuSim-Fehler (bitte Screenshot schicken):\n'+m+'  [Zeile '+l+':'+c+']\n'+navigator.userAgent}catch(e){}};
 var EP=Element.prototype;
 if(!EP.setPointerCapture){EP.setPointerCapture=function(){};EP.releasePointerCapture=function(){}}
 if(window.Blob&&!Blob.prototype.text)Blob.prototype.text=function(){var b=this;return new Promise(function(ok,no){var r=new FileReader();r.onload=function(){ok(r.result)};r.onerror=no;r.readAsText(b)})};
 if(window.PointerEvent)return;
 /* Pointer-Events aus Touch- und Mausereignissen nachbilden (iPadOS 12 und älter) */
 var roots={},lastTouch=0,mouseRoot=null;
 function rootOf(t){while(t&&t!==document){if(t.id==='cv'||t.id==='pal'||t.id==='lg-stage')return t;t=t.parentNode}return null}
 function fire(type,target,x,y,id,kind,src){var e=document.createEvent('Event');e.initEvent(type,true,true);
  e.clientX=x;e.clientY=y;e.pointerId=id;e.pointerType=kind;e.button=0;e.isPrimary=true;
  e.ctrlKey=!!src.ctrlKey;e.metaKey=!!src.metaKey;e.shiftKey=!!src.shiftKey;target.dispatchEvent(e)}
 function each(ev,fn){for(var i=0;i<ev.changedTouches.length;i++)fn(ev.changedTouches[i])}
 document.addEventListener('touchstart',function(ev){lastTouch=Date.now();var onCv=false;
  each(ev,function(t){var r=rootOf(t.target);if(!r)return;roots[t.identifier]=r;if(r.id==='cv'||r.id==='lg-stage')onCv=true;
   /* Wird das berührte Element beim Neuzeichnen ersetzt, erreichen spätere Touch-Ereignisse das Dokument nicht mehr – deshalb direkt am Element mithören */
   var tg=t.target,off=function(){return !document.documentElement.contains(tg)};if(!tg.__pf){tg.__pf=1;
    tg.addEventListener('touchmove',function(e){if(off())tMove(e)},{passive:false});
    tg.addEventListener('touchend',function(e){if(off())tEnd('pointerup')(e)},{passive:false});
    tg.addEventListener('touchcancel',function(e){if(off())tEnd('pointercancel')(e)},{passive:false})}fire('pointerdown',t.target,t.clientX,t.clientY,t.identifier+2,'touch',ev)});
  if(onCv)ev.preventDefault()},{passive:false});
 var tMove=function(ev){lastTouch=Date.now();var onCv=false;
  each(ev,function(t){var r=roots[t.identifier];if(!r)return;if(r.id==='cv'||r.id==='lg-stage')onCv=true;fire('pointermove',r,t.clientX,t.clientY,t.identifier+2,'touch',ev)});
  if(onCv)ev.preventDefault()};
 document.addEventListener('touchmove',tMove,{passive:false});
 function tEnd(type){return function(ev){lastTouch=Date.now();each(ev,function(t){var r=roots[t.identifier];if(!r)return;delete roots[t.identifier];fire(type,r,t.clientX,t.clientY,t.identifier+2,'touch',ev)})}}
 document.addEventListener('touchend',tEnd('pointerup'),{passive:false});
 document.addEventListener('touchcancel',tEnd('pointercancel'),{passive:false});
 document.addEventListener('mousedown',function(ev){if(Date.now()-lastTouch<1000)return;var r=rootOf(ev.target);if(!r)return;mouseRoot=r;
  fire('pointerdown',ev.target,ev.clientX,ev.clientY,1,'mouse',ev);if(ev.button!==0)return});
 document.addEventListener('mousemove',function(ev){if(Date.now()-lastTouch<1000)return;var r=mouseRoot||rootOf(ev.target);if(r)fire('pointermove',r,ev.clientX,ev.clientY,1,'mouse',ev)});
 document.addEventListener('mouseup',function(ev){if(Date.now()-lastTouch<1000||!mouseRoot)return;var r=mouseRoot;mouseRoot=null;fire('pointerup',r,ev.clientX,ev.clientY,1,'mouse',ev)});
})();
</script>
"""
s = s.replace("</title>", "</title>\n" + early, 1)
open(dst, "w", encoding="utf-8").write(s)
print("ok", len(s))
