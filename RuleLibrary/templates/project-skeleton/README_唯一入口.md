# 五万字文章优化项目骨架

项目类型：`article-optimization`。该骨架与小说生产并列，不伪造母纲、卷纲、细纲或人物设定。

## 固定链路

```text
导入前阻断检查
→ 原稿只读SHA
→ 全文分段与全局台账
→ 优化计划
→ 逐段候选（重叠区只读、单段写权）
→ 全文合成
→ 从标题到末字独立核验
→ 作者对照确认
→ 另存导出
```

字符数 `>50000` 必须在创建运行和候选之前阻断，不得留下半成品。运行实例从 [T12项目模板](../contracts/templates/t12-article-project.template.yaml)、[分段模板](../contracts/templates/t12-segment-plan.template.yaml)和[合成模板](../contracts/templates/t12-article-assembly.template.yaml)复制；禁止直接修改正式模板。

## 目录

- `00-original`：导入原稿及只读SHA。
- `01-truth`：全文术语、人物、事实、保护段和语气约束。
- `02-segments`：语义分段、交界预览和唯一写权范围。
- `03-candidates`：逐段候选和全篇候选，不覆盖原稿。
- `04-audits`：逐规则证据、修改处数、保留理由和全文复核。
- `05-author-delivery`：作者对照、确认与另存导出。
- `recovery`：运行快照、失效、Outbox和恢复记录。
