from playwright.sync_api import sync_playwright
import json
from pathlib import Path
out=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 for w,h in [(1440,900),(390,844),(768,1024),(320,568),(375,812),(1024,768),(1280,800),(1920,1080)]:
  p=b.new_page(viewport=dict(width=w,height=h),locale='zh-CN')
  for name,path in [('home','/'),('docs','/docs/'),('models','/docs/models')]:
   p.goto('http://127.0.0.1:3131'+path,wait_until='domcontentloaded')
   p.wait_for_timeout(850)
   p.evaluate("async()=>{await document.fonts.ready;for(const i of document.images)i.loading='eager'}")
   p.wait_for_timeout(350)
   print(w,p.title(),p.url,flush=True)
   p.screenshot(path=f'{name}-{w}.png',full_page=True,animations='disabled')
   out.append(dict(width=w,path=p.url,title=p.title(),controls=p.locator('a,button,input').evaluate_all("els=>els.filter(e=>e.getClientRects().length).map(e=>[e.innerText||e.ariaLabel,e.getAttribute('href'),e.disabled])")))
  p.close()
 b.close()
Path('browser.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))
