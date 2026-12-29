from playwright.sync_api import sync_playwright,expect
from pathlib import Path
import sys
root=(sys.argv[1] if len(sys.argv)>1 else 'http://localhost:4173').rstrip('/')+'/docs/zh/'
report=['# 文档独立测试','',root+' · Playwright / Chromium · CSS 视口模拟','']
errors=[]
def passed(name):
 print(name,flush=True)
 report.append('- 通过　'+name)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 p=b.new_page(viewport=dict(width=1440,height=900))
 p.set_default_timeout(4000)
 p.on('pageerror',lambda e:errors.append(str(e)))
 title=p.locator('.docs h1')
 search=p.locator('.docs input')
 def heading(name):expect(title).to_have_text(name,timeout=4000)
 p.goto(root)
 heading('产品介绍')
 links=p.locator('.docs nav a').evaluate_all('els=>els.map(e=>[e.href,e.textContent.trim()])')
 assert len(links)>=10
 for link,name in links:
  p.goto(link)
  heading(name)
  expect(p.locator('.docs nav [aria-current]')).to_have_text(name)
 passed(str(len(links))+' 个目录链接直达、标题和当前条目')
 p.goto(root)
 p.locator('.docs .next').click()
 heading('开通与上手')
 p.go_back();heading('产品介绍')
 p.go_forward();heading('开通与上手')
 p.locator('.docs .pager a').first.click();heading('产品介绍')
 passed('下一页、浏览器后退及前进、上一页')
 p.keyboard.press('Control+k');expect(search).to_be_focused()
 search.fill('zzzzzzzzzz')
 expect(p.locator('.docs nav p')).to_have_text('未找到匹配文档')
 search.press('Escape');expect(search).to_have_value('')
 search.fill('知识库管理');search.press('Enter');heading('知识库管理')
 passed('快捷键、空结果、Esc 重置、回车进入搜索结果')
 for w in (320,375,390,768,1024,1280,1440,1920):
  p.set_viewport_size(dict(width=w,height=800))
  p.goto(root);heading('产品介绍')
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),w
  if w<=800:
   p.locator('.docs .toggle').click()
   search.fill('开通与上手')
   p.locator('.docs nav a').first.click();heading('开通与上手')
   expect(search).not_to_be_visible()
   p.keyboard.press('Control+k');expect(search).to_be_focused()
   p.keyboard.press('Escape');expect(search).not_to_be_visible()
  else:expect(search).to_be_visible()
  passed(str(w)+'px 首页无横向溢出，'+('移动菜单、搜索跳转、快捷键展开与关闭' if w<=800 else '侧栏搜索可见'))
 p.goto(root+'missing-article/');heading('未找到此文档')
 p.locator('.docs article a').click();heading('产品介绍')
 passed('未知文档及返回首页')
 assert not errors,errors
 passed('上述操作无未捕获页面异常')
 b.close()
Path(__file__).with_suffix('.md').write_text('\n'.join(report)+'\n')
