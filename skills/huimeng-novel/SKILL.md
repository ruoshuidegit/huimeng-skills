---
name: huimeng-novel
description: 绘梦 AI 小说创作技能 — AI 辅助创作小说，包括构思、大纲生成、章节生成、评审优化。当用户需要 AI 辅助创作小说或需要将小说创意转为完整作品时使用此技能。
version: 0.1.0
requires:
  env:
    - HUIMENG_API_KEY
---

# 绘梦 AI 小说创作

AI 辅助创作小说全链路：构思 → 大纲 → 章节生成 → 评审 → 优化 → 导出。

## 可用脚本

### create_novel.py — 创建小说项目
```bash
python3 scripts/create_novel.py "小说标题" [--genre 玄幻] [--concept "故事构思"]
# 或导入已有小说
python3 scripts/create_novel.py --import-file novel.txt
```

### generate_blueprint.py — 生成大纲/世界观
```bash
python3 scripts/generate_blueprint.py <PROJECT_ID> [--chapters 10]
```

### generate_chapters.py — 生成章节
```bash
# 生成指定章节
python3 scripts/generate_chapters.py <PROJECT_ID> --chapter 1
# 批量生成
python3 scripts/generate_chapters.py <PROJECT_ID> --all
```

### review_novel.py — 评审小说
```bash
# 一致性审查
python3 scripts/review_novel.py <PROJECT_ID> --type consistency
# 六维评审
python3 scripts/review_novel.py <PROJECT_ID> --type six-dimension
```

### export_novel.py — 导出小说
```bash
python3 scripts/export_novel.py <PROJECT_ID> [--format txt] [--output novel.txt]
```

## 典型工作流

1. `create_novel.py` 创建小说项目
2. `generate_blueprint.py` 生成大纲和世界观
3. `generate_chapters.py --all` 批量生成章节
4. `review_novel.py` 评审后优化
5. `export_novel.py` 导出完整小说
6. 可使用 `huimeng-drama` 的 `import_novel.py` 将小说转为短剧
