# 官网开源版路由清单

依据 Tencent/WeKnora 的 website-docs 目录，VERSION 为 0.9.3。全部为源码证据，线上路径、版本与权限尚未验证。共 79 篇侧栏文档、首页、模型评测页和文档跳转入口。另列 4 个未入侧栏的 Markdown 样例，需核验构建结果。

## 导航与重定向

shared/header.ts 定义如下导航，另有仓库地址 https://github.com/Tencent/WeKnora 。

- 产品能力 → `/#capabilities`
- v0.9.3 → `/#release`
- 企业案例 → `/#adopters`
- 生态集成 → `/#ecosystem`
- 企业部署 → `/#enterprise`
- 文档 → `/docs/`
- 模型评测 → `/docs/models`
  - LLM → `/docs/models#llm`
  - Embed → `/docs/models#embed`
  - Rerank → `/docs/models#rerank`
  - 数据集 → `/docs/models#dataset`

`/docs` → `/docs/`，HTTP 308，依据 deploy/nginx.conf。

`/docs/` → `/docs/01-getting-started/03-quickstart.html`，meta refresh + location.replace（JS 保留查询及锚点），依据 index.md。
 
.vitepress/config.mts 定义七组侧栏及无扩展名链接。deploy/nginx.conf 对文档依次查找路径、.html 文件和目录，错误页分别为 /docs/404.html 和 /404.html。

## 路由与文件

