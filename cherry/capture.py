from playwright.sync_api import sync_playwright
import json,sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 c=b.new_context(locale='zh-CN',reduced_motion='reduce')
 for path in sys.argv[1:]:
  for w,h in [(1440,900),(390,844),(768,1024),(320,568),(375,812),(1024,768),(1280,800),(1920,1080)]:
   p=c.new_page();p.set_viewport_size(dict(width=w,height=h))
   name='shots/'+(path.strip('/').replace('/','-') or 'home')+'-'+str(w)
   try:
    r=p.goto('https://enterprise.cherryai.com.cn'+path,wait_until='domcontentloaded',timeout=90000)
    p.wait_for_timeout(1800)
    txt=p.locator('body').inner_text()
    print(name,r.status,p.url,txt[:80],flush=True)
    data=p.evaluate("""()=>({text:document.body.innerText,links:[...document.links].map(a=>[a.innerText,a.href]),headings:[...document.querySelectorAll('h1,h2,h3')].map(e=>e.innerText),width:document.documentElement.scrollWidth,height:document.documentElement.scrollHeight})""")
    json.dump(data,open(name+'.json','w'),ensure_ascii=False,indent=2)
    p.screenshot(path=name+'-top.png')
    for y in range(h//2,min(data['height'],40000),int(h*.95)):
     p.evaluate('y=>window.scrollTo({top:y,behavior:"instant"})',y);p.wait_for_timeout(150)
    p.evaluate('window.scrollTo({top:0,behavior:"instant"})');p.wait_for_timeout(700)
    p.screenshot(path=name+'.jpg',quality=82,full_page=True,animations='disabled',timeout=120000)
   except Exception as e:print(e,flush=True)
   p.close()
