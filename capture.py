"""python -m pip install playwright
python -m playwright install chromium
python capture.py
使用独立无登录浏览器。完成后检查 public.zip 再分享。"""
from playwright.sync_api import sync_playwright
import zipfile,json
from urllib.parse import urlsplit
url='https://weknora.weixin.qq.com/'
with sync_playwright() as p, zipfile.ZipFile('public.zip','w',zipfile.ZIP_DEFLATED) as z:
 b=p.chromium.launch(headless=False)
 for w,h in [(390,844),(768,1024),(1440,900),(320,568),(375,812),(1024,768),(1280,800),(1920,1080)]:
  page=b.new_page(viewport=dict(width=w,height=h))
  r=page.goto(url,wait_until='domcontentloaded')
  page.wait_for_timeout(3000)
  if not r.ok or urlsplit(page.url).hostname!=urlsplit(url).hostname: break
  z.writestr(f'{w}.png',page.screenshot(full_page=True))
  data=page.evaluate("""() => [...document.querySelectorAll('a,button,h1,h2,img,nav,input,footer')].map(e=>{
   const s=getComputedStyle(e),u=e.href||e.currentSrc||'';
   return {tag:e.tagName,text:e.innerText||e.alt||e.placeholder,rect:e.getBoundingClientRect(),font:s.font,color:s.color,background:s.backgroundColor,padding:s.padding,radius:s.borderRadius,url:/^https?:/.test(u)?u.split(/[?#]/)[0]:''}
  })""")
  z.writestr(f'{w}.json',json.dumps(data,ensure_ascii=False,indent=2))
  page.close()
 b.close()
