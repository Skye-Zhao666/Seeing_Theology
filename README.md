# Seeing Theology · 看见神学

**[进入中文网站](https://01a2c05c-dd72-a98d-8d4c-f93f287aa88c.share.connect.posit.cloud/)**　·　**[Visit the English site](https://01a2c05c-dd72-a98d-8d4c-f93f287aa88c.share.connect.posit.cloud/en/)**

在科学与神学的交汇处思考  
*Reflections at the Intersection of Science and Theology.*

[系列讲座](https://01a2c05c-dd72-a98d-8d4c-f93f287aa88c.share.connect.posit.cloud/lectures/)　·　[Lectures](https://01a2c05c-dd72-a98d-8d4c-f93f287aa88c.share.connect.posit.cloud/en/lectures/)

[查看自动发布记录](https://github.com/Skye-Zhao666/Seeing_Theology/actions/workflows/posit.yml)　·　[当前线上版本](https://01a2c05c-dd72-a98d-8d4c-f93f287aa88c.share.connect.posit.cloud/version.txt)

<details>
<summary>早期版本</summary>

- Posit 初始站点　[中文](https://01a2bfb8-0eb2-0dfa-bfcf-fe0af59a086b.share.connect.posit.cloud/) · [English](https://01a2bfb8-0eb2-0dfa-bfcf-fe0af59a086b.share.connect.posit.cloud/en/)
- 原始站点　[中文](https://seeing-theology.calmeucalyptus2048.chatgpt.site/) · [English](https://seeing-theology.calmeucalyptus2048.chatgpt.site/en/) · [系列讲座](https://seeing-theology.calmeucalyptus2048.chatgpt.site/lectures/) · [Lectures](https://seeing-theology.calmeucalyptus2048.chatgpt.site/en/lectures/)

</details>

## 在浏览器中维护网站

[打开 GitHub Codespaces](https://codespaces.new/Skye-Zhao666/Seeing_Theology?quickstart=1)　·　[用网页版编辑器查看源码](https://github.dev/Skye-Zhao666/Seeing_Theology)

需要同时修改、预览和检查网站时，请使用 Codespaces。已有工作区可以继续使用。首次使用时，按页面提示创建工作区。

1. 按下表找到源文件并修改，保存后打开命令面板（Windows 按 F1，Mac 按 ⇧⌘P）。
2. 选择 **Tasks: Run Task**（任务：运行任务），再选 **预览网站**。任务会生成页面并运行检查。检查通过后，在 **Ports**（端口）面板打开 8000 端口，即可浏览中英文页面。
3. 预览期间继续编辑时，运行 **生成并检查网站**，然后刷新预览页。结束预览时，在运行预览的终端按 Ctrl+C。
4. 在 **Source Control**（源代码管理）中核对改动，提交并推送到 GitHub。修改合并到 `main` 后，网站会自动生成、检查和发布。离开前可以在 [Codespaces 列表](https://github.com/codespaces) 停止工作区。

仓库公开可读。请将账号令牌、发布凭据和私人笔记保留在仓库之外。

## 修改位置

| 要修改的内容 | 源文件 |
| --- | --- |
| 首页、导航、关于页 | [editor/render.py](editor/render.py) 中的 `home()`、`header()` 和 `about()` |
| 读书笔记 | [editor/render.py](editor/render.py) 中的 `NOTES` 保存路径和中英文标题，`reading()` 生成目录，`note()` 生成内页 |
| 预知与自由意志实验、交互脚本 | [中文模板](editor/experiment.zh.html) 和 [英文模板](editor/experiment.en.html) |
| 讲座目录、标题、简介 | [editor/lectures.json](editor/lectures.json) |
| 第一讲播放器、章节和讲稿 | [中文模板](editor/lecture.zh.html) 和 [英文模板](editor/lecture.en.html) |
| 字体、颜色、版式和图标 | [dist/assets](dist/assets/) 中的 CSS 和 SVG 文件，以及 [网站图标](dist/favicon.ico) |
| 首页莫比乌斯环 | [editor/mobius.js](editor/mobius.js) 控制曲面和交互，[editor/figure.py](editor/figure.py) 生成静态图 `dist/assets/intersection.svg` |
| 讲座视频、分段、播放列表和封面 | [dist/methodology](dist/methodology/) 下的媒体文件 |

生成脚本会覆盖已有的 HTML 页面。请把页面改动保存在上表对应的源文件中。**请保留 `dist` 目录**，它还存放样式、插图、图标和视频。新增讲座的步骤见 [讲座维护说明](editor/README.md)。

## 从终端运行

在仓库根目录运行下列命令。需要 Python 3.10 或更高版本和 Node.js。

```sh
python editor/render.py
python editor/check.py
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

在本机运行时可以访问 [中文预览](http://127.0.0.1:8000/) 和 [英文预览](http://127.0.0.1:8000/en/)。站内链接从网站根目录开始，直接双击 HTML 文件可能导致图片或链接失效。

## 网站发布

在 [main 分支](https://github.com/Skye-Zhao666/Seeing_Theology/tree/main) 修改上表中的源文件或素材。仅在浏览器中保存文件不会触发发布，提交到 `main` 或将其他分支的改动合并到 `main` 后才会触发。

1. `editor/`、`dist/` 或 [发布流程](.github/workflows/posit.yml) 有改动时，GitHub Actions 重新生成并检查中英文页面。只修改仓库根目录的 README 不会触发发布。
2. 检查通过后，GitHub Actions 将静态网站和记录源码提交号的 `version.txt` 推送到 [posit-site 分支](https://github.com/Skye-Zhao666/Seeing_Theology/tree/posit-site)。这个分支由发布流程维护，日常编辑请使用 `main`。
3. Posit Connect Cloud 监听 `posit-site` 的推送，以根目录的 `index.html` 为入口更新[公开网站](https://01a2c05c-dd72-a98d-8d4c-f93f287aa88c.share.connect.posit.cloud/)。GitHub Actions 随后核对线上版本和中英文首页。

如果更新没有上线，请先查看[最近一次运行](https://github.com/Skye-Zhao666/Seeing_Theology/actions/workflows/posit.yml)。生成或检查失败时，修正源文件并重新提交即可。如果分支已经更新，但线上版本仍未变，请在 Posit 项目中检查发布日志。也可在 GitHub Actions 中选择 **Run workflow**，从 `main` 重新运行。
