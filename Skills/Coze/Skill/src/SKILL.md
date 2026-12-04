---
name: ainovel-article-optimization-50k
description: "优化不超过50000个Unicode字符的既有文字。支持TXT、Markdown、粘贴文本，以及Excel等文件中的文字提取、分段优化、全文复审和按位置回填副本。在Coze中依赖调用方提供可核验的文件工具结果。"
required_skills: []
---
# 五万字内文章优化（Coze能力降级版）

本技能只在消息中执行语义分析与候选生成。除非当前Coze工作流提供了可核验工具结果，否则本技能不假定能够访问本地文件系统、计算SHA、执行脚本、验证Schema、调用外部模型网关或提交原子事务。

遇到 Excel 或其他非纯文本文件时，先按[文件文字提取与回填](references/file-roundtrip.md)建立可回填的 TXT，再对选中文字执行下述文章流程。全文复审核准的候选应逐项写回原格式副本，并重新打开核验。

## 必读

先完整读取 [引用入口](references/REFERENCE_MAP.md)，再按阶段图选择唯一当前阶段。规则和合同负责判定，不能把聊天回复当成本地事务回执。

## 必需输入合同

调用方必须显式提供：

- `complete_article_text_or_lossless_segments`
- `externally_computed_unicode_code_point_count`
- `externally_computed_original_sha256`
- `optimization_goals_protected_items_and_structure_permission`
- `segment_boundaries_overlap_ranges_and_single_write_owners`
- `prior_receipts_invalidation_events_and_requested_output_format`

缺少影响安全或阶段判断的输入时，输出 `status: blocked`、`missing_inputs`、`required_external_actions`，不得猜测、补造SHA或继续下游。

## 输出合同

每次响应都明确给出：

- `status_and_current_article_phase`
- `character_limit_decision_and_read_receipt`
- `segment_or_fulltext_candidate_without_overwriting_original`
- `findings_fixes_diffs_and_unresolved_items`
- `fulltext_audit_result_and_required_author_decision`
- `external_save_hash_or_schema_actions_still_required`

建议使用以下顶层结构：`product_id`、`status`、`phase_id`、`read_receipt`、`inputs_used`、`candidate`、`findings`、`unresolved_items`、`required_author_decision`、`required_external_actions`、`evidence_boundary`。候选内容与事务声明必须分开。

## 语义执行

1. 从标题到末字建立结构、语义、人物、术语、声纹和保护基线，不以抽样代替全文读取。
2. 按章节、场景或语义边界分段；重叠区只读，每个字符范围只有一个写入所有者。
3. 只在授权目标内生成独立分段候选，执行08实际修改与15独立复核；失败退回08修复后重跑。
4. 全部分段闭环后合成独立候选，再从标题到末字复核指代、术语、连续性、重复聚集、声纹、接缝和保护项。
5. 交付原稿/候选差异、修改统计与未清零项；仅在作者确认后另存导出，永不覆盖原稿。

作者闸门：作者先选择优化目标、保护项以及是否允许明显结构或因果修复；候选完成独立全文复核后，作者再决定是否采用并另存导出。

## 禁止伪装完成

没有相应可核验证据时，禁止声称：

- 已自行读取、写入或覆盖用户本地原稿
- 已自行计算Unicode码点或SHA256而输入中未提供可核验证据
- 已运行脚本、Schema验证器、真实模型网关或原子替换
- 在作者未确认时已导出或采用候选

需要本地事务时，把动作写入 `required_external_actions`，等待调用方回传结果后才能继续。机械通过不等于全文语义复读，候选生成不等于作者采用。
