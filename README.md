![长篇网文创作室 · Webnovel Long Studio](assets/long-studio-hero.png)

# 商业连载长篇网文创作室 · Webnovel Long Studio

**简体中文** | [English](README_EN.md)

专为 **5 万–200 万字+ 商业连载长篇/中长篇网文**（番茄小说、起点中文网、七猫、晋江、刺猬猫）设计的一体化创作 Agent Skill，深度内化番茄小说网官方 12 课反「文风呆板」与长篇防崩文体系。涵盖商业立项包装、一页轻世界观与防通胀升级卡、立体角色与冲突网、黄金三章原声定调、5–10 章滚动阶段细纲、四表防崩文写作、投稿前必查 A/B 双轨体检、每 10–20 万字阶段复盘“错题本”及分包纯净 DOCX/TXT 与平台建书填表清单导出。当前版本 **v1.2.0**。

默认采用**简体中文**起笔与全角双引号 `“”`（用户指定知乎盐言时自动切换直角引号 `「」`）。

### v1.2.0：长篇文风松绑、自然成语放行、长定语柔和体检与跨平台 UTF-8 加固
- 松绑修辞与动作拆步的过重硬约束，给长篇连载留足语感发挥空间；明确鼓励自然使用精准成语与四字短语，专治欧化超长定语串与多逗号细碎粘连句。
- `lint_long_webnovel.py` 新增 `bloated_modifier_chain` 与 `overlong_comma_chain` 纯 `[ADVISORY]` 提示；全脚本补齐 Windows UTF-8 输出兜底。
- 新增按需轻量审校参考 `references/review-standards.md`，散用时不加任何默认子 Agent/Swarm 调度限制。

## 核心特性

- **轻世界观 + 防通胀升级卡（拒绝 2 万字设定集压死开篇）**：开书只立一页核心主舞台、3 条硬规则、2–3 组深层矛盾与 13 项轻量坐标；力量体系强制锁死 **1 主 1 次底层能源 + 4–7 大阶质变台阶 + 每阶输入/过程/输出与四重限制**，主线跑顺再滚动扩图，从根源阻断后期战力通货膨胀。
- **强人设 + 四大冲突网（拒绝扁平反派与工具人配角）**：主角用三级结构卡 + 五步成长弧稳住标签与底色；反派配备 8 项逻辑卡（明暗动机、沉没成本与局部正确性）；配角配备 8 项独立目标卡，且强制建立**不经主角的独立隐秘联系**，让世界像活物般自主运转。
- **5–10 章滚动阶段细纲（拒绝 500 章假大纲）**：按「阶段大目标 → 3–9 小任务 → 逐章四要素 → 进下阶段前三问」滚动推进，新副本强制轮换冲突内核，兼顾黄金三章高留存节奏与百万字长线呼吸感。
- **瘦身四表防崩文 + 10–20 万字「错题本」前向填坑**：全项目仅维护四张活表（`00_书名简介与世界观卡.md`、`01_人物卡与冲突网.md`、`02_时间线与状态表.md`、`03_伏笔与阶段复盘本.md`），写前对齐、写后 5 行回写；每 10–20 万字执行 3 问复盘，采取**前向自然填坑纠偏**，不因回头推倒重写导致卡文弃坑。
- **反「文风呆板」技法 + 投稿前必查 A/B 双轨体检**：内化场景三法、动作四法与生活体感写作；内置 `lint_long_webnovel.py` 集成番茄 2026-11 投稿前 15 项排版/语病/节奏信号（连闷段、百字演讲腔、纯对话堆砌、阶梯碎段、标点规范、黄金三章体检、章号连贯性与 `--char-card` 人名拼写漂移核查），叠加 B 轨人感审读与「反向通读」精修。
- **无缝衔接上游雷达与分包纯净交付**：直读 `webnovel-market-radar` 的 `选题简报.md` / `扫榜报告.md`（仅吸收情绪痛点与结构规律，严禁洗稿）；`export_long.py` 按单行独立成段解析正文（不粘连单换行段落），支持 `--range 1-20`（签约审稿包）/ `--range 1-50`（首秀包）分包切片、标题与正文工程标记双扫拦截，以及依据原词库生成番茄/七猫《投稿建书填表清单》。

