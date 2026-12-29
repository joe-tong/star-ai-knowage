from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 for w in (1440,390,320,768):
  p=b.new_page(viewport={'width':w,'height':900});p.set_default_timeout(9000)
  errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto('http://localhost:3000/');p.locator('.switcher').wait_for()
  p.evaluate('window.__star=123')
  def panel(i):
   p.locator('.switcher button').nth(i).click()
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert p.evaluate('window.__star===123')
   if i:assert p.locator('.surface:visible').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  p.locator('.heroIntro .primary').click()
  p.locator('.run').click()
  p.get_by_text('10 月销售额',exact=False).wait_for()
  panel(2);p.get_by_role('button',name='停用',exact=True).first.click()
  panel(3);p.get_by_role('checkbox').first.uncheck()
  panel(1);p.get_by_text('10 月销售额',exact=False).wait_for()
  if w in (1440,390):p.screenshot(path=f'tests/inline{w}.png')
  panel(2);assert p.get_by_role('button',name='停用',exact=True).count()==3
  panel(3);assert not p.get_by_role('checkbox').first.is_checked()
  panel(0)
  p.locator('#scenarios .choices button').nth(1).click()
  p.locator('.desk h1').get_by_text('查询员工差旅制度').wait_for()
  p.locator('.expand').click();p.wait_for_url('**/client-demo.html?case=1')
  p.go_back();p.locator('.switcher').wait_for()
  if w<951:p.get_by_label('导航菜单').click()
  p.locator('.nav nav a[href="/docs/zh/"]').click()
  p.locator('.docs .next').click();p.wait_for_url('**/quickstart/')
  p.go_back();p.wait_for_url('**/docs/zh/');p.go_forward();p.wait_for_url('**/quickstart/')
  p.locator('.logo').click();p.locator('.switcher').wait_for()
  assert p.evaluate('window.__star===123') and not errors,errors
  print(w,'PASS',flush=True);p.close()
