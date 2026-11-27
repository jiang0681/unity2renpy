# YING 的小站

YING 的 Galgame 移植作品与教程网站，使用 Hugo 和 [Solitude](https://github.com/everfu/hugo-solitude) 主题。可以从同一个 GitHub 仓库部署到 GitHub Pages 与 Cloudflare Pages。

## 克隆与初始化

```powershell
git clone --recurse-submodules <网站仓库地址>
```

如果已经克隆仓库：

```powershell
git submodule update --init --recursive
```

## 构建

本地、GitHub Actions 和 Cloudflare Pages 统一使用 **Hugo 0.170.1**。从 [Hugo 下载页](https://github.com/gohugoio/hugo/releases/tag/v0.170.1) 获取对应系统的程序并加入 PATH，使用 `hugo version` 确认版本。

本机使用项目外层缓存中的 Hugo 0.170.1 时，在此目录运行：

```powershell
..\cache\hugo-0.170.1\hugo.exe --gc --minify --panicOnWarning --printPathWarnings --baseURL "https://gal.mokegames.com/"
```

生成的网站位于 `public/`。其他环境使用 `hugo --gc --minify --panicOnWarning --printPathWarnings --baseURL "https://你的域名/"`。每次正式构建都需要指定完整网址，包含协议和末尾的斜线。

首页和作品列表每页显示八篇，双列排列时完整配对。文章归档位于 `/archives/`，也可以通过 `/achive/` 或 `/archive/` 进入。

## 作品内容

每部作品都是一个 Hugo 叶子页面包，Markdown 与该作品的图片放在同一个目录：

例如，在 `content/games/new-game/` 中放入 `index.md`、`cover.svg`、`scene.svg`，更多配图可以放入该目录下的 `images/`。

新增作品时复制一个现有目录并改成新的 slug，再编辑 `index.md` 的 `slug`、`date`、标题、简介和标签，替换封面与配图。`thumbnail.url` 指向页面包内的封面（例如 `cover.svg`）；Solitude 的 `cover` 使用站点路径（例如 `/games/new-game/cover.svg`）。正文图片使用相对路径（例如 `![角色立绘](images/character.webp)`）。

文章包仍保存在 `content/games/<slug>/`。Hugo 的 content mount 将它映射为 Solitude 原生的 `posts` 栏目，因此首页卡片、文章页布局和目录页由主题渲染，文章 URL 保持 `/games/<slug>/`。新增作品复制该目录即可，不需要把图片移到 `static/images/`。

`hero` 指向文章包内的头图，例如 `hero: hero.jpg`。更换这张图片即可修改文章顶部的大幅背景，封面继续使用 `cover` 与 `thumbnail.url`。

`static/images/avatar.jpg` 保存头像原图。更换该文件后，文章作者图片、侧栏头像和页脚标识会同步更新，浏览器图标会在构建时自动生成透明圆角 SVG。原图位置由 `hugo.yaml` 的 `params.author.avatar` 指定，浏览器图标由 `params.solitude.site.icon` 指定。

教程头图在构建时生成到 `/tutorial-cover.svg`，设计文件为 `assets/images/tutorial-cover.svg`，两个引擎标识保存在 `assets/brands/`。教程封面通过 `content/tutorials/_index.md` 的 `cascade.cover` 设置。封面和文章头部共同使用模糊的 CG 背景，原图为 `assets/images/tutorial-background.avif`，可通过 `hugo.yaml` 的 `params.tutorial.cover_background` 更换。圆角图标设计文件为 `assets/images/favicon.svg`。

## 修改颜色与背景

打开 `hugo.yaml`，修改 `params.solitude.theme_color.light` 和 `dark`，分别设置亮色与暗色模式的主题颜色。修改 `params.appearance.background` 即可更换全站背景图片，支持项目内的图片路径和外部图片网址。当前背景保存在 `static/images/site-background.jpg`，配置填写 `/images/site-background.jpg`。

| 设置 | 配置位置 |
| --- | --- |
| 网站名称 | `title`、`params.solitude.site.name.custom` |
| 作者名称和头像 | `params.author.name`、`params.author.avatar` |
| 亮色、暗色模式主题颜色 | `params.solitude.theme_color.light`、`dark` |
| 全站背景图片 | `params.appearance.background` |
| 每页文章数量 | `pagination.pagerSize`，双列展示建议使用偶数 |
| 顶部导航 | `menus.main` |
| 教程位置和章节规则 | `params.tutorial` |
| 教程封面与文章头部的 CG 背景 | `params.tutorial.cover_background`，填写 `assets/` 下的相对路径 |
| 文章位置显示 | `params.solitude.post.meta.locate`，当前关闭 |

## 阅读与更新教程

导航中的“教程”直接打开全书目录。教程文件保存在 `content/unity2renpy_skill/`，与作品一起参与全站搜索、文章归档和字数统计。首页显示全书目录入口。宽屏右侧分别显示全书目录与当前文章目录，并自动高亮、定位当前章节与标题。窄屏点击顶部导航中的目录图标展开两个目录卡片。正文底部显示章节按钮。Mermaid 框图使用主题自带的渲染组件。

新增章节时复制现有文章的顶部信息，修改 `title`，沿用现有编号与阶段目录。教程分类、发布日期和封面统一设置在 `content/tutorials/_index.md`。教程入口与章节规则位于 `hugo.yaml` 的 `params.tutorial`。网页阅读模板和少量排版样式保存在项目的 `layouts/`、`assets/css/custom.css` 中。

章节目录以外的文章会自动归入全书目录末尾的“附录”，同时显示在教程目录页中。上下章导航依次连接阶段目录、教程章节和附录文章。

更新主题：

```powershell
git submodule update --remote themes/solitude
```

作品栏目收录十二篇移植记录，发布日期和引擎移植路线按 YING 提供的信息填写，配图随文章包保存。每篇文章末尾的“下载”按 KunGal、TouchGal、LetMoe、SharePoint、百度网盘排列现有入口，“补票”提供对应作品的正版购买链接。

网盘链接、提取码和密码使用 `{{< spoiler style="blur" >}}内容{{< /spoiler >}}` 包裹，鼠标悬浮或键盘聚焦时显示。

## 本地预览

在网站目录运行下面的命令，再打开 `http://127.0.0.1:1313/`：

```powershell
..\cache\hugo-0.170.1\hugo.exe server --bind 127.0.0.1 --port 1313 --disableFastRender --destination .cache/local-preview
```

## 上传 GitHub

在 GitHub 创建一个空仓库，然后在网站目录运行下列命令，将仓库地址替换成自己的地址：

```powershell
git add .
git commit -m "创建 YING 的小站"
git remote add origin https://github.com/你的用户名/你的仓库名.git
git push -u origin main
```

以后修改文章或配置，使用 `git add .`、`git commit` 和 `git push` 保存更新。主题作为子模块记录版本，克隆网站时使用本文开头的初始化命令。

`.gitignore` 已排除构建结果、缓存、本地预览文件、编辑器设置和环境配置。`public/` 由构建命令生成，主题以 Git 子模块记录版本。上传网站时，保留 `.gitmodules` 和 `themes/solitude` 的子模块记录。

## 双端部署的网址设置

根目录 `hugo.yaml` 使用下面的配置，两个平台在构建时分别指定自己的网址：

```yaml
baseURL: ""
relativeURLs: false
canonifyURLs: true
```

保留现有 `permalinks` 配置，作品继续使用 `/games/作品名/`，教程继续使用 `/tutorials/` 下的章节地址。GitHub Pages 支持账号根目录和项目子目录，Cloudflare Pages 使用自己的域名，两边分别生成对应的 canonical、搜索、RSS 和站点地图地址。

## 部署到 GitHub Pages

1. 在 GitHub 仓库打开 **Settings → Pages**，将 **Build and deployment → Source** 设置为 **GitHub Actions**。
2. 将源码推送到 `main` 分支，或在 **Actions → Hugo 构建与 GitHub Pages 部署 → Run workflow** 手动运行。
3. 等待 `build`、`deploy` 两个任务成功。在部署任务或 **Settings → Pages** 中打开站点地址。

仓库已提供 `.github/workflows/hugo.yml`。工作流自动获取仓库实际的 GitHub Pages 地址，通过 `--baseURL` 传入 Hugo，初始化主题子模块并发布 `public/`。个人站点仓库和普通项目仓库都使用这份配置。例如 `jiang068.github.io` 仓库对应 `https://jiang068.github.io/`，其他仓库通常对应 `https://jiang068.github.io/仓库名/`。

拉取请求执行构建检查；合并或推送到 `main` 后执行部署。构建成功后，也可以在 Actions 下载名为 `website` 的生成结果。

## 部署到 Cloudflare Pages

在 Cloudflare 的 **Workers & Pages → Create application → Pages → Import an existing Git repository** 中选择同一个 GitHub 仓库。按照下面的内容填写构建设置：

| 项目 | 填写内容 |
| --- | --- |
| 生产分支 | `main` |
| 根目录 | 留空，使用仓库根目录 |
| 构建命令 | `sh scripts/build-cloudflare.sh` |
| 构建输出目录 | `public` |

在项目的环境变量设置中分别配置 **Production** 和 **Preview**：

| 变量 | Production | Preview |
| --- | --- | --- |
| `HUGO_VERSION` | `0.170.1` | `0.170.1` |
| `DEPLOYMENT_ENV` | `production` | `preview` |
| `HUGO_BASEURL` | `https://gal.mokegames.com/` | 留空 |

将 Production 中的 `HUGO_BASEURL` 改成自己的正式网址。首次使用 Cloudflare 提供的域名时，可以填写 `https://你的项目.pages.dev/`；绑定自定义域名后改成正式域名并重新部署。

构建脚本会初始化主题子模块。正式环境使用 `HUGO_BASEURL`；预览环境使用 Cloudflare 自动提供的 `CF_PAGES_URL`，让每次预览中的图片、搜索和章节链接保持在对应预览站点。缺少必要配置时，构建立即终止并提示需要填写的变量。

点击 **Save and Deploy**，等待构建完成。使用自定义域名时，在 Pages 项目的 **Custom domains** 中添加域名并按提示配置 DNS。以后向 GitHub 推送更新，两个平台会分别构建和部署。

## 部署检查

部署完成后，确认首页、作品详情、教程目录、搜索和 `/archives/` 都可以打开。更换域名后重新构建，浏览器图标更新后可以关闭旧标签页再重新打开。

Hugo 升级时，同时更新本地程序、GitHub 工作流的 `HUGO_VERSION` 以及 Cloudflare 的同名环境变量。主题更新使用上面的子模块更新命令，检查网站后提交新的主题版本记录。

部署说明参考 [Hugo 的 GitHub Pages 文档](https://gohugo.io/host-and-deploy/deploy-to-github-pages/)、[Cloudflare 的 Hugo 文档](https://developers.cloudflare.com/pages/framework-guides/deploy-a-hugo-site/)及[Cloudflare 构建环境变量文档](https://developers.cloudflare.com/pages/configuration/build-configuration/)。
