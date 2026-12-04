# AIArticleOptimization50K 五万字文字去Ai味优化

中文首页 | [English](README.en.md)

[下载 SkillHub v1.1.0](packages/aiarticleoptimization50k-1.1.0.zip)。普通 Excel 工作簿（.xlsx）支持文字提取、复审和按原单元格回填副本。Word 可按段落、表格定位文字；复杂排版与修订痕迹的回填尚未实测。

Excel 可指定工作表和文字范围，例如「优化实施计划表 D 列的事项说明，保持公式和金额，复审后回填到 Excel 副本」。其他文件按可定位的文字块先转 TXT，再优化、复读和回填。详见[文件往返说明](Skills/Codex/SkillHub/src/references/file-roundtrip.md)。

## 当前本地库入口（2026-10-09）

仓库根目录已补齐完整[规则库](规则库/README.md)和独立[权重库](权重库/README.md)，不需要到历史目录寻找。原 RuleLibrary 和技能内部引用保留兼容；本次目录整理不改变技能、规则版本或验收状态。

WorkBuddy 等能读取仓库文件的 AI 可使用以下提示词：

> 先完整读取 Skills/Codex/SkillHub/src/SKILL.md 并按其引用读取必需文件。完整规则从规则库/README.md进入，权重从权重库/README.md进入，采用前完整读取相关卡片。先确认原稿位置、优化目标、必须保留的内容与结构调整权限，全文读取后按实际问题选权。保护原稿，另存授权的候选；无法读取文件或超过50,000个Unicode字符时明确说明，不静默截断。

面向既有中文文章的优化规则库与 AI 技能包：先保护原稿，再按语义分段润色，最后进行独立全文复核，由作者决定是否采用。英文定位：**AI article polishing, Chinese text revision, long-form editing and full-text review up to 50,000 Unicode characters**。

“五万字”的精确边界是 **50,000 个 Unicode 字符**，不是五万个英文单词。支持已有 TXT、Markdown 或粘贴文本；它不负责从零生成小说母纲、卷纲、细纲或完整小说。

## 能做什么

- 先确定润色目标、保护内容、风格偏好和允许修改的范围。
- 识别生硬语序、重复解释、报告腔、对白不自然和信息／动作承接问题。
- 按语义边界分段，重叠上下文只读，同一字符范围只有一个修改责任区。
- 合成全文后，从标题到末字重新独立复核，不能用“各段都通过”代替全文验收。
- 对明显结构或因果修复先征求作者选择；所有结果为独立候选，不覆盖原稿。

## 快速开始

1. 阅读[规则库入口](RuleLibrary/README.md)与[文章阶段路由](RuleLibrary/flow/README.md)。
2. 使用 Codex 时，阅读[安装说明](Skills/Codex/INSTALL.md)，选择 PersonalPlugin 或 SkillHub；使用扣子时，阅读[扣子说明](Skills/Coze/INSTALL.md)。不要重复安装同一产品的不同形态。
3. 在本仓库之外保存原稿，并告知 AI 润色目标、保护项和结构修改权限。
4. 执行字符计数、原稿只读快照、分段候选和全文复核；复读后决定采用哪个版本，再另存导出。

可向 AI 提供这样的任务说明：

> 请从 RuleLibrary/README.md 进入，先核对 Unicode 字符数，再保存只读原稿基线。以中文自然、保留原意和个人风格为目标生成独立润色候选。明显结构或因果改动先问我；不要覆盖原稿，也不要生成小说母纲、卷纲或细纲。

## 可直接复制的任务提示词

先把本仓库文件提供给 AI，或安装对应技能；提示词不是规则全文，也不保证 AI 已读取仓库。将方括号内容替换为自己的要求。

### 保留原意的轻度润色

> 使用 AIArticleOptimization50K（五万字内文章润色）处理[原稿文件]。从 RuleLibrary/README.md 进入，先核对 Unicode 字符数；超过 50,000 时在创建项目、候选和模型调用前停止。保存原稿只读基线，以保留原意、事实、个人语气和结构为最高约束，修复明显语序、生硬表达、重复解释和衔接问题。输出独立候选和修改摘要，不补造事实，不改变立场，不覆盖原稿。

