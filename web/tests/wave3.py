from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
url=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:4173/'
log=['# V3 首屏波浪测试','',url+' · Playwright Chromium CSS 视口','']
def result(name,ok):
 log.append(('- 通过　' if ok else '- 失败　')+name)
 print(log[-1],flush=True)
 Path(__file__).with_suffix('.md').write_text('\n'.join(log)+'\n')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 p=b.new_page(viewport={'width':1440,'height':900},reduced_motion='no-preference')
 p.goto(url,wait_until='domcontentloaded')
 wave=p.locator('.hero svg.particles')
 wave.wait_for(timeout=6000)
 def check(name,running):
  p.wait_for_timeout(560)
  def state():return wave.evaluate("e=>Array.from(e.querySelectorAll('g'),g=>[getComputedStyle(g).animationPlayState,getComputedStyle(g).transform,getComputedStyle(g).animationName])")
  first=state();p.wait_for_timeout(320);last=state()
  for _ in range(10):
   if not running or all(a[1]!=c[1] for a,c in zip(first,last)):break
   p.wait_for_timeout(300);last=state()
  log.append('两帧计算样式 '+str(first)+' → '+str(last)+'\n')
  result(name,len(first)==2 and all(((a[0]=='running' and a[2]!='none') if running else (a[0]=='paused' or a[2]=='none')) and (a[1]!=c[1])==running for a,c in zip(first,last)))
 check('首屏两层粒子运行',True)
 p.evaluate("window.scrollTo({top:1300,behavior:'instant'})")
 p.wait_for_selector('.particles:not(.visible)',state='attached',timeout=10000)
 check('离屏暂停且变换保持不动',False)
 p.evaluate("window.scrollTo({top:0,behavior:'instant'})")
 check('返回首屏恢复播放',True)
 p.emulate_media(reduced_motion='reduce')
 check('减少动态效果时两层均停止位移',False)
 p.emulate_media(reduced_motion='no-preference')
 check('取消减少动态效果后恢复播放',True)
 for w in (320,375,390,768,1024,1280,1440,1920):
  p.set_viewport_size(dict(width=w,height=812));p.wait_for_timeout(260)
  x=p.evaluate("""()=>{let s=document.querySelector('.hero svg.particles'),img=document.querySelector('.hero img.wave'),a=s.getBoundingClientRect(),b=img.getBoundingClientRect();return [document.documentElement.scrollWidth, a.width,a.height, a.x===b.x&&a.y===b.y&&a.width===b.width&&a.height===b.height,getComputedStyle(s).pointerEvents==='none',img.naturalWidth]}""")
  result(f'{w}px 无横向溢出、粒子层与背景重合、点击穿透，波浪尺寸 {x[1]}×{x[2]}',x[0]==x[1]==w and x[2]>0 and all(x[3:]))
 b.close()
sys.exit(int(any('失败' in line for line in log)))
