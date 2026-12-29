from playwright.sync_api import sync_playwright,expect
from pathlib import Path
import os
url=os.getenv("SITE","http://localhost:4173").rstrip('/')+'/enterprise-content/client-demo.html'
labels=['工作助手','知识库','多模型','翻译','绘图','代码','定时任务']
answers=['101 万元','10 个工作日','模型 B','Hello team','向新高度','function growth','09:00']
report=['# 员工工作台浏览器测试',url,'Chromium，预设数据和本地对话。未测试真实模型、服务端任务或跨会话持久化。']
errors=[]
def check(p):
 for selector in ['.desk','.stream','.bar','.tools','.wrap.end']:
  assert p.locator(selector).evaluate('(e)=>e.scrollWidth<=e.clientWidth+1'),selector
def sidebar(p):
 if not p.locator('aside').is_visible():p.locator('.bar button').click()
def test(p,w):
 p.goto(url+'?case=6')
 expect(p.locator('.bar b')).to_have_text(labels[6])
 for i,name in enumerate(labels):
  sidebar(p)
  p.get_by_role('button',name=name,exact=True).click()
  expect(p.locator('.bar b')).to_have_text(name)
  p.locator('.run').click()
  p.wait_for_timeout(490);expect(p.locator('article .reply')).to_contain_text(answers[i])
  if i==4:expect(p.locator('.poster')).to_be_visible()
  check(p)
 report.append(f'- {w}px 通过七场景切换、运行示例、答复内容及横向溢出检查。')
 p.locator('article .file').click()
 expect(p.locator('dialog')).to_be_visible()
 src=p.locator('dialog .reply').inner_text()
 p.locator('dialog button').click()
 t=p.locator('textarea')
 t.fill('   ')
 expect(p.locator('.go')).to_be_disabled()
 t.fill('查看原文')
 t.press('Enter')
 expect(p.locator('article .reply').nth(1)).to_have_text(src)
 t.fill('xyz09876')
 p.locator('.go').click()
 expect(p.locator('article .reply').nth(2)).to_contain_text('当前为本地演示')
 sidebar(p)
 p.locator('.new').click()
 expect(p.locator('article')).to_have_count(0)
 sidebar(p)
 p.locator('.past span').first.click()
 expect(p.locator('article')).to_have_count(3)
 sidebar(p)
 p.get_by_role('button',name='删除对话').first.click()
 sidebar(p)
 expect(p.locator('.past span')).to_have_count(6)
 p.reload()
 sidebar(p)
 expect(p.locator('.past p')).to_have_text('暂无对话')
 report.append(f'- {w}px 通过引用弹窗、空输入禁用、查看原文、无关问题提示、历史恢复与删除、刷新清空。')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 for w,h in [(1440,900),(320,568),(390,844)]:
  p=b.new_page(viewport={'width':w,'height':h},has_touch=w<700)
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_default_timeout(4000)
  try:test(p,w)
  except Exception as e:errors.append(f'{w}px {e}')
  p.close()
  print(report[-1],errors,flush=True)
 b.close()
Path(__file__).with_suffix('.md').write_text('\n\n'.join(report+['问题记录']+(errors or ['本轮未见断言失败或页面脚本异常。'])))
assert not errors
