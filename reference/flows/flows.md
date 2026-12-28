# 功能、交互与权限采集记录

2026-12-28T14:05:25.688672+00:00 使用 Playwright 驱动 Chromium 156.0.8078.79，以 1440 × 900 视口访问 https://weknora.weixin.qq.com/ 。

```
Page.goto: net::ERR_TUNNEL_CONNECTION_FAILED at https://weknora.weixin.qq.com/
Call log:
  - navigating to "https://weknora.weixin.qq.com/", waiting until "domcontentloaded"

```

浏览器未取得原站页面。功能、控件、业务流程、登录触发条件和权限边界均未验证。网络错误不能证明原站要求登录或拒绝访问。JSON 中 null 表示没有观测结果。
