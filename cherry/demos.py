from playwright.sync_api import sync_playwright
import json
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 for k in ('client','models','admin'):
  p=b.new_page(viewport=dict(width=1280,height=800))
  r=p.goto('https://enterprise.cherryai.com.cn/enterprise-content/'+k+'-demo.html',wait_until='domcontentloaded',timeout=60000)
  p.wait_for_timeout(1300)
  print(k,r.status,p.locator('body').inner_text()[:60],flush=True)
  json.dump(p.locator('body').inner_text(),open('shots/demo-'+k+'.json','w'),ensure_ascii=False)
  p.screenshot(path='shots/demo-'+k+'.png');p.close()
