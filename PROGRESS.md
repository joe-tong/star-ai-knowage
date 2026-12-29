# Star AI · 当前目标
- v3 已在本地完成交互动效、八档响应式检查、年假入口修复与回归。待确认发布及线上复测。详见 web/ACCEPTANCE.md。
- v2 已切换到 Vue Router 和页内交互演示。保留独立链接，已在 Sites 公开。

参考站 https://enterprise.cherryai.com.cn/ 。已确认 Star AI 轻量产品官网方向。采集、需求、开发和浏览器回归见 cherry 与 web。当前线上为 v2。

## 历史记录 · WeKnora（已停止）

### WeKnora 早期连接记录
- [x] Git 初始化，三个 Agent 分工实测，Python Playwright 1.62.0 可用。
- [x] 找到 https://github.com/anthropics/skills/tree/main/skills/webapp-testing 和 https://github.com/nextlevelbuilder/ui-ux-pro-max-skill 的技能说明。Website Replica 有多个候选（含 https://github.com/Zhaohls/codex-website-replica ），未确认指定来源。三项均未安装。当前路径未检出 Lighthouse 和 axe-core。
- [ ] 云代理 CONNECT 403，共享 Chrome 和自动化浏览器均报 ERR_TUNNEL_CONNECTION_FAILED。无法判断原站状态或登录要求。截图仅为错误页。
- [ ] 所有原站页面、控件、权限、视觉、资源和业务流程待采集。恢复访问后继续，采集完成先汇报。未开始开发。

- [x] 补充采集腾讯开源版 0.9.3，见 oss/report.md。官网线上核验仍受阻，暂停待确认基线。