### 中文自然度与去 AI 腔

> 使用 AIArticleOptimization50K 优化[原稿文件]，目标读者是[读者]，希望的语气是[语气]，必须保护的内容是[保护项]。先核对 50,000 Unicode 字符上限并锁定只读原稿。按语义而非固定字数分段；重叠上下文只读。处理报告腔、翻译腔、不自然对白和信息／动作承接，但保留有功能的修辞、节奏与个人表达。禁止机械同义词替换。分段完成后重新从标题到末字独立复核，再交我选择是否采用。

### 允许讨论结构，但先提方案

> 使用 AIArticleOptimization50K 评估[原稿文件]。先完成字符边界和原稿保护检查，再列出影响阅读的结构、因果与信息顺序问题，说明依据并提供可选方案。此次只给诊断和修改计划，不生成润色正文；待我选定方案并授权后再输出独立候选。不要创建小说母纲、卷纲、W 工作单元或 C 正式章。

## 项目名称与检索关键词

中文：**AI 文章润色、五万字润色、50000 字文本优化、中文文本优化、长文润色、文章修改、全文复核、保留原意、个人风格、去 AI 腔、语义分段、只读原稿、写作提示词、Codex 技能、扣子技能**。

English: **AI article polishing, text revision, Chinese text editing, long-form editing, manuscript polishing, full-text review, preserve author voice, semantic segmentation, read-only original, writing prompts, 50000 Unicode characters, Codex skill, Coze skill**。这里的字符上限不是 50,000 English words。

## 文件与下载

| 内容 | 入口 |
|---|---|
| 文章规则、模板、合同与辅助工具 | [RuleLibrary](RuleLibrary/README.md) |
| 文章专属阶段路由 | [flow](RuleLibrary/flow/README.md) |
| 31 条产品权重快照 | [weights](RuleLibrary/weights/README.md) |
| Codex 插件源码 | [PersonalPlugin](Skills/Codex/PersonalPlugin/src/) |
| Codex SkillHub 源码 | [SkillHub](Skills/Codex/SkillHub/src/) |
| 扣子技能源码 | [Coze](Skills/Coze/Skill/src/) |
| Codex 两种 ZIP 与校验值 | [Codex packages](Skills/Codex/releases/v1.0.0/) |
| 扣子 ZIP 与校验值 | [Coze package](Skills/Coze/releases/v1.0.0/) |
| 完整规则库 ZIP | [RuleLibrary ZIP](packages/ainovel-article-optimization-50k-rulelibrary-v1.0.0.zip) |

## 输入与保护边界

50,000 字符允许创建项目；50,001 字符必须在创建运行、候选或模型调用之前阻断，不留下半成品。原稿以 SHA 锁定并保持只读。普通语言修复不等于获得重构内容、补写事实或改变立场的授权。

该仓库提供规则与技能分发资产，不是已完成的桌面应用或独立模型服务。使用时需要兼容的 AI 环境；模型输出仍可能遗漏、误改或损害风格，最终版本由作者复读选择。

## 当前版本与证据边界

本仓库是 2026-09-09 整理的产品分发快照，来自 `RC-LIGHT-20260908-01`，包含 31 条产品权重与 11 条文章适用硬规则。“权重”指写作决策资产，不是模型参数或 LoRA。

规则库内部版本为 `1.0.0-dev`；ZIP 文件名中的 `v1.0.0` 是既有打包版本。原始 `review_candidate`、`not_published` 等字段保留为上游构建身份，GitHub 上传不等于稳定发行或作者效果验收。构建器名称用于来源追溯，完整研发构建系统不在此仓库内。

不包含作者原稿、私有语料、密钥或内部评测运行日志。文件与包校验不等于生产模型实测，也不能保证实际文章的润色效果。使用外部模型前请核对提供商的数据处理方式与费用。

需要小说全文母纲、卷纲、细纲和正文生产时，请使用独立产品 [AINovelProduction](https://github.com/xiaoxinailishi/AINovelProduction)。私有仓库链接仅对已获权限的用户可用。

## 许可

本次分发未附加新的开源许可证。仓库可见性不等于授予任意再分发、改编或商业使用许可；相关授权应向权利人确认。
