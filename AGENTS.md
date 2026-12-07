# AGENTS.md

本仓库的日常任务：从 GitHub 采集 Hackintosh 机型/驱动项目 → 合并进 README → 同步到 Hexo 博客 → 发布。

## 文件职责

| 文件 | 作用 |
| --- | --- |
| `README.md` | 唯一数据源：机型表 + `<details>` 折叠更新日志（只保留最近 3 天） |
| `README_en.md` | 英文版，**由 `Tools/gen_readme_en.py` 从 `README.md` 生成，不要手改** |
| `Changelog.md` | 完整更新日志，只追加，不删 |
| `Tools/sync_to_blog.py` | 把 README 的 3 个区块同步进博客文章并执行 `hexo g` + `hexo d` |
| `Tools/gen_readme_en.py` | 由 `README.md` 生成 `README_en.md` |
| `Tools/readme_en_map.tsv` | 译文主表：`中文<TAB>英文`，一行一条 |
| `Tools/readme_en_dict.py` | 正则模板 `RULES` + 链接文字 `LINKS` + 品牌兜底 `WORDS` |
| `~/git/blog` | 博客仓库，分支 `hexo`，远端 gitlab。**路径固定，不要改** |

## 常规任务：采集新机型并发布

### 1. 采集（GitHub API，未认证 60 次/小时）

```sh
# 新建仓库
curl -s "https://api.github.com/search/repositories?q=hackintosh+created:%3E2026-12-01&sort=created&per_page=60"
# 近期活跃
curl -s "https://api.github.com/search/repositories?q=hackintosh+pushed:%3E2026-12-03&sort=stars&per_page=60"
```

只收 README 里没有的：

```sh
grep -cF "github.com/<owner>/<repo>" README.md   # 为 0 才收
```

### 2. 判表

| 项目类型 | 位置 |
| --- | --- |
| 笔记本 | `## 笔记本部分机型` 下按品牌 `### Acer / Asus / DELL / ...` |
| AMD 笔记本 / APU 核显 | `#### AMD Radeon（全系支持）` |
| NVIDIA 笔记本 | `#### NVIDIA 机型（笔记本）` |
| 台式机 | `## AMD Ryzen` / `## INTEL CPU 系列` / `### 台式机其它机型` |
| 迷你主机 | `## Minisforum 铭凡` / `### Mini 迷你系列` |
| 驱动 / 工具 | `## 硬件兼容列表` 下对应的 `####` 表 |

### 3. 补链接

已有同机型行时，**只在"发布地址"列追加 `[链接](url)`**，不新增列、不在行尾加第 5 段。

### 4. 折叠日志

README 第 13 行 `更新日期：` 改成当天；在其下加 4 条概要（笔记本 / 补充链接 / 台式机 / 驱动 & 工具），新日期段标题写 `- 以下为 X月X日 更新`。

**折叠块只保留最近 3 个日期段**，超出的直接删（内容已在 `Changelog.md`），裁剪处保留注释：

```html
<!-- 折叠块只保留最近 3 天，完整历史见下方 Changelog.md -->
```

### 5. Changelog.md

顶部 `- 2026年 X月 X日` 块下补详细条目，带型号、CPU/GPU、macOS 版本、驱动名。

### 6. 生成英文版

```sh
python3 Tools/gen_readme_en.py --check   # 列出未翻译条目；0 条即可生成
python3 Tools/gen_readme_en.py           # 写 README_en.md
```

`--check` 还有输出时，把 `[kind] xN<TAB>原文` 里的原文和对应英文补进 `Tools/readme_en_map.tsv`
（带链接的单元格写成骨架形式，如 `网卡推荐：{0}`）。**不要手改 `README_en.md`**，会被下次生成覆盖。

### 7. 同步发布

```sh
python3 Tools/sync_to_blog.py --dry-run   # 只看差异
python3 Tools/sync_to_blog.py             # 写博客 + hexo clean && hexo g && hexo d
```

`--no-deploy` 只写文件不构建。

### 8. 校验（发布前必做）

- **列数**：新增行的 `|` 数量与所在表一致。仓库本来就有 12 处历史不一致的表，别去"修"。
- **英文版同步**：`README_en.md` 行数、表格列数、链接数应与 `README.md` 一致；`grep -c '[一-龥]' README_en.md` 应为 0（语言切换行除外）。
- **README vs 博客**：机型表（`## 笔记本部分机型` → `## 其它机型请提交到`）字节完全一致。
- **博客 h2**：13 个，无重复。
- **线上页面**：

```sh
curl -s https://blog.daliansky.net/Hackintosh-long-term-maintenance-model-checklist.html -o /tmp/live.html
grep -oF "<新条目关键词>" /tmp/live.html | wc -l
```

### 9. 提交

```sh
# Hackintosh → GitHub
git add README.md README_en.md Changelog.md AGENTS.md Tools/gen_readme_en.py Tools/readme_en_dict.py Tools/readme_en_map.tsv
git commit -m "docs: 收录 ..." && git push origin master

# blog → gitlab，只提交文章文件
cd ~/git/blog && git add "source/_posts/【黑果小兵】Hackintosh黑苹果长期维护机型整理清单.md"
git commit -m "sync: ..." && git push origin hexo
```

## 坑

- GitHub API 未认证 60 次/小时，连续查询会 403 `rate limit exceeded`。
- `raw.githubusercontent.com` 有 CDN 延迟（可能只返回 39 KB），校验远端用 `git fetch origin master` 比对，别信 raw。
- 同步脚本每次都会报 `✓ 已更新: 更新日志折叠块`，因为它把 `./Changelog.md` 改成 GitHub 绝对 URL，非字节相同属正常。
- `hexo d` 的百度推送报 `over quota`，不阻塞发布。
- 折叠日志是手工裁剪的，脚本不会自动清理，每次新增都要自己执行第 4 步。
- 不收：虚拟机工具（`quickemu`、`DarwinKVM`）、空壳模板（`ocboot/*`）、README 404 的仓库。唯一例外是 `Nwflower/Reims-Go`（★2.7k，Windows 端 GPU 加速 macOS 虚拟机），已按用户要求收录进「其他」表。
- Git 身份未配置时提交显示 `sky <sky@skydeMac-Pro.local>`。
