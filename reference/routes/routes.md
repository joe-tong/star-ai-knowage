# 桌面路由采集记录

Playwright 调用 Chromium 156.0.8078.79，在 1440 × 900 视口打开用户提供的 [入口](https://weknora.weixin.qq.com/)。浏览器报告 `net::ERR_TUNNEL_CONNECTION_FAILED`，未收到目标站 HTTP 响应，最终显示浏览器错误页。

本次确认的站内路由为 0 条。实际页面数量、导航、菜单、锚点、页脚、外链、重定向和权限条件均未知。此结果不能用于判断原站是否停服或要求登录。

[浏览器错误截图](desktop.png) · [结构化记录](routes.json) · [复测脚本](check.py)
