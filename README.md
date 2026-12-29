# Seeing Theology · 看见神学

**[进入中文网站](https://seeing-theology.calmeucalyptus2048.chatgpt.site/)**　·　**[Visit the English site](https://seeing-theology.calmeucalyptus2048.chatgpt.site/en/)**

在科学与神学的交汇处思考  
*Reflections at the Intersection of Science and Theology.*

[系列讲座](https://seeing-theology.calmeucalyptus2048.chatgpt.site/lectures/)　·　[Lectures](https://seeing-theology.calmeucalyptus2048.chatgpt.site/en/lectures/)

**Posit Connect Cloud**　[中文首页](https://01a2bfb8-0eb2-0dfa-bfcf-fe0af59a086b.share.connect.posit.cloud/)　·　[English](https://01a2bfb8-0eb2-0dfa-bfcf-fe0af59a086b.share.connect.posit.cloud/en/)

## 在浏览器中维护网站

[打开 GitHub Codespaces](https://codespaces.new/Skye-Zhao666/Seeing_Theology?quickstart=1)　·　[用网页版编辑器查看源码](https://github.dev/Skye-Zhao666/Seeing_Theology)

需要同时修改、预览和检查网站时，请使用 Codespaces。已有工作区可以继续使用。首次使用时，按页面提示创建工作区。

1. 按下表找到源文件并修改，保存后打开命令面板（Windows 按 F1，Mac 按 ⇧⌘P）。
2. 选择 **Tasks: Run Task**（任务：运行任务），再选 **预览网站**。任务会生成页面并运行检查。检查通过后，在 **Ports**（端口）面板打开 8000 端口，即可浏览中英文页面。
3. 预览期间继续编辑时，运行 **生成并检查网站**，然后刷新预览页。结束预览时，在运行预览的终端按 Ctrl+C。
4. 在 **Source Control**（源代码管理）中核对改动，将修改的源文件和对应生成页面一起提交并推送到 GitHub。离开前可以在 [Codespaces 列表](https://github.com/codespaces) 停止工作区。

仓库公开可读。请将账号令牌、发布凭据和私人笔记保留在仓库之外。

## 修改位置

| 要修改的内容 | 源文件 |
| --- | --- |
| 首页、导航、读书笔记、关于页 | [editor/render.py](editor/render.py) 中的 `home()`、`header()`、`reading()` 和 `about()` |
| 预知与自由意志实验、交互脚本 | [中文模板](editor/experiment.zh.html) 和 [英文模板](editor/experiment.en.html) |
| 讲座目录、标题、简介 | [editor/lectures.json](editor/lectures.json) |
| 第一讲播放器、章节和讲稿 | [中文模板](editor/lecture.zh.html) 和 [英文模板](editor/lecture.en.html) |
| 字体、颜色、版式和图标 | [dist/assets](dist/assets/) 中的 CSS 和 SVG 文件，以及 [网站图标](dist/favicon.ico) |
| 首页莫比乌斯环 | [editor/figure.py](editor/figure.py) 生成 `dist/assets/intersection.svg` |
| 讲座视频、分段、播放列表和封面 | [dist/methodology](dist/methodology/) 下的媒体文件 |

生成脚本会覆盖现有的 12 个 HTML 页面。请把页面改动保存在上表对应的源文件中。**请保留 `dist` 目录**，它还存放样式、插图、图标和视频。新增讲座的步骤见 [讲座维护说明](editor/README.md)。

## 从终端运行

在仓库根目录运行下列命令。需要 Python 3.10 或更高版本和 Node.js。

```sh
python editor/render.py
python editor/check.py
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

在本机运行时可以访问 [中文预览](http://127.0.0.1:8000/) 和 [英文预览](http://127.0.0.1:8000/en/)。站内链接从网站根目录开始，直接双击 HTML 文件可能导致图片或链接失效。

## 网站发布

本次导入的双语网站对应原项目版本 `0bd5480`，采用站内路径。首次导入时，`dist` 里的 12 个 HTML 页面和 93 个资源文件与 Posit 上线包逐字节一致。

推送到 GitHub 只会更新这个仓库。要更新 Posit Connect Cloud 上的公开网站，请先检查中英文页面和视频，再将 `dist` 作为静态网站目录，以 `index.html` 为入口，发布到原有项目。
