# 五万字内文章优化技能引用入口

本目录是 `article-optimization-50k` RuleLibrary 的最小公开执行闭包，共 84 个正式源文件。它服务于技能运行，不替代独立 RuleLibrary 发行包，也不包含逐条权重 YAML、来源语料、私有证据或构建工具。

## 固定读取顺序

1. [发行与兼容声明](rulelibrary/release.yaml)
2. [阶段图](rulelibrary/flow/phase-map.yaml)
3. [规则职责矩阵](rulelibrary/rules/governance/responsibility-matrix.yaml)、[规则关系](rulelibrary/rules/governance/relations.yaml)与[规则总索引](rulelibrary/rules/current/00_规则总索引.md)
4. 当前阶段涉及的规则正文
5. [合同索引](rulelibrary/templates/contracts/README.md)及当前对象所需写作模板、设定模板、核验模板、Schema和项目骨架
6. [产品预设](rulelibrary/presets/README.md)与[聚合权重包](rulelibrary/weights/compiled/product-pack.jsonl)

## 身份与边界

- 产品范围：对不超过50,000个Unicode字符的既有文章做只读原稿锁定、语义分段、候选优化、独立全文复核与作者确认导出。
- RuleLibrary 版本：`1.0.0-dev`；状态：`development_snapshot`。
- RuleLibrary 源指纹：`A969663273A3590A4595DBFEB721F5AB2E18DC082E76DB3FD3677CEC50496D87`。
- 本引用闭包指纹：`1813D45ACEF999BE8A25C565EAFB8765186B2AE0FC338EBE206BAC51E67B92B4`。
- 作者闸门：作者先选择优化目标、保护项以及是否允许明显结构或因果修复；候选完成独立全文复核后，作者再决定是否采用并另存导出。
- Markdown中指向未内嵌资产的链接会降级为“独立RuleLibrary路径”文字。
- [源文件与输出SHA映射](manifests/source-map.tsv)用于证明复制与链接降级，不证明真实模型调用、语义效果或作者验收。
