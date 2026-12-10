# 苏大夜校 AI 能力拓展

使用 Hugo 构建的静态课程网站。当前内容为七门课程的大纲初版，覆盖基础认知、工具应用、应用开发、模型构建与训练。

## 本地预览与构建

安装 Hugo 后运行 `hugo server`，在 <http://localhost:1313/> 预览。

运行 `hugo --minify --cleanDestinationDir` 生成 `public/`。清理目标目录可避免已下架的示例课程残留。

## 内容维护

- `content/_index.md`：首页定位、学习路径与适合人群。
- `content/courses/*.md`：七门课程的统一数据与大纲；首页与课程列表自动读取这些页面，按 `weight` 排序。
- 课程元数据：`number` 编号、`category` 分类、`level` 难度、`topics` 首页标签，以及 `description` 简介。
- `content/resources/`：公共资料、常见问题与环境说明。
- `layouts/` 与 `static/css/main.css`：页面模板和视觉样式。
- `hugo.yaml`：域名、网站标题与描述。

原有 `python-101`、`ai-workshop` 示例课程保留为草稿，不在正式构建中展示。后续可整理为辅助材料。

课程 01 参考《人工智能导论与基础知识课程设计.docx》，完整版建议 5 节、每节 60 分钟，按小学、初中、高中与成人分层，可独立开课或复用模块。

课程 02 参考《通用类AI工具使用_课程设计方案.docx》，建议 8 次课、每次 90 分钟；课程 04 参考《个人Agent程序开发_课程设计方案.docx》，建议 40 学时（讲解 28、实操 12）。原始参考文件位于项目上级目录，未复制到公开下载区。

其余课程课时及正式授课安排、讲师、开课时间、报名与费用待确认。“小龙虾”“爱马仕”暂保留用户提供的称呼，待补充具体产品与版本。

## 站内搜索

顶部导航的搜索按钮打开搜索面板，也支持 `Ctrl/Cmd + K` 和 `Esc` 关闭。搜索覆盖已发布课程与资料的标题、简介和正文，标题匹配优先；多个关键词用空格分隔，结果需同时匹配全部关键词。

`layouts/index.json` 在构建时生成搜索索引，草稿不进入正式索引。`layouts/partials/search.html`、`static/js/search.js` 和 `static/css/main.css` 分别管理结构、交互与样式。页面内容更新后随 Hugo 构建自动更新索引，无需额外搜索服务。

## 校园视觉与素材

`static/css/campus.css` 覆盖基础样式，采用深红、暖白与中文衬线标题。首页支持按四个学习阶段筛选课程，详情页在桌面端显示侧栏目录、手机端显示正文前目录。

首页钟楼照片来自[苏州大学官网校园风光](https://www.suda.edu.cn/general_situation/xyfg.jsp)的“天赐庄校区—钟楼”，[原图](https://www.suda.edu.cn/general_situation/xyfg/images/0101.jpg)下载到 `static/images/suda-clock-tower.jpg`，页面保留来源链接。来源网站注明版权归苏州大学；未将校徽或学校官方身份标识用于本项目。

图标及分享卡片采用项目自己的 AI 字样，运行 `uv run --with pillow scripts/gen_favicon.py` 可重新生成。
