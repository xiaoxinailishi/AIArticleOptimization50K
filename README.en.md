# AIArticleOptimization50K

[中文首页](README.md) | English

[Download the v1.1.0 SkillHub package](packages/aiarticleoptimization50k-1.1.0.zip). Extract selected text from an .xlsx workbook, review the edits, and return them to their original cells in a copy. Word guidance covers paragraphs and tables; preservation of complex layouts and tracked changes has not been tested.

## Current local library entry points (2026-10-09)

The repository root now includes a complete [rule library](规则库/README.md) and separate [weight library](权重库/README.md). No historical directory is needed. Original RuleLibrary and embedded skill references remain for compatibility. This directory update does not change skill/rule versions or acceptance status.

Copy-ready instruction for WorkBuddy or another AI with access to repository files:

> Read Skills/Codex/SkillHub/src/SKILL.md completely and follow its required references. Start the full rules at 规则库/README.md and weights at 权重库/README.md; read relevant cards completely before adoption. Confirm manuscript location, editing goals, protected content and permission for structural changes. Read the whole text and select methods for actual problems. Preserve originals and save authorized candidates separately. Report inaccessible files or input beyond 50,000 Unicode characters; do not silently truncate.

A rule library and AI skill package for revising existing Chinese text. Preserve the original, revise by semantic segments, conduct an independent full-text review, and let the author decide whether to adopt the result.

The exact input limit is **50,000 Unicode characters**, not 50,000 English words. Input may be existing TXT, Markdown, or pasted text. This product does not create novel outlines, volume plans, detailed fiction plans, or a novel from scratch. This page is translated; the underlying library is primarily Chinese.

## Capabilities

- Define revision goals, protected content, style preferences, and permitted changes before editing.
- Review unnatural phrasing, repetitive explanation, report-like prose, dialogue, and information/action continuity.
- Segment by meaning, keep overlapping context read-only, and assign a single editing owner to each character range.
- Review the assembled text independently from title to final character; passing segment reviews is not full-text acceptance.
- Ask the author to choose before substantial structural or causal repairs, and keep every revision candidate separate from the original.

## Getting started

1. Read the [library entry point](RuleLibrary/README.md) and [article phase routing](RuleLibrary/flow/README.md).
2. For Codex, read the [installation notes](Skills/Codex/INSTALL.md) and choose PersonalPlugin or SkillHub. For Coze, read the [Coze notes](Skills/Coze/INSTALL.md). Avoid duplicate installations.
3. Keep your manuscript outside this repository and specify goals, protected elements, and structural-edit permissions.
4. Count characters, preserve a read-only original snapshot, produce revision candidates, and review the entire assembled text. Select a version and export it separately.

Example instruction:

> Start from RuleLibrary/README.md. Check the Unicode character count before creating a project, then preserve a read-only original baseline. Produce a separate revision candidate for natural Chinese while retaining meaning and personal style. Ask before substantial structural or causal changes. Do not overwrite the original or create novel outlines.

## Copy-ready task prompts

Provide the repository files to your AI or install the appropriate skill first. A prompt neither replaces the rules nor proves the repository has been read. Replace bracketed fields with your requirements.

### Light revision while preserving meaning

> Use AIArticleOptimization50K to revise [original file]. Start from RuleLibrary/README.md and count Unicode characters first. If the input exceeds 50,000 characters, stop before creating a project, candidate, or model call. Preserve a read-only original baseline. Keep meaning, facts, personal voice, and structure as the highest constraints while repairing awkward phrasing, repetition, and transitions. Return a separate candidate and a change summary. Do not invent facts, change the author's position, or overwrite the original.

### Natural Chinese and less formulaic AI-style prose

> Use AIArticleOptimization50K to revise [original file] for [audience], with a [tone] tone, protecting [protected elements]. Check the 50,000-Unicode-character limit and lock the original as read-only. Segment by meaning rather than a fixed size; overlapping context must remain read-only. Address report-like or translated phrasing, unnatural dialogue, and information/action continuity while preserving functional rhetoric, rhythm, and personal expression. Do not mechanically replace words with synonyms. After segment revisions, independently reread the entire text from title to final character and let me choose whether to adopt it.

### Discuss structural changes before implementation

> Use AIArticleOptimization50K to assess [original file]. Check the character boundary and original-manuscript protections first. Identify structural, causal, and information-order problems with evidence and alternative repair plans. For now, provide diagnosis and a revision plan only, not revised prose. Produce a separate candidate only after I choose a plan and authorize editing. Do not create novel outlines, volume outlines, W work units, or C chapters.

## Project names and search terms

**AI article polishing, text revision, Chinese text editing, long-form editing, manuscript polishing, full-text review, preserve author voice, semantic segmentation, read-only original, writing prompts, 50000 Unicode characters, Codex skill, Coze skill.** The limit is not 50,000 English words.

Chinese discovery terms: **AI 文章润色、五万字润色、50000 字文本优化、中文文本优化、长文润色、文章修改、全文复核、保留原意、个人风格、去 AI 腔、语义分段、只读原稿、写作提示词、Codex 技能、扣子技能**。

## Contents and packages

| Content | Location |
|---|---|
| Article rules, templates, contracts, and helper tools | [RuleLibrary](RuleLibrary/README.md) |
| Article-specific phase routing | [flow](RuleLibrary/flow/README.md) |
| 31 product decision-weight assets | [weights](RuleLibrary/weights/README.md) |
| Codex plugin source | [PersonalPlugin](Skills/Codex/PersonalPlugin/src/) |
| Codex SkillHub source | [SkillHub](Skills/Codex/SkillHub/src/) |
| Coze skill source | [Coze](Skills/Coze/Skill/src/) |
| Codex ZIPs and checksums | [Codex packages](Skills/Codex/releases/v1.0.0/) |
| Coze ZIP and checksums | [Coze package](Skills/Coze/releases/v1.0.0/) |
| Complete rule-library ZIP | [RuleLibrary ZIP](packages/ainovel-article-optimization-50k-rulelibrary-v1.0.0.zip) |

## Input and manuscript protection

50,000 characters is allowed. At 50,001 characters, execution must stop before creating a run, candidate, or model call, leaving no partial project. The original is SHA-locked and remains read-only. Permission to revise language is not permission to restructure content, invent facts, or change the author's position.

This is a distribution of rules and skills, not a completed desktop application or standalone model service. It needs a compatible AI environment. Model output may still omit information, introduce incorrect edits, or harm style; the author must review and select the final version.

## Version and evidence boundaries

Prepared on 2026-09-09 from `RC-LIGHT-20260908-01`, this snapshot contains 31 decision-weight assets and 11 article-applicable rules. “Weights” means writing-decision assets, not model parameters or LoRA adapters.

The library version is `1.0.0-dev`; `v1.0.0` in ZIP names is the existing package version. Upstream `review_candidate` and `not_published` fields remain as build provenance. GitHub upload does not establish stable-release or author acceptance. Builder paths refer to upstream tools; the complete development/build system is not included here.

Author manuscripts, private corpora, credentials, and internal evaluation logs are excluded. File/package checks do not prove production-model performance or successful revision of a real article. Check your provider's data-processing terms and costs before using an external model.

For whole-book outlines, volume outlines, detailed fiction plans, and prose generation, use the separate [AINovelProduction](https://github.com/xiaoxinailishi/AINovelProduction) product. Private repository links require access permission.

## Licensing

No new open-source license is granted in this distribution. Repository visibility alone does not grant unrestricted redistribution, adaptation, or commercial-use rights; confirm permissions with the rights holder.
