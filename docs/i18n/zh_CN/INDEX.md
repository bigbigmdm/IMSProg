# IMSProg 文档中文译本：索引与约定

本目录（`docs-cn/`）是仓库文档（根 `README.md` 与 `ChangeLog`）的中文翻译镜像，另附三个 man 页的补充翻译，供中文读者快速上手与查阅。
IMSProg 是 CH341A/CH347T/FT232H 编程器（I2C、SPI、MicroWire EEPROM/Flash 芯片读写）的 Qt 图形界面工具，GPL-3.0，上游 bigbigmdm/IMSProg（作者 Mikhail Medvedev），发布节奏慢（约月级至季级）。软件 UI 自带 zh_CN/zh_TW 翻译（社区贡献），文档无中文版，本译本补上。
译文基线：fork `toneywoo/IMSProg` 分支 `cn`，上游基线 commit `75490bda`（2026-12-15 首次翻译）。

## 组织约定

- **镜像树**：仓库无 `docs/` 目录，按 llama-swap/llama.cpp 先例镜像**仓库根**的文档：
  `README.md` ↔ `docs-cn/README.md`，`ChangeLog` ↔ `docs-cn/ChangeLog`（保持原名，无扩展名）。
- **man 页为补充翻译、不是镜像**：三个 `.1.gz` 压缩 roff 解压后译为 markdown，放 `docs-cn/man/`
  （`IMSProg.md`、`IMSProg_editor.md`、`IMSProg_database_update.md`）。内容与 README 用法章节有重叠，
  按 man 页自身结构（NAME/SYNOPSIS/DESCRIPTION/OPTIONS/AUTHOR）翻译。
- **原文不动**：`README.md` 与 `ChangeLog` 保持上游原样。译文只增不改原文，将来 `cn` 分支合并上游时冲突面最小
  （上游永远不碰 `docs-cn/`）。
- **每篇译文头部**带一行元信息：原文路径、基线 commit、翻译日期，便于上游前进后判断是否过期。
  元信息行放在文件最顶（本仓库文档无 YAML frontmatter）。
- **互链规则**：文内链接若目标已有中文译本则指向译本（镜像树内的相对路径），否则指回原文英文版
  （`../README.md` 或按层级）；锚点随译文标题改写。绝对外链（GitHub、antenna-dvb-t2.ru、发行版仓库）原样保留。
- **图片资源不镜像**：`img/` 等二进制资源留在原处，译文里的引用加 `../` 前缀指回仓库原路径。
- **保留英文**：芯片型号（24Cxx、25xx、W25Qxx、GD25Qxx…）、厂商名、协议与格式名
  （SPI、I2C、MicroWire、EEPROM、NOR/NAND Flash、DataFlash、FeRAM、Intel HEX、CSV、SFDP、JEDEC）、
  产品名（IMSProg、IMSProg_editor、IMSProg_database_update、CH341A、CH347T、FT232H、Qt、CMake）、
  文件名与配置键不译；界面术语与上游自带 zh_CN 翻译对齐（见 `glossary.md`），全书统一。

## 收录范围

- **收录**：`README.md`（约 37KB，16 节）、`ChangeLog`（约 10KB）、man 页 3 篇。
- **跳过**：`deployment/`（打包脚本与 arch 配方）、`.github/`、`.circleci/`、`language/*.ts`（Qt 翻译数据，
  是术语源不是文档）、`img/`（图片）、CMake 与构建脚本、`IMSProg_programmer/other/index.html`
  （README 的 pandoc 渲染产物，无独立内容）、`.desktop`/`.metainfo.xml`/`.rules`（打包元数据）。
- **芯片清单节**（README `## 支持的芯片列表`，约 290 行）：型号与厂商名原样保留，仅译说明文字
  （如 24LC515 的接线注记）。该节随发布增长，是同步核对的重点。

## 批次与进度

| 批次 | 范围 | 规模 | 状态 |
| --- | --- | --- | --- |
| 第一批（全部文档） | README、ChangeLog、man/IMSProg、man/IMSProg_editor、man/IMSProg_database_update | 5 篇 / 约 50KB | **完成**（2026-12-15，另有 INDEX.md 与 glossary.md） |

## 翻译约定

- 语气：技术文档直译为主，不添油加醋；原文的警告/提醒句式（`> [!NOTE]`、`:information_source:`）保留强调语气。
- 界面术语（按钮、菜单项）按上游 zh_CN 译名对齐文档用词，使读者在中文界面下能对上号。
- 长句可拆分为中文短句，但不得增删技术事实；接线、引脚、电压等操作细节逐字核对。
- 表格、代码块、命令行示例保留命令原文，仅译表头、说明文字与代码块内注释。
- GitHub .alerts 语法（`> [!NOTE]` 等）与 emoji 短代码（`:information_source:`）原样保留。
- 原文的拼写错误照实翻译、不替上游纠错（如热键表 `Chrl+H`、`45xxx DataFlash` 行），但明显笔译错
  （如 SavePart/LoadPart 同用 `Ctrl+Shift-S`）在译文里保留原文写法，不擅自"修正"。

## 同步约定

- 本地克隆为浅克隆（`--depth 1 --filter=blob:none --sparse`，非 cone 模式，只检出 README.md、ChangeLog、
  三个 `.1.gz`、三个 `zh_CN.ts` 与 `docs-cn/`）。
- 同步用**移植法**：拉最新 main → 把 `docs-cn/` 整目录恢复到新基线 → 对照上游 README/ChangeLog 改动
  重译受影响篇目、更新各篇头注基线。浅历史先加深即可正常 merge，找不到公共祖先时才退回纯移植。
- 上游发布节奏慢（v1.9.x 约月级），每次同步以 `ChangeLog` 与 README diff 为准；
  芯片清单节增长快（新增芯片支持是主要更新内容），重译时整节比对。