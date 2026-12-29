# Star AI v3
站内导航由 Vue Router 的 History 模式处理。静态目录仍生成 24 个入口供深链和刷新使用。产品体验支持页内切换，状态只在当前体验页内保留。独立页为新的演示实例。
企业知识库产品介绍与交互演示，使用 Vue 3、TypeScript、Vite 和 Lucide。参考 Cherry Studio 企业站的公开展示流程。所有产品示例均为本地数据。未依赖 Cherry、WeKnora、真实账号或外部 API。

## 运行与恢复
建议使用 Node.js 24。解压 01-source.zip，在含 package.json 的目录运行 npm ci，然后 npm run dev。构建使用 npm run build。执行 npm run preview -- --port 4173 可复测。02-static.zip 解压后运行 python3 -m http.server 3000，浏览器打开 http://localhost:3000/ 。必须从域名根路径提供文件，不能直接双击 HTML。部署时将 dist 全部内容放在静态站点根目录，开启目录 index.html。希望未知文档显示站内提示时需另配 SPA fallback。Sites 公开版为 v2，v3 待确认。
 
解压完整包后用 sha256sum -c SHA256SUMS.txt 复核各独立包。06-git.zip 解压后用 git clone history.bundle star-ai-know 恢复 Git，进入 web 目录安装依赖。历史含早期参考资料。05-reference.zip 为当前 Cherry 目标采集资料。
 
## 测试
04-tests.zip 解压到源码的 tests 目录。Python 依赖 playwright 和 pillow，测试机 Chromium 路径 /usr/bin/chromium。运行 4173 预览后在源码根目录分别执行 python tests/home.py、python tests/work.py、python tests/docs.py、python tests/console.py、python tests/test.py。最后一项输出每页 axe 违规列表与宽度异常。Lighthouse 报告为本地移动端模拟，指标会受机器负载影响。
 
## 上线前
所有案例、方案、用量和权限均用于演示。会话与管理设置刷新重置，主题偏好保存在浏览器。咨询仅下载本地草稿，下载页提供示例资料。需补充实际商务渠道、正式价格、产品可用能力与合规文本。不得将样例当作真实客户数据或模型效果。

## v2 路由与体验框回归
在 dist 下运行 python3 -m http.server 3000，另开终端在源码根目录运行 python tests/spa.py。该脚本通过页面全局标记校验站内导航未重载，同时验证切换体验分区时保留状态。首页的 #knowledge、#workplace、#models、#governance 分别定位知识问答、员工工作台、模型管理和组织管理。咨询草稿与示例文件使用原生下载。页面刷新或独立打开会初始化一个新体验。

## v3 动效回归
本地以 4173 提供 v3 预览，执行 python tests/desk3.py、python tests/wave3.py 和 python tests/stories3.py。性能对比用 Python 静态服务分别在 4312 和 3000 端口提供 v2 和 v3 的静态包，再运行 bash tests/lh3.sh。分数随设备负载变化。
