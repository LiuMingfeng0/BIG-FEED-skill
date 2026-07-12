<img width="1728" height="2304" alt="卡通女性生成 (1)" src="https://github.com/user-attachments/assets/8acb9cfc-289a-4035-a66d-51fb4bdf8dc1" />
# 🦶 big-feet（大脚）

**Scrapy + DrissionPage + CloakBrowser 三件套爬虫自动化 Skill**

大脚是 Codex 的爬虫自动化技能，基于 **Scrapy**（调度/存储） + **DrissionPage**（页面控制） + **CloakBrowser**（防指纹浏览器）构建。通过脚手架模板为爬虫项目提供标准化生成能力。

---

## 技术栈

| 组件 | 作用 |
|------|------|
| Scrapy | URL 调度、去重、重试、Item Pipeline、数据导出 |
| DrissionPage | 双模页面控制（d 模式 CDP 浏览器 / s 模式 requests） |
| CloakBrowser | 魔改 Chromium，自动绕过浏览器指纹检测 |

## 三种爬虫模板

| 模板 | 说明 | 默认模式 |
|------|------|---------|
| list+detail | 列表页 → 提取 URL → 爬取详情页 | s（列表）/ d（详情） |
| single-page | 单页直接提取字段 | s 或 d |
| interactive | 搜索 / 表单 / 翻页 / 加载更多 | d（全浏览器） |

## 快速开始

`ash
# 1. 检查环境
python scripts/check_env.py

# 2. 生成爬虫项目
python scripts/scaffold_project.py --name my_crawler --pattern list_detail --url https://example.com

# 3. 进入项目目录，自定义爬虫逻辑
cd my_crawler

# 4. 运行
scrapy crawl list_detail -o output.jsonlines
`

## 与 spider-king 的分工

| 场景 | 使用 |
|------|------|
| 普通网站、频率限制 | big-feet（s-mode） |
| 需要登录的站点 | big-feet（d 模式登录 → s 模式采集） |
| JS 渲染的 SPA | big-feet（d 模式 + CloakBrowser） |
| 浏览器指纹检测 | big-feet（CloakBrowser 自动处理） |
| 签名 / token / 加密响应 | spider-king |
| WebSocket / protobuf 传输 | spider-king |

## 目录结构

`
big-feet/
├── SKILL.md                     # Codex 核心指令
├── agents/openai.yaml           # UI 元信息
├── scripts/
│   ├── check_env.py             # 环境检查
│   └── scaffold_project.py      # 项目脚手架生成器
├── references/
│   ├── cloak-setup.md           # CloakBrowser 配置指南
│   ├── drissionpage-patterns.md # DrissionPage 使用模式
│   ├── spider-templates.md      # 爬虫模板详解
│   ├── anti-detect-guide.md     # 防检测策略
│   └── troubleshooting.md       # 常见问题
├── assets/templates/            # 代码模板和示例
└── LICENSE
`

## 依赖

- Python 3.10+
- DrissionPage >= 4.0
- Scrapy >= 2.5
- CloakBrowser（可选，推荐）

---

*Made with ❤️ by big-feet*
