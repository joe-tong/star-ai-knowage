"""Run with python tests/console.py against a running preview."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
base=os.getenv("BASE_URL","http://localhost:4173").rstrip('/')
errors=[]
results=[]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium')
 p=b.new_page(locale="zh-CN")
 p.set_default_timeout(3500)
 p.on("pageerror",lambda e: errors.append(str(e)))
 p.on("console",lambda m: errors.append(m.text) if m.type=="error" else None)
 def check(label):
  ext=p.evaluate("""()=>[document.body.scrollWidth-innerWidth,...[...document.querySelectorAll('.grid label,header,.model')].map(e=>e.scrollWidth-e.clientWidth)]""")
  if max(ext)>1: errors.append(f'{size}px {label} +{max(ext)}px')
 def btn(n):return p.get_by_role('button',name=n,exact=True)
 def go(mode):
  assert p.goto(f'{base}/enterprise-content/{mode}-demo.html').ok
  p.locator('article').wait_for()
  assert p.locator('header a').get_attribute('href')=='/'
 for size in [320,375,390,768,1024,1280,1440,1920]:
  p.set_viewport_size({'width':size,'height':850})
  go('admin')
  check('分组权限')
  access=p.get_by_role('checkbox').first
  access.uncheck()
  p.locator('#domains').fill("docs.example.org")
  btn("应用演示配置").click()
  assert '已应用' in p.get_by_role('status').inner_text()
  group=p.locator('select').first
  group.select_option(index=1)
  assert p.locator('#domains').input_value()!='docs.example.org'
  group.select_option(index=0)
  assert not access.is_checked() and p.locator('#domains').input_value()=='docs.example.org'
  btn('用量控制').click()
  check('用量控制')
  monthly=p.get_by_role('spinbutton').nth(2)
  monthly.fill('-1')
  btn('保存演示额度').click()
  assert not monthly.evaluate('e=>e.validity.valid')
  monthly.fill('4567')
  btn('保存演示额度').click()
  assert p.locator('progress').evaluate('e=>e.max')==4567
  btn('用量统计').click()
  group.select_option(index=1)
  p.locator('select').last.select_option(index=1)
  btn('查看 Token').click()
  assert 'Token' in p.locator('h2').first.inner_text()
  check('用量统计')
  btn('排行榜').click()
  group.select_option(index=1)
  p.locator('select').last.select_option(index=1)
  assert '李敏' in p.locator('tbody tr').nth(1).inner_text()
  check('排行榜')
  btn('AI 员工').click()
  for i in range(3):
   btn('试运行').nth(i).click()
   assert '示例结果' in p.get_by_role('status').inner_text()
   btn('收起结果').click()
  check('AI 员工')
  go('models')
  check('模型目录')
  search=p.get_by_role('searchbox')
  search.fill('NONE')
  assert p.locator('.model').count()==0
  btn('清空搜索').click()
  assert p.locator('.model').count()==4
  search.fill('FLASH')
  assert p.locator('.model').count()==3
  for i in range(2):p.get_by_role('checkbox').nth(i).check()
  check('批量选择')
  btn('停用所选').click()
  assert btn('启用').count()==2
  btn('启用').first.click()
  assert btn('启用').count()==1
  p.get_by_role('checkbox').nth(1).check()
  btn('启用所选').click()
  assert btn('停用').count()==3
  btn('停用').first.click()
  p.reload()
  btn('停用').first.wait_for()
  assert btn('停用').count()==4
  results.append(f'- {size}px 两页交互断言通过')
 b.close()
Path(__file__).with_suffix('.md').write_text('# 控制台演示测试\n\nPlaywright + Chromium，'+base+'。仅覆盖本地模拟操作。分组隔离、配置提交、负值拦截、保存月额度、统计维度、排行、三种试运行、模型检索与清空、单项与批量开关、刷新重置。检测页面和表单关键区域横向溢出、JS 与控制台错误。未测实际权限、服务端和第三方调用。\n\n'+'\n'.join(results)+'\n\n'+('异常记录\n\n'+'\n'.join(errors) if errors else '未发现受检区域溢出或脚本与控制台错误。')+'\n')
print(results,errors)
assert not errors