|分组|页面|路径|源码|
|---|---|---|---|
|首页||`/`|`homepage/app/page.tsx`|
|模型评测||`/docs/models`|`homepage/app/docs/models/page.tsx`|
|文档入口||`/docs/`|`index.md`|
|快速开始|WeKnora 产品介绍|`/docs/01-getting-started/01-introduction`|`01-getting-started/01-introduction.md`|
|快速开始|安装部署|`/docs/01-getting-started/02-installation`|`01-getting-started/02-installation.md`|
|快速开始|快速上手|`/docs/01-getting-started/03-quickstart`|`01-getting-started/03-quickstart.md`|
|快速开始|配置详解|`/docs/01-getting-started/04-configuration`|`01-getting-started/04-configuration.md`|
|快速开始|常见问题与升级排障|`/docs/01-getting-started/05-troubleshooting`|`01-getting-started/05-troubleshooting.md`|
|快速开始|ParadeDB 存量库升级|`/docs/01-getting-started/06-paradedb-upgrade`|`01-getting-started/06-paradedb-upgrade.md`|
|架构|总体架构|`/docs/02-architecture/01-overview`|`02-architecture/01-overview.md`|
|架构|Go 后端设计|`/docs/02-architecture/02-backend-design`|`02-architecture/02-backend-design.md`|
|架构|文档入库流程（Document Ingestion Pipeline）|`/docs/02-architecture/03-document-pipeline`|`02-architecture/03-document-pipeline.md`|
|架构|检索问答全流程（RAG Pipeline）|`/docs/02-architecture/04-rag-pipeline`|`02-architecture/04-rag-pipeline.md`|
|架构|异步任务系统|`/docs/02-architecture/05-async-tasks`|`02-architecture/05-async-tasks.md`|
|功能模块|租户、用户与认证授权|`/docs/03-features/01-tenant-auth`|`03-features/01-tenant-auth.md`|
|功能模块|知识库与知识管理|`/docs/03-features/02-knowledge-base`|`03-features/02-knowledge-base.md`|
|功能模块|文档解析服务 docreader|`/docs/03-features/03-document-parsing`|`03-features/03-document-parsing.md`|
|功能模块|分块机制（Chunking）|`/docs/03-features/04-chunking`|`03-features/04-chunking.md`|
|功能模块|检索引擎与向量存储（Retrieval Engines）|`/docs/03-features/05-retrieval-engines`|`03-features/05-retrieval-engines.md`|
|功能模块|模型管理|`/docs/03-features/06-models`|`03-features/06-models.md`|
|功能模块|Agent 引擎|`/docs/03-features/07-agent`|`03-features/07-agent.md`|
|功能模块|MCP（Model Context Protocol）集成|`/docs/03-features/08-mcp`|`03-features/08-mcp.md`|
|功能模块|知识图谱|`/docs/03-features/09-knowledge-graph`|`03-features/09-knowledge-graph.md`|
|功能模块|数据源导入（Data Source）|`/docs/03-features/10-datasource`|`03-features/10-datasource.md`|
|功能模块|网络搜索与网页抓取|`/docs/03-features/11-web-search`|`03-features/11-web-search.md`|
|功能模块|IM 集成（IM Integration）|`/docs/03-features/12-im-integration`|`03-features/12-im-integration.md`|
|功能模块|网页嵌入（Embed Channel）|`/docs/03-features/13-embed-channel`|`03-features/13-embed-channel.md`|
|功能模块|Wiki 能力|`/docs/03-features/14-wiki`|`03-features/14-wiki.md`|
|功能模块|评估能力（Evaluation）|`/docs/03-features/15-evaluation`|`03-features/15-evaluation.md`|
|功能模块|可观测性与审计|`/docs/03-features/16-observability`|`03-features/16-observability.md`|
|功能模块|FAQ 能力|`/docs/03-features/17-faq`|`03-features/17-faq.md`|
|功能模块|会话与对话体验|`/docs/03-features/18-chat-experience`|`03-features/18-chat-experience.md`|
|功能模块|存储后端（Storage Backends）|`/docs/03-features/19-storage-backends`|`03-features/19-storage-backends.md`|
|功能模块|平台管理与系统管理员|`/docs/03-features/20-platform-admin`|`03-features/20-platform-admin.md`|
|功能模块|图片与文件的对外访问|`/docs/03-features/21-file-access`|`03-features/21-file-access.md`|
|功能模块|RAG 效果调优手册：从问题样本到可验证改进|`/docs/03-features/22-rag-quality-playbook`|`03-features/22-rag-quality-playbook.md`|
|功能模块|技能目录与沙箱|`/docs/03-features/22-skills-sandbox`|`03-features/22-skills-sandbox.md`|
|功能模块|跨会话长期记忆|`/docs/03-features/23-memory`|`03-features/23-memory.md`|
|功能模块|飞书云盘接入|`/docs/03-features/24-feishu-drive`|`03-features/24-feishu-drive.md`|
|功能模块|Seafile 接入|`/docs/03-features/25-seafile`|`03-features/25-seafile.md`|
|功能模块|Nextcloud 数据源|`/docs/03-features/26-nextcloud`|`03-features/26-nextcloud.md`|
|功能模块|WeKnora 助手|`/docs/03-features/26-weknora-assistant`|`03-features/26-weknora-assistant.md`|
|功能模块|自动化|`/docs/03-features/27-automations`|`03-features/27-automations.md`|
|功能模块|执行权限与审批|`/docs/03-features/28-agent-permissions`|`03-features/28-agent-permissions.md`|
|功能模块|钉钉云盘团队文件接入|`/docs/03-features/29-dingtalk-drive`|`03-features/29-dingtalk-drive.md`|
|API 参考|API 总览|`/docs/04-api/01-api-overview`|`04-api/01-api-overview.md`|
|API 参考|API 参考：Agent、MCP 与技能|`/docs/04-api/02-api-agent-mcp`|`04-api/02-api-agent-mcp.md`|
|API 参考|API 参考：认证与用户|`/docs/04-api/02-api-auth`|`04-api/02-api-auth.md`|
|API 参考|API 参考：自动化与通知|`/docs/04-api/02-api-automations`|`04-api/02-api-automations.md`|
|API 参考|API 参考：IM、Embed 与文件服务|`/docs/04-api/02-api-channels`|`04-api/02-api-channels.md`|
|API 参考|API 参考：会话、消息与聊天|`/docs/04-api/02-api-chat`|`04-api/02-api-chat.md`|
|API 参考|API 参考：分块与标签|`/docs/04-api/02-api-chunks`|`04-api/02-api-chunks.md`|
|API 参考|API 参考：FAQ 与 Wiki|`/docs/04-api/02-api-faq-wiki`|`04-api/02-api-faq-wiki.md`|
|API 参考|API 参考：基础设施与数据源|`/docs/04-api/02-api-infra`|`04-api/02-api-infra.md`|
|API 参考|API 参考：知识库与知识|`/docs/04-api/02-api-knowledge`|`04-api/02-api-knowledge.md`|
|API 参考|API 参考：长期记忆|`/docs/04-api/02-api-memory`|`04-api/02-api-memory.md`|
|API 参考|API 参考：模型与初始化|`/docs/04-api/02-api-model-system`|`04-api/02-api-model-system.md`|
|API 参考|API 参考：组织与共享|`/docs/04-api/02-api-org`|`04-api/02-api-org.md`|
|API 参考|API 参考：沙箱、技能与个人变量|`/docs/04-api/02-api-sandbox-skills`|`04-api/02-api-sandbox-skills.md`|
|API 参考|API 参考：系统与平台管理|`/docs/04-api/02-api-system`|`04-api/02-api-system.md`|
|API 参考|API 参考：租户（空间）与成员|`/docs/04-api/02-api-tenant`|`04-api/02-api-tenant.md`|
|客户端|Web 前端（frontend/）|`/docs/05-clients/01-frontend`|`05-clients/01-frontend.md`|
|客户端|WeKnora CLI（weknora 命令行工具）|`/docs/05-clients/02-cli`|`05-clients/02-cli.md`|
|客户端|Go SDK|`/docs/05-clients/03-go-sdk`|`05-clients/03-go-sdk.md`|
|客户端|微信小程序客户端|`/docs/05-clients/04-miniprogram`|`05-clients/04-miniprogram.md`|
|客户端|桌面客户端（WeKnora Lite Desktop）|`/docs/05-clients/05-desktop`|`05-clients/05-desktop.md`|
|客户端|Chrome 插件（知识管理助手）|`/docs/05-clients/06-chrome-extension`|`05-clients/06-chrome-extension.md`|
|客户端|Claw Skill|`/docs/05-clients/07-claw-skill`|`05-clients/07-claw-skill.md`|
|客户端|DeepSeek Harness 插件|`/docs/05-clients/08-deepseek-harness`|`05-clients/08-deepseek-harness.md`|
|客户端|本机浏览器接入与部署|`/docs/05-clients/09-local-browser`|`05-clients/09-local-browser.md`|
|开发指南|开发指南|`/docs/06-development/01-dev-guide`|`06-development/01-dev-guide.md`|
|开发指南|数据库与迁移|`/docs/06-development/02-database-schema`|`06-development/02-database-schema.md`|
|开发指南|扩展点指南|`/docs/06-development/03-extension-points`|`06-development/03-extension-points.md`|
|开发指南|沙箱部署与排障|`/docs/06-development/04-sandbox-deployment`|`06-development/04-sandbox-deployment.md`|
|开发指南|对话提示词拼装与可编辑范围|`/docs/06-development/05-agent-prompts`|`06-development/05-agent-prompts.md`|
|开发指南|WeMM Transformers 部署|`/docs/06-development/06-wemm-transformers`|`06-development/06-wemm-transformers.md`|
|版本发布|v0.9.3 版本说明|`/docs/07-releases/v0.9.3`|`07-releases/v0.9.3.md`|
|版本发布|v0.9.1 版本说明|`/docs/07-releases/v0.9.1`|`07-releases/v0.9.1.md`|
|版本发布|v0.9.0 版本说明|`/docs/07-releases/v0.9.0`|`07-releases/v0.9.0.md`|
|版本发布|v0.8.3 版本说明|`/docs/07-releases/v0.8.3`|`07-releases/v0.8.3.md`|
|版本发布|v0.8.2 版本说明|`/docs/07-releases/v0.8.2`|`07-releases/v0.8.2.md`|
|版本发布|v0.8.0 版本说明|`/docs/07-releases/v0.8.0`|`07-releases/v0.8.0.md`|
|样例候选，未入侧栏|智能家居中控 Pro 产品手册|`/docs/sample-data/01-产品手册-智能家居中控`|`sample-data/01-产品手册-智能家居中控.md`|
|样例候选，未入侧栏|产品会议纪要 · 2024 Q1 规划|`/docs/sample-data/02-会议纪要-Q1产品规划`|`sample-data/02-会议纪要-Q1产品规划.md`|
|样例候选，未入侧栏|员工手册（节选）· 报销与休假|`/docs/sample-data/03-员工手册-报销与休假`|`sample-data/03-员工手册-报销与休假.md`|
|样例候选，未入侧栏|技术方案 · 售后知识库 POC|`/docs/sample-data/04-技术方案-售后知识库POC`|`sample-data/04-技术方案-售后知识库POC.md`|
