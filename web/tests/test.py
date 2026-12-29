from playwright.sync_api import sync_playwright
import json
from PIL import Image
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 p=b.new_page();p.set_default_timeout(5000)
 p.on('pageerror',lambda e:print('ERR',e,flush=True))
 for path in ['/','/ai-employee','/download','/docs/zh/','/enterprise-content/client-demo.html','/enterprise-content/admin-demo.html','/enterprise-content/models-demo.html']:
  p.goto('http://localhost:4173'+path);p.wait_for_selector('#app > *');p.wait_for_timeout(350)
  for w in [1440,390,320,375,768,1024,1280,1920]:
   p.set_viewport_size(dict(width=w,height=900));p.wait_for_timeout(100)
   sw=p.evaluate('document.documentElement.scrollWidth')
   if sw>w: print('overflow',path,w,sw,flush=True)
   if path=='/' and w in [1440,390]:
    p.screenshot(path=f'tests/home{w}.png');im=Image.open(f'tests/home{w}.png');im.thumbnail((850,560));im.save(f'/tmp/h{w}.png')
  p.add_script_tag(path='node_modules/axe-core/axe.min.js')
  print(path,p.evaluate("async()=> (await axe.run()).violations.map(v=>[v.id,v.nodes.length,v.nodes[0].target])"),flush=True)
 b.close()
