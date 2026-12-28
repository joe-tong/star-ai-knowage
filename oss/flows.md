# 公开源码中的功能与权限

依据 WeKnora website-docs 0.9.3 源码静态检查，路径相对于 website-docs/。部署版本、运行结果、登录及注册行为均未在线验证。

## OSS-01 主导航

桌面悬停或焦点进入展示下拉。移动菜单切换展开，点击导航收起，Esc 关闭并返回按钮。

`shared/header.css:24-31` · `homepage/app/interactive.tsx:48-70`

## OSS-02 外观

默认跟随系统。切换浅色或深色，跨标签同步，存储禁用时仍可切换当前页。与文档共享 vitepress-theme-appearance。

`homepage/app/theme.ts:1-39` · `.vitepress/config.mts:94`

## OSS-03 首页锚点

跳至正文、版本发布和开始使用。各功能展示链接至指南或外部资源。页脚提供首页、文档、GitHub 和更新日志。

`homepage/app/page.tsx:167-269`

## OSS-04 演示视频

默认 v0.9.0 发布，可选产品全览。点击封面加载并聚焦原生播放器。换片暂停并重置，加载失败提示前往 GitHub。

`homepage/app/interactive.tsx:8-33` · `homepage/app/interactive.tsx:75-108`

## OSS-05 展示画廊

从首项首图开始，进入视野后每 4 秒换图，最多两轮。聚焦暂停、手选停止、减少动态效果时禁用自动轮播。支持切换子视图和查看原图。

`homepage/app/product-gallery.tsx:21-105`

## OSS-06 使用案例

鼠标进入或键盘聚焦查看详情，点击切换，Esc 关闭。分享实践跳至外部页面。

`homepage/app/adopter-showcase.tsx:39-68`

## OSS-07 模型榜单

分组独立切换智能推理与快速问答、召回率与召回排序。默认各组首项，指标条按组缩放。

`homepage/app/model-leaderboard.tsx:5-49` · `homepage/app/model-leaderboard.tsx:83-84` · `homepage/app/model-leaderboard.tsx:218-219`

## OSS-08 文档导航

菜单、主题、当前栏目、侧栏当前页定位、上一篇和下一篇、回顶部以及 GitHub 编辑链接。

`.vitepress/theme/SiteHeader.vue:25-40` · `.vitepress/theme/SidebarNavigationSync.vue:1-30` · `.vitepress/config.mts:145-160`

## OSS-09 文档搜索

本地索引，前缀匹配，模糊系数 0.2。配置展开详情、清除、返回和没有找到结果等中文提示。

`.vitepress/config.mts:162-185`

## OSS-10 文档图表

点击 Mermaid 图进入弹层，锁定页面滚动。拖动平移，滚轮按 1.12 倍、按钮按 1.35 倍缩放，范围 0.3 至 8。0 重置，Esc 关闭。

`.vitepress/theme/MermaidZoom.vue:4-128`

## OSS-11 文档截图

尺寸信息缺失时提示截图待补充，加载错误时提示图片加载失败。路径改变后清除失败状态。

`.vitepress/theme/Screenshot.vue:14-41`

## OSS-12 静态站权限

仓库 Nginx 配置中首页和文档按静态文件提供，未见登录校验。/docs 以 308 转向 /docs/，文件不存在返回 404。线上网关权限未知。

`deploy/nginx.conf:21-28`

## OSS-13 外部服务权限

进入平台新窗口访问 https://chatbot.weixin.qq.com/login ，另有腾讯云部署和站内安装指南。外部身份验证条件未测。

`homepage/app/page.tsx:252-264`

## OSS-14 产品后端权限

账号管理、空间角色、API Key 与 OIDC 为产品介绍。不能据此认定官网提供对应管理界面。

`homepage/app/page.tsx:243`