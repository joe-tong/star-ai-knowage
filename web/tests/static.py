from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 p=b.new_page();p.set_default_timeout(12000)
 origin=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:3000'
 p.goto(origin+'/');p.locator('.heroIntro h1').wait_for()
 p.locator('nav a[href="/ai-employee"]').click()
 p.get_by_text('差旅问答',exact=True).click()
 p.get_by_text('进入工作台').click()
 p.get_by_text('查询员工差旅制度').first.wait_for()
 print('PASS AI 员工跳转与差旅工作台')
 p.goto(origin+'/download')
 with p.expect_download() as d:p.get_by_text('下载示例资料').click()
 print('PASS',d.value.suggested_filename)
 for name in ['models','admin']:
  p.goto(origin+'/enterprise-content/'+name+'-demo.html');p.locator('main').wait_for()
  print('PASS',p.title())
 b.close()
