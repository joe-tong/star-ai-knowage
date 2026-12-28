# Cherry 公开页面视觉实测
Chromium 首次访问提示证书信任失败。仅为公开页面采集忽略此错误，未登录。每页使用同一桌面浏览器切换八个 CSS 视口宽度，未测试触摸设备。JSON 包含关键元素计算样式、布局尺寸、CSS 媒体查询及动画声明、图片尺寸和网络资源响应。媒体查询与动画声明不能证明触发效果。图片在尺寸记录后尝试主动加载，资源清单限观察窗口内，未验证授权。

## /docs/zh/

[docs-zh-.json](docs-zh-.json) · HTTP 200 · 7 条资源响应 · 53 条动效声明。

|宽度|文档宽度|首个页头高度|H1 字号|H1 行高|菜单显示|
|---:|---:|---:|---:|---:|---|
|320|320|59|28px|42px|—|
|375|375|59|28px|42px|—|
|390|390|59|28px|42px|—|
|768|797|59|28px|42px|—|
|1024|1024|59|28px|42px|—|
|1280|1280|61|28px|42px|—|
|1440|1440|61|28px|42px|—|
|1920|1920|61|28px|42px|—|

1440px 视口 H1 字体栈为 system-ui, sans-serif，字重 600，颜色 rgb(10, 10, 10)。

## /docs/zh/quickstart

[docs-zh-quickstart.json](docs-zh-quickstart.json) · HTTP 200 · 5 条资源响应 · 53 条动效声明。

|宽度|文档宽度|首个页头高度|H1 字号|H1 行高|菜单显示|
|---:|---:|---:|---:|---:|---|
|320|320|59|28px|42px|—|
|375|375|59|28px|42px|—|
|390|390|59|28px|42px|—|
|768|768|59|28px|42px|—|
|1024|1024|59|28px|42px|—|
|1280|1280|61|28px|42px|—|
|1440|1440|61|28px|42px|—|
|1920|1920|61|28px|42px|—|

1440px 视口 H1 字体栈为 system-ui, sans-serif，字重 600，颜色 rgb(10, 10, 10)。

## /download

[download.json](download.json) · HTTP 200 · 27 条资源响应 · 112 条动效声明。

|宽度|文档宽度|首个页头高度|H1 字号|H1 行高|菜单显示|
|---:|---:|---:|---:|---:|---|
|320|320|66|36px|43.2px|block|
|375|375|66|36px|43.2px|block|
|390|390|66|36px|43.2px|block|
|768|768|66|55px|66px|block|
|1024|1024|78|72px|86.4px|block|
|1280|1280|78|72px|86.4px|block|
|1440|1440|78|72px|86.4px|none|
|1920|1920|78|72px|86.4px|none|

1440px 视口 H1 字体栈为 -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif，字重 550，颜色 rgb(10, 10, 10)。

## /

[home.json](home.json) · HTTP 200 · 28 条资源响应 · 112 条动效声明。

|宽度|文档宽度|首个页头高度|H1 字号|H1 行高|菜单显示|
|---:|---:|---:|---:|---:|---|
|320|320|66|36px|43.2px|block|
|375|375|66|36px|43.2px|block|
|390|390|66|36px|43.2px|block|
|768|768|66|55px|66px|block|
|1024|1024|78|72px|86.4px|block|
|1280|1280|78|72px|86.4px|block|
|1440|1440|78|72px|86.4px|none|
|1920|1920|78|72px|86.4px|none|

1440px 视口 H1 字体栈为 -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif，字重 550，颜色 rgb(10, 10, 10)。

/download 的可见结构含首页 hero 与 product 模块，未将其判定为独立下载页面。