## 灵活阶段路由

无需每次从零走完整套流程，可按当前连载进度直入任意阶段：

| 阶段 | 适用场景 | 核心动作 | 必读参考 |
|---|---|---|---|
| `setup` | 题材构思或上游选题简报 | 定平台与体量、异构 3 风格书名、150–400 字商业简介、一页轻世界观与防通胀升级卡 | [world-and-progression.md](skills/webnovel-long-studio/references/world-and-progression.md)、[naming-and-titling.md](skills/webnovel-long-studio/references/naming-and-titling.md) |
| `cast` | 搭建角色群与冲突网络 | 建主角三级卡与五步弧、8 项反派卡、8 项反工具人配角卡、四大冲突网与去 AI 味命名 | [characters-and-conflicts.md](skills/webnovel-long-studio/references/characters-and-conflicts.md)、[naming-and-titling.md](skills/webnovel-long-studio/references/naming-and-titling.md) |
| `golden3` | 黄金三章试写与声口定调 | 按开篇留存节奏写第 1–3 章，截取 200–300 字原声切片写入 `00` 卡，跑 `--golden3` 体检 | [pacing-and-anti-collapse.md](skills/webnovel-long-studio/references/pacing-and-anti-collapse.md)、[prose-craft-and-precheck.md](skills/webnovel-long-studio/references/prose-craft-and-precheck.md) |
| `stage` | 规划 5–10 章或新副本 | 五步法拆子任务并逐章钉死四要素，核对副本冲突轮换与下阶段三问 | [pacing-and-anti-collapse.md](skills/webnovel-long-studio/references/pacing-and-anti-collapse.md)、[naming-and-titling.md](skills/webnovel-long-studio/references/naming-and-titling.md) |
| `draft` | 正式连载单章/批量撰写 | 写前查四表对齐状态与原声切片；按场景三法、动作四法写纯净正文；写后 5 行更表 | [prose-craft-and-precheck.md](skills/webnovel-long-studio/references/prose-craft-and-precheck.md)、[characters-and-conflicts.md](skills/webnovel-long-studio/references/characters-and-conflicts.md) |
| `check` | 投稿前必查双轨体检 | 运行 `lint_long_webnovel.py`（配 `--char-card`）+ B 轨人感审读与「反向通读」精修 | [prose-craft-and-precheck.md](skills/webnovel-long-studio/references/prose-craft-and-precheck.md)、[naming-and-titling.md](skills/webnovel-long-studio/references/naming-and-titling.md) |
| `arc-review` | 每 10–20 万字防崩文复盘 | 3 问复盘 + 对照四表查战力/物价/人设/时间线/伏笔，写错题本并规划前向填坑 | [pacing-and-anti-collapse.md](skills/webnovel-long-studio/references/pacing-and-anti-collapse.md)、[world-and-progression.md](skills/webnovel-long-studio/references/world-and-progression.md) |
| `export` | 打包签约包/首秀包/全卷 | 竖扫章名序号；运行 `export_long.py` 输出 DOCX/TXT；生成原词《投稿建书填表清单》 | [platform-submission-tags.md](skills/webnovel-long-studio/references/platform-submission-tags.md)、[naming-and-titling.md](skills/webnovel-long-studio/references/naming-and-titling.md) |

## 配套创作工作流（七大技能全生态）

同系列七大技能既可独立运行，也可按体量、赛道与媒介自由串联：

