from playwright.sync_api import sync_playwright, Error
import json,datetime
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 p=b.new_page(viewport={'width':1440,'height':900})
 d=dict(url='https://weknora.weixin.qq.com/',time=datetime.datetime.now(datetime.timezone.utc).isoformat(),browser=b.version,failures=[],viewport=[1440,900],routes=[])
 p.on('requestfailed', lambda r:d['failures'].append([r.url,r.failure]))
 try:
  r=p.goto(d['url'],timeout=20000)
  d['status']=r.status
 except Error as e:d.update(status=None,error=str(e))
 p.wait_for_timeout(1600)
 d.update(title=p.title(),location=p.url,text=p.locator('body').inner_text()[:1200])
 if d['status']==200:d['routes']=p.locator('a[href]').evaluate_all('(a)=>a.map(el=>[el.innerText,el.href])')
 p.screenshot(path='desktop.png')
 print(str(d)[:1600])
 open('routes.json','w').write(json.dumps(d,ensure_ascii=False,indent=2))
 b.close()
