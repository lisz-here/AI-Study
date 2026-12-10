# AI Ability

AI Ability 课程网站初版，使用 Hugo 生成静态页面。当前首页展示品牌定位、课程方向、学习路径和适合人群；课程内容为初版示意，可按实际教学计划调整。

## 本地预览

安装 Hugo 后，在项目目录运行：

```sh
hugo server
```

默认预览地址为 <http://localhost:1313/>。

## 构建

```sh
hugo --minify
```

生成的网站文件会输出到 `public/` 目录。

## 开始定制

- 修改 `hugo.yaml` 中的网站域名、标题和描述。
- 编辑 `content/_index.md` 中的首页文案、课程方向和学习路径。
- 在 `content/` 下添加 Markdown 文件以创建页面。
- 调整 `layouts/` 中的页面模板和 `static/css/main.css` 中的视觉样式。
