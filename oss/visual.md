# 官网与文档视觉基线

依据 website-docs 源码整理。线上版本、实际字体加载和交互均待验证。[完整 CSS 关键声明与素材清单](visual.json)保留源文件路径、行号、媒体查询和 SHA256。

| 项目 | 浅色 | 深色 |
|---|---|---|
| 正文 | #101f38 | #e6ecf5 |
| 背景 | #fdfcfa | #0b1220 |
| 强调 | #b8863b | #d9a94f |

- shared/brand.css 声明 Inter、Iowan Old Style、JetBrains Mono 三套字体栈。标志宽 164px，480px 及以下缩至 148px，深色模式反相并旋转色相。
- homepage/app/home.module.css 正文 16px，行高 1.75。主标题 clamp(42px, 4.5vw, 80px)，字重 500。主按钮最小高度 49px，圆角 3px，悬停上移 2px，过渡 200ms。视频区 16∶9，外框圆角 7px。减少动态效果模式关闭标签进度动画与截图切换过渡。
- 首页容器最大 1600px，默认两侧各留 56px。1100px 及以下各 32px，480px 及以下各 20px。首屏双栏比例从 1.2∶1 调至 1.1∶1，800px 及以下单栏。
- .vitepress/theme/style.css 文档布局最大宽度 100vw，导航变量 64px，侧栏变量 288px。

## 公共目录

共 173 个文件，按内容去重后 139 项。{'ico': 6, 'png': 139, 'mp4': 1, 'srt': 1, 'svg': 24, 'license': 2}。仅统计 public 和 homepage/public，未核验线上请求或外部资源。品牌标识归各自权利人所有，来源说明见 JSON 内 brand_notes。发布前需核对许可。
