# Seeing Theology 讲座目录

网站的发布目录为 `dist`。所有阅读页面均为静态页面，中文与英文各有独立的永久链接。

## 为系列增加新一讲

1. 在 `dist` 和 `dist/en` 下使用同一个新路径制作对应的中英文讲座页。已有第一讲继续使用 `/methodology/` 和 `/en/methodology/`。如复用播放器，请按新素材更新时长、字幕、章节和分段时间表。
2. 在 `editor/lectures.json` 末尾增加一条记录。沿用同一组 `series` 中英文名会归入同一系列。中英文文本的次序固定为中文、英文。填写新的讲次、路径、封面、标题、时长和简介。互动实验页下方显示最后增加的一条记录，目录按系列与讲次排序。
3. 在项目根目录运行 `python editor/render.py`，再运行 `python editor/check.py`。第二个命令还会调用 Node.js 检查内嵌脚本。检查新页面的两种语言、播放器、移动布局和来源说明后，再发布到原项目。

## 维护现有页面

- 修改 `experiment.zh.html`、`experiment.en.html` 可以调整两种语言的互动图。修改 `lecture.zh.html`、`lecture.en.html` 可以调整第一讲播放器和讲稿。语言切换脚本同时更新标签、元数据和当前网址。
- 首页正文、公共导航、目录、读书笔记、简介和站点副标题在 `render.py` 中。版式源文件在 `dist/assets`，渲染时会内联样式。
- 首页莫比乌斯带的三维投影和交互在 `mobius.js` 中，中央十字架在 `figure.py` 中。修改后先运行 `python editor/figure.py`（需要 Node.js）更新无脚本环境用的静态图，再运行 `python editor/render.py` 和 `python editor/check.py`。
- 第一讲当前是 180 秒开篇。封面、两档 MP4 和播放器分段均使用 `dist/methodology` 下的既有文件名。重新编码时应同步更新两个模板里的 profiles 配置和同一版本的分段缓存标识。
