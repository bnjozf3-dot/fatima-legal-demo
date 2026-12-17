# -*- coding: utf-8 -*-
"""Measure a page at 390x844 and print block geometry + type scale."""
import json, sys, time
sys.path.insert(0, "/downloads/ft-legal/_src")
from mobshot import CDP, W, H

JS = r"""
(function(){
  function px(v){return Math.round(parseFloat(v)*100)/100;}
  var out={viewport:{w:innerWidth,h:innerHeight},blocks:[],type:[],gaps:[]};
  var nodes=[].slice.call(document.querySelectorAll('section, header, footer, main > div'));
  var seen=[];
  nodes.forEach(function(el){
    var r=el.getBoundingClientRect();
    var top=r.top+scrollY;
    if(r.height<160) return;
    if(seen.some(function(s){return Math.abs(s.top-top)<20 && Math.abs(s.height-r.height)<20})) return;
    seen.push({top:top,height:r.height});
    var img=el.querySelector('img,video');
    var ir=img?img.getBoundingClientRect():null;
    out.blocks.push({tag:el.tagName.toLowerCase(),cls:(el.className||'').toString().slice(0,40),
      top:Math.round(top),h:Math.round(r.height),
      img:ir?{w:Math.round(ir.width),h:Math.round(ir.height),ar:Math.round(ir.width/ir.height*100)/100}:null});
  });
  out.blocks.sort(function(a,b){return a.top-b.top});
  for(var i=1;i<out.blocks.length;i++){
    var g=out.blocks[i].top-(out.blocks[i-1].top+out.blocks[i-1].h);
    if(g!==0) out.gaps.push({between:i-1,px:g});
  }
  var sel='h1,h2,h3,p,li,a,figcaption,span';
  [].slice.call(document.querySelectorAll(sel)).forEach(function(el){
    var t=(el.textContent||'').trim();
    if(!t||t.length>140) return;
    var r=el.getBoundingClientRect();
    if(r.height<8) return;
    var cs=getComputedStyle(el);
    var fs=px(cs.fontSize);
    if(fs<12) return;
    out.type.push({t:t.slice(0,50),fs:fs,lh:px(cs.lineHeight),fw:cs.fontWeight,ls:px(cs.letterSpacing),
      ff:cs.fontFamily.split(',')[0],c:cs.color});
  });
  return JSON.stringify(out);
})()
"""

c = CDP()
try:
    c.goto(sys.argv[1], 5.0)
    c.ev("document.querySelectorAll('img').forEach(function(i){i.loading='eager';})")
    c.ev("new Promise(function(res){var n=0;function chk(){var im=document.images,d=0;for(var i=0;i<im.length;i++){if(im[i].complete)d++;}if(im.length&&d===im.length)return res(d);if(++n>120)return res(-d);setTimeout(chk,150);}chk();})")
    c.ev("window.scrollTo(0,document.body.scrollHeight)")
    time.sleep(1.5)
    c.ev("window.scrollTo(0,0)")
    time.sleep(1.0)
    data = json.loads(c.ev(JS))
finally:
    c.close()

print("VIEWPORT", data["viewport"])
print("\nBLOCKS (top, height, img aspect)")
for b in data["blocks"]:
    print("  %-8s %-22s top=%-6d h=%-6d %s" % (b["tag"], b["cls"], b["top"], b["h"],
          ("img %sx%s ar %s" % (b["img"].get("w"), b["img"].get("h"), b["img"].get("ar"))) if b["img"] else "-"))
print("\nGAPS", [g["px"] for g in data["gaps"]])
print("\nTYPE (unique sizes)")
seen = set()
for t in sorted(data["type"], key=lambda x: -x["fs"]):
    k = (t["fs"], t["lh"], t["fw"])
    if k in seen:
        continue
    seen.add(k)
    print("  %5.1fpx / lh %s / w%s / %-22s %s" % (t["fs"], t["lh"], t["fw"], str(t["ff"])[:22], t["t"][:40]))
