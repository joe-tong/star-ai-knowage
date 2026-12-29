from playwright.sync_api import sync_playwright
from pathlib import Path
from urllib.request import build_opener,ProxyHandler
import sys
origin=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:3000'
op=build_opener(ProxyHandler({}))
for f in Path('dist').rglob('*'):
 if f.is_file():assert op.open(origin+'/'+str(f.relative_to('dist'))).read()==f.read_bytes()
print('静态产物字节一致',len(list(Path('dist').rglob('*.html'))),flush=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 p=b.new_page()
 for path in ['/','/ai-employee/']:
  p.goto('http://localhost:3000'+path);p.wait_for_selector('.wave',state='attached')
  for w in [320,375,390,768,1024,1280,1440,1920]:
   p.set_viewport_size(dict(width=w,height=900));p.wait_for_timeout(150)
   assert p.evaluate('document.documentElement.scrollWidth')<=w
   p.locator('img.wave').evaluate('e=>e.decode()')
   assert p.locator('img.wave').evaluate('e=>getComputedStyle(e).objectFit')=='cover'
   if path=='/' and w in [390,1440]:p.screenshot(path=f'tests/home{w}.png')
  print(path,'八档宽度与背景通过',flush=True)
 b.close()
