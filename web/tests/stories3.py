from pathlib import Path
import os,json
from playwright.sync_api import sync_playwright, expect
base=os.getenv('SITE','http://localhost:4173').rstrip('/')
labels=['企业知识沉淀','客服','人事','销售','研发']
titles=['让制度问答有据可查','对照两种回复','报销清单','销售增长','代码保持一致']
expected=['年假','比较两种写作方案','查询员工差旅制度','10 月销售经营复盘','编写数据分析函数']
samples=['10 年至未满 20 年','新人第一次提问','行程单','电商','0.25']
faq=['只读取内置示例','最新文件','任务只显示计划预览']
out=[]
def exercise(p,width,motion,record):
 p.goto(base+'/',wait_until='domcontentloaded')
 picks=p.locator('#stories .picks button')
 expect(picks).to_have_count(5)
 expect(picks.first).to_have_attribute('aria-pressed','true')
 p.locator('#stories').evaluate("e=>e.scrollIntoView({behavior:'instant'})")
 p.locator('#stories.revealed').wait_for()
 def anim(selector):
  a=p.locator(selector).first.evaluate("e=>getComputedStyle(e).animationName")
  assert (a=='none')==(motion=='reduce'), (selector,a)
  return a
 record['entry']=anim('#stories')
 for i,label in enumerate(labels):
  record['stage']=label
  button=picks.nth(i)
  expect(button).to_have_text(label)
  button.click()
  expect(button).to_have_attribute('aria-pressed','true')
  expect(p.locator('.picks button[aria-pressed=true]')).to_have_count(1)
  expect(p.locator('.story h3')).to_contain_text(titles[i])
  expect(p.locator('.sample')).to_contain_text(samples[i])
  record['sceneAnimation']=anim('.story')
  if i<4:record['rowAnimation']=anim('.story .row')
  if i==3:
   assert p.locator('.story .row i').evaluate_all('els=>els.map(e=>e.style.width)')==['100%','66%','36%']
  assert p.evaluate("""()=>document.documentElement.scrollWidth<=innerWidth+1&&[...document.querySelectorAll('.story,.story .sample,.story pre,.story .row,.questions,.picks')].every(e=>e.scrollWidth<=e.clientWidth+1)""")
  if width in (320,1440):
   p.locator('.story .copy button').click()
   expect(p.locator('.desk h1:visible' if i else '.frame .chat:visible')).to_contain_text(expected[i])
   expect(p.locator('.switcher button').nth(int(i!=0))).to_have_attribute('aria-pressed','true')
   p.evaluate("window.scrollTo({top:document.querySelector('#stories').offsetTop-80,behavior:'instant'})")
  record['scenes'].append(label)
 for i,text in enumerate(faq):
  record['stage']='FAQ'+str(i+1)
  d=p.locator('.questions details').nth(i)
  answer=d.locator('p')
  expect(answer).to_be_hidden()
  d.locator('summary').click()
  expect(answer).to_be_visible()
  expect(answer).to_contain_text(text)
  record['faqAnimation']=anim('.questions details[open] p')
  d.locator('summary').press('Enter')
  expect(answer).to_be_hidden()
  record['faq']+=1
 if width in (320,1440):
  record['stage']='切换知识问答后重新进入年假场景'
  p.locator('.switcher button').first.click()
  p.locator('.frame .middle header button').click()
  expect(p.locator('.frame .chat .q')).to_contain_text('第三季度')
  p.locator('.picks button').first.click()
  p.locator('.story .copy button').click()
  expect(p.locator('.frame .chat .q')).to_contain_text('年假')
  record['revisit']=True
 record['stage']='done'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 for width in (320,1440,390,375,768,1024,1280,1920):
  for motion in (['reduce','no-preference'] if width in (320,1440) else ['reduce']):
   p=b.new_page(viewport={'width':width,'height':844},reduced_motion=motion)
   p.set_default_timeout(6000)
   rec=dict(width=width,motion=motion,scenes=[],faq=0,errors=[],cta=width in (320,1440))
   p.on('pageerror',lambda e:rec['errors'].append(str(e)))
   try:exercise(p,width,motion,rec)
   except Exception as exc:rec['errors'].append(str(exc)[:450] or 'Assertion failed at '+rec.get('stage','load'))
   p.close()
   out.append(rec)
   print(rec,flush=True)
   Path(__file__).with_suffix('.json').write_text(json.dumps(dict(site=base,results=out),ensure_ascii=False,indent=2))
 b.close()
assert all(not r['errors'] for r in out)