- **商业网文与 AI 短剧套件**
  1. [网文与短剧市场雷达 · Webnovel Market Radar](https://github.com/LilHaopeng/webnovel-market-radar)：短篇网文、商业长篇网文与 AI 短剧/漫剧三轨实时扫榜与选题简报生成。
  2. [短篇网文与微短剧爽文创作室 · Webnovel Short Studio](https://github.com/LilHaopeng/webnovel-short-studio)：5 万字以内高概念脑洞短篇（知乎盐言/番茄短故事/七猫）与微短剧向爽文创作。
  3. **商业连载长篇网文创作室 · Webnovel Long Studio**：5 万–200 万字+ 商业连载长篇/中长篇网文一体化工作台（番茄/起点/七猫/晋江/刺猬猫）。
  4. [AI 短剧与沙雕短剧编剧室 · AI Drama Script Studio](https://github.com/LilHaopeng/ai-drama-script-studio)：从零原创或基于短篇/商业长篇/传统出版小说改编 MiniMax-H3 AI 短剧、2D/3D 漫剧与沙雕短剧剧本。
- **传统出版与精品长篇三件套（厚重制度推演与书籍级设定集）**
  5. [小说世界观架构师 · Story World Architect](https://github.com/LilHaopeng/story-world-architect)：深层世界规则、社会生活因果系统与书籍级读者设定集。
  6. [小说大纲架构师 · Story Outline Architect](https://github.com/LilHaopeng/story-outline-architect)：六层因果大纲架构、故事弧、具象章纲与追踪台账。
  7. [小说正文写作 · Story Prose Writer](https://github.com/LilHaopeng/story-prose-writer)：出版级长篇声口校准、大纲消融正文撰写与跨章连续性审校。

## 安装方式

1. **通过 `skill-installer` 安装（Codex 等）**
   ```text
   $skill-installer 请从 https://github.com/LilHaopeng/webnovel-long-studio 安装 skills/webnovel-long-studio
   ```
2. **手动复制到本地技能目录（Antigravity / Claude Code / Codex / Cursor）**
   克隆本仓库，将 `skills/webnovel-long-studio/` 完整复制到对应客户端的技能目录：
   - **Antigravity**：`~/.gemini/config/skills/webnovel-long-studio`
   - **Claude Code**：`~/.claude/skills/webnovel-long-studio`
   - **Codex**：`~/.codex/skills/webnovel-long-studio` 或 `~/.agents/skills/webnovel-long-studio`
   - **Cursor**：`~/.cursor/skills/webnovel-long-studio`

初始化与投稿前体检脚本仅依赖 Python 3.10+ 标准库；如需导出 `.docx` 文档，可执行 `python -m pip install -r requirements.txt` 安装 `python-docx`。

## 快速上手

**从零立项一部番茄商业连载长篇（含黄金三章定调）**：

```text
$webnovel-long-studio
我想在番茄开一本 60 万字左右的都市高武/诡异复苏商业连载长篇。
先帮我初始化四表项目，给出异构 3 风格书名、150–400 字商业简介、一页轻世界观与 5 阶防通胀升级卡，再搭建主角/反派/核心配角冲突网并试写黄金前三章校准原声切片。
```

**承接上游扫榜简报或中后期防崩文复盘**：

```text
$webnovel-long-studio
读取 扫榜/20261127_fanqie_long/选题简报.md 里的选题 2，按番茄连载规格初始化项目并排第 1–10 章滚动阶段细纲。
```

## 瘦身四表项目结构

```text
<项目根>/
├── 00_书名简介与世界观卡.md      # 书名/简介/原声切片/13项轻世界观/防通胀升级卡/补丁日志
├── 01_人物卡与冲突网.md          # 主角/8项反派/8项配角/四大冲突网/人名防漂移总表
├── 02_时间线与状态表.md          # 当前快照/关键时空状态节点/经济物价与物品账本
├── 03_伏笔与阶段复盘本.md        # 伏笔埋收追踪表/每10–20万字错题本前向填坑记录
├── 阶段细纲/第001-010章_开篇阶段.md
├── 正文/第001章_章名.md          # 仅含 `# 第N章 章名` 与纯净正文
└── 交付/                         # DOCX / TXT / 投稿建书清单
```

## 配套辅助脚本

| 脚本 | 功能说明 |
|---|---|
| `init_long_project.py` | 非破坏性初始化四张瘦身活表、首个 10 章滚动阶段细纲及 `正文/`、`交付/` 目录（支持 `--platform fanqie\|qidian\|qimao\|jjwxc\|ciweimao\|general`、`--genre`、`--target-words`、`--source-brief`）。 |
| `lint_long_webnovel.py` | 番茄 2026-11 投稿前必查体检镜子（纯 `[ADVISORY]`，退出码恒 `0`）：覆盖段长分布、连闷段、百字演讲腔、纯对话堆砌、阶梯碎段、标点排版、黄金三章体检（`--golden3`）、章号连贯性与人名拼写漂移（`--char-card` / `--names`）。 |
| `export_long.py` | 纯净长篇导出器：单行独立成段解析（不粘连单换行正文），双扫标题与正文工程标记泄露，支持 `--range 1-20` / `1-50` 切签约审稿包与首秀包，DOCX 导出不破坏 `Normal` 默认样式。 |

常用命令示例：

```bash
# 1. 初始化商业长篇项目
python skills/webnovel-long-studio/scripts/init_long_project.py --root <项目根> --title "旧城诡律" --platform fanqie --genre "都市诡异"

# 2. 投稿前双轨体检（含黄金三章与人物名防漂移）
python skills/webnovel-long-studio/scripts/lint_long_webnovel.py --dir <项目根>/正文 --platform fanqie --char-card <项目根>/01_人物卡与冲突网.md

# 3. 切片导出 1–20 章签约审稿包
python skills/webnovel-long-studio/scripts/export_long.py --chapters-dir <项目根>/正文 --out-docx <项目根>/交付/旧城诡律_签约包.docx --out-txt <项目根>/交付/旧城诡律_签约包.txt --title "旧城诡律" --range 1-20
```

运行回归测试：

```bash
python -B -m unittest discover -s tests -v
```

## 参考文档

- [轻世界观与防通胀升级卡](skills/webnovel-long-studio/references/world-and-progression.md)：一页轻世界观 13 项坐标、1 主 1 次底层能源、4–7 大阶质变设计与四重防通胀限制。
- [立体人物与四大冲突网](skills/webnovel-long-studio/references/characters-and-conflicts.md)：主角三级卡与五步弧、8 项反派卡、8 项反工具人配角卡及非主角隐秘关系网。
- [节奏控盘、黄金三章与防崩文复盘](skills/webnovel-long-studio/references/pacing-and-anti-collapse.md)：黄金三章定调、5–10 章滚动阶段细纲、副本冲突轮换、瘦身四表维护与每 10–20 万字错题本前向填坑。
- [反呆板正文技法与投稿前双轨体检](skills/webnovel-long-studio/references/prose-craft-and-precheck.md)：场景三法、动作四法、生活体感写法、番茄 2026-11 投稿前 15 项必查信号与 B 轨「反向通读」审校。
- [人物命名平衡与书名/章名去 AI 味规范](skills/webnovel-long-studio/references/naming-and-titling.md)：六大题材姓氏配额、高频意象字熔断、异构 3 风格书名矩阵与长篇反剧透章名规范。
- [平台建书与投稿填表词库](skills/webnovel-long-studio/references/platform-submission-tags.md)：番茄/七猫实测分类与预设原词标签库、选标防雷规则与《投稿建书填表清单》输出模板。

## 隐私与许可证

所有辅助脚本均在本地工作区内读写文件，不会上传任何原稿。本仓库采用 [MIT License](LICENSE) 开源（Copyright © 2026 LilHaopeng）。
