from playwright.sync_api import sync_playwright,expect
from pathlib import Path
import os
url=os.getenv('SITE','http://localhost:4173').rstrip('/')+'/enterprise-content/client-demo.html'
rows=['# V3 工作台浏览器交叉测试',url,'仅测试本地预设问答，未连接真实模型。']
fail=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium')
 for motion,w in [('no-preference',1440),('reduce',390)]:
  p=b.new_page(viewport={'width':w,'height':850},reduced_motion=motion)
  p.on('pageerror',lambda e:fail.append(str(e)))
  p.set_default_timeout(5000)
  try:
   p.goto(url,wait_until='domcontentloaded')
   reply=p.locator('article .reply').first
   p.locator('.run').click()
   if motion=='no-preference':
    p.wait_for_function("document.querySelector('article .reply')?.textContent.startsWith('10 月')")
    p.locator('.stop').click()
    expect(p.locator('article [role=status]')).to_have_text('已停止生成')
    partial=reply.inner_text()
    p.wait_for_timeout(500)
    assert partial and '退货率' not in partial and reply.inner_text()==partial
    p.locator('.retry').click()
    rows.append('1440px 流式输出中途停止，已显示文本保持不变，随后在原消息重试。')
   expect(reply).to_contain_text('退货率')
   expect(reply).to_contain_text('101 万元')
   expect(reply).to_have_attribute('aria-busy','false')
   expect(p.locator('article')).to_have_count(1)
   if motion=='reduce':
    assert p.locator('.brief').evaluate('e=>getComputedStyle(e).animationName')=='none'
    p.evaluate("""()=>{window.states=[];let el=document.querySelector('article .reply');new MutationObserver(()=>states.push(el.textContent)).observe(el,{childList:true,characterData:true,subtree:true})}""")
    p.locator('.retry').click()
    p.wait_for_function("states.some(x=>x.includes('退货率'))")
    updates=p.evaluate("states.filter(x=>x.startsWith('10 月'))")
    assert len(updates)==1,updates
    rows.append('390px 减少动态效果下，示例卡片无动画，重试时正文一次完整输出。')
   p.locator('textarea').fill('查看原文')
   p.locator('.go').click()
   expect(p.locator('article .reply').last).to_contain_text('20 → 18')
   rows.append(f'{w}px 模拟销售复盘、重试后单条消息、原文追问通过。')
  except Exception as e:fail.append(f'{w}px {e!r}')
  p.close()
 b.close()
out='\n\n'.join(rows+(fail or ['无断言失败或页面脚本异常。']))
Path(__file__).with_suffix('.md').write_text(out)
print(out)
assert not fail
