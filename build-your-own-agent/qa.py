#!/usr/bin/env python3
"""排版体检：检查 HTML 元素越界、容器滚动溢出、SVG 文字出框。
自动调用本机无头 Chrome/Chromium 输出 CLEAN 或具体越界项（退出码非 0）。
"""
import html as H
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent.resolve()
src = (ROOT / "index.html").read_text(encoding="utf-8")

CHECK = r"""
<script>
window.addEventListener('load', function(){
  setTimeout(function(){
    var out=[], slides=document.querySelectorAll('.slide');
    slides.forEach(function(sl,i){
      var prev=sl.style.display; sl.style.display='flex';
      var sb=sl.getBoundingClientRect();
      // 1) HTML 元素越界
      sl.querySelectorAll('*').forEach(function(el){
        if(el.tagName==='svg'||el.closest('svg')) return;
        var r=el.getBoundingClientRect();
        if(r.width===0&&r.height===0) return;
        if(r.bottom>sb.bottom-8||r.right>sb.right-4||r.top<sb.top-4||r.left<sb.left-4){
          out.push('S'+(i+1)+' OVERFLOW <'+el.tagName.toLowerCase()+' class="'+(el.className&&el.className.baseVal===undefined?el.className:'')+'"> '+
            'box='+Math.round(r.left-sb.left)+','+Math.round(r.top-sb.top)+','+Math.round(r.right-sb.left)+','+Math.round(r.bottom-sb.top)+
            ' txt="'+(el.textContent||'').trim().slice(0,40)+'"');
        }
      });
      // 2) 主体溢出容器（滚动条）
      sl.querySelectorAll('.cards,.s-body,.figure,table,.stack,.kpis').forEach(function(el){
        if(el.scrollHeight>el.clientHeight+3) out.push('S'+(i+1)+' SCROLL-Y '+el.className+' '+el.scrollHeight+'>'+el.clientHeight);
        if(el.scrollWidth>el.clientWidth+3) out.push('S'+(i+1)+' SCROLL-X '+el.className+' '+el.scrollWidth+'>'+el.clientWidth);
      });
      // 3) SVG 内 text 超出 viewBox
      sl.querySelectorAll('svg').forEach(function(svg){
        var vb=(svg.getAttribute('viewBox')||'').split(/\s+/).map(Number);
        if(vb.length!==4) return;
        svg.querySelectorAll('text').forEach(function(t){
          try{
            var bb=t.getBBox();
            if(bb.x+bb.width>vb[0]+vb[2]+1||bb.y+bb.height>vb[1]+vb.slice(3)[0]+1||bb.x<vb[0]-1){
              out.push('S'+(i+1)+' SVG-TEXT-OUT x='+Math.round(bb.x)+' w='+Math.round(bb.width)+' end='+Math.round(bb.x+bb.width)+'/'+(vb[0]+vb[2])+
                ' y='+Math.round(bb.y+bb.height)+'/'+(vb[1]+vb[3])+' "'+t.textContent.slice(0,34)+'"');
            }
          }catch(e){}
        });
      });
      sl.style.display=prev;
    });
    var pre=document.createElement('pre'); pre.id='qa-out';
    pre.textContent='QA_BEGIN\n'+(out.length?out.join('\n'):'CLEAN')+'\nQA_END';
    document.body.appendChild(pre);
  }, 900);
});
</script>
"""

qa_path = ROOT / "qa.html"
qa_path.write_text(src.replace("</body>", CHECK + "\n</body>"), encoding="utf-8")

chrome = (
    shutil.which("google-chrome")
    or shutil.which("chromium")
    or shutil.which("chromium-browser")
    or ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        if pathlib.Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome").exists()
        else None)
)

if not chrome:
    print("qa.html written (no headless Chrome found)")
    sys.exit(0)

res = subprocess.run(
    [chrome, "--headless", "--no-sandbox", "--disable-gpu",
     "--window-size=1280,720", "--virtual-time-budget=3000",
     "--dump-dom", f"file://{qa_path}"],
    capture_output=True, text=True
)
qa_path.unlink(missing_ok=True)

m = re.search(r'<pre id="qa-out">(.*?)</pre>', res.stdout, re.S)
if not m:
    print("QA probe failed to capture output", file=sys.stderr)
    sys.exit(2)

body = H.unescape(m.group(1)).strip()
report = body[body.index("QA_BEGIN") + 8: body.rindex("QA_END")].strip()
print(report)
if report != "CLEAN":
    sys.exit(1)
