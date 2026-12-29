# Star AI v1
企业知识库产品介绍与交互演示，使用 Vue 3、TypeScript、Vite 和 Lucide。参考 Cherry Studio 企业站的公开展示流程。所有产品示例均为本地数据。未依赖 Cherry、WeKnora、真实账号或外部 API。

## 运行与恢复
建议使用 Node.js 24。解压 01-source.zip，在含 package.json 的目录运行 npm ci，然后 npm run dev。构建使用 npm run build。执行 npm run preview -- --port 4173 可复测。02-static.zip 解压后运行 python3 -m http.server 3000，浏览器打开 http://localhost:3000/ 。必须从域名根路径提供文件，不能直接双击 HTML。部署时将 dist 全部内容放在静态站点根目录，开启目录 index.html。希望未知文档显示站内提示时需另配 SPA fallback。Sites 未发布。
 
解压完整包后用 sha256sum -c SHA256SUMS.txt 复核各独立包。06-git.zip 解压后用 git clone history.bundle star-ai-know 恢复 Git，进入 web 目录安装依赖。历史含早期参考资料。05-reference.zip 为当前 Cherry 目标采集资料。
 
## 测试
04-tests.zip 解压到源码的 tests 目录。Python 依赖 playwright 和 pillow，测试机 Chromium 路径 /usr/bin/chromium。运行 4173 预览后在源码根目录分别执行 python tests/home.py、python tests/work.py、python tests/docs.py、python tests/console.py、python tests/test.py。最后一项输出每页 axe 违规列表与宽度异常。Lighthouse 报告为本地移动端模拟，指标会受机器负载影响。
 
## 上线前
所有案例、方案、用量和权限均用于演示。会话与管理设置刷新重置，主题偏好保存在浏览器。咨询仅下载本地草稿，下载页提供示例资料。需补充实际商务渠道、正式价格、产品可用能力与合规文本。不得将样例当作真实客户数据或模型效果。
