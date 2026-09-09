# ArticleOptimization50K RuleLibrary

版本：1.0.0-dev  
产品：五万字内文章优化  
编辑策略：`GENERATED_READ_ONLY`；发现问题请修改AINovelWeights或SharedCore正式源并重建，禁止手改本目录。

## 唯一读取顺序

1. [发行与兼容声明](release.yaml)
2. [文章全阶段路由](flow/README.md)与[阶段图](flow/phase-map.yaml)
3. [文章规则治理](rules/governance/responsibility-matrix.yaml)和[rules/current](rules/current/)
4. [产品权重](weights/README.md)与[presets](presets/README.md)
5. [文章合同](templates/contracts/README.md)、[文章项目骨架](templates/project-skeleton/)和[文章专属核验模板](templates/audit/README.md)
6. [逐资产选择清单](selection-manifest.yaml)及[输出SHA清单](manifests/file-manifest.tsv)

## 产品范围

本快照只优化不超过50,000个Unicode字符的既有TXT、Markdown或粘贴文本。50,000允许创建项目；50,001必须在运行、候选和模型调用创建前阻断，且不留下半成品。原稿以SHA锁定并永久只读，所有分段和全文结果均为独立候选；明显结构或因果修复必须先由作者选择，最后由作者决定是否采用并另存导出。

当前包含31条accepted/stable公开权重快照、11条文章适用硬规则，以及T06、T07、T11、T12、T14、T16和T17合同族。文章按语义边界分段，重叠区只读且一个字符范围只有一个写入所有者；全部分段通过后仍须从标题到末字独立全文复核。

## 明确排除

本产品不创建或重命名复用母纲、卷纲、工作单元W、正式章C、全卷连续稿或跨卷交接对象。共享规则源中的小说专属条款不在文章阶段图触发；文章对象、门禁和失效链以T12、产品阶段图及产品规则治理文件为准。

## 证据边界

源指纹：`A969663273A3590A4595DBFEB721F5AB2E18DC082E76DB3FD3677CEC50496D87`。本目录只证明可追溯、脱敏和确定性产品快照；不单独证明S15的50,000字符真实全链、生产模型调用、作者对实际优化效果的确认或formal发行。
