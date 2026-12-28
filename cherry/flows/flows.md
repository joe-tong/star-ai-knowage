# Cherry Studio 企业版公开入口

Playwright + Chromium 桌面视口 1440 × 900，空白浏览器上下文。云环境首次连接出现 ERR_CERT_AUTHORITY_INVALID，允许证书错误后首页返回 HTTP 200。未确认服务器证书可信性。交互截图关闭了媒体和字体下载，仅用于说明状态。

## 入口与权限

- 无账号可见产品介绍、案例展示、定价入口和咨询入口。首页明确说明客户端交互体验使用内置示例数据与结果，不能据此认定有真实 AI 服务。
- 登录链接指向 https://e.cherryai.com.cn/login ，开通组织、创建团队与企业组织指向 https://e.cherryai.com.cn/signup 。已去除跟踪参数。未进入登录或注册流程。
- 个人版指向外站，私有化联系专家入口指向咨询弹窗。邮件链接为 bd@cherry-ai.com。未发送邮件、提交咨询或验证实际订单。
- 定价 #pricing、产品 #product、组织管理 #governance、员工工作台 #workplace、知识沉淀 #knowledge 为站内锚点。AI 员工链接至 /ai-employee，文档至 /docs/zh/，下载至 /download。
- 登录后权限、真实后台管理、表单校验及真实业务结果未验证。各入口以 DOM 读取为依据，实际操作另见 states.json。

## 复核结果

- states.json 记录浏览器实际点击，checks.json 复核 DOM 激活状态。默认工作 Agent。逐个切换至多模型对话、知识库、绘图、编码搭档、翻译、定时任务及返回工作 Agent，选中项依次变化，地址保持首页。客户端、模型和管理演示使用三个 iframe，内部操作未全测。
- 点击定价，地址变为 /#pricing。见 pricing.png。
- 咨询链接原始 href 含 ?enterprise-modal=contact。通过 DOM 点击后实测页面保持 /，右下角出现企业 AI 专家咨询面板，含问题输入框、添加企业顾问与请勿填写个人信息提示。见 check2.png。Esc 是否收起未核实。
- 资料悬停后呈现高亮，未确认是否另需点击展开。check1、check2、check5 三张复核图额外关闭图片下载以降低资源负担，缺图与原站视觉无关。
