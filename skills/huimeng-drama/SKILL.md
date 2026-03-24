---
name: huimeng-drama
description: 绘梦短剧项目管理技能 — 创建短剧项目、管理分集、导入小说内容。当用户需要创建或管理短剧项目、将小说导入为短剧时使用此技能。
version: 0.1.0
requires:
  env:
    - HUIMENG_API_KEY
---

# 绘梦短剧项目管理

管理短剧项目的完整生命周期：创建项目、分集管理、小说导入。

## 可用脚本

### create_project.py — 创建短剧项目
```bash
python3 scripts/create_project.py "项目名称" [--description "描述"]
```

### manage_episodes.py — 管理分集
```bash
# 列出分集
python3 scripts/manage_episodes.py list <PROJECT_ID>
# 创建分集
python3 scripts/manage_episodes.py create <PROJECT_ID> --title "第一集" --script "剧本内容"
# 更新分集
python3 scripts/manage_episodes.py update <EPISODE_ID> --title "新标题"
# 删除分集
python3 scripts/manage_episodes.py delete <EPISODE_ID>
```

### import_novel.py — 导入小说
将小说内容导入为短剧，自动拆分为多集。

```bash
python3 scripts/import_novel.py <PROJECT_ID> --file novel.txt [--target-episodes 5]
python3 scripts/import_novel.py <PROJECT_ID> --text "小说正文内容..." [--target-episodes 10]
```

### query_progress.py — 查询进度
查询导入/转换等异步任务的进度。

```bash
python3 scripts/query_progress.py <TASK_ID> [--wait]
```

### list_projects.py — 列出项目
```bash
python3 scripts/list_projects.py [--page 1] [--page-size 20]
```

## 典型工作流

1. `create_project.py` 创建短剧项目
2. `import_novel.py` 导入小说内容，自动拆分集数
3. `query_progress.py --wait` 等待导入完成
4. 使用 `huimeng-script` 技能生成剧本和抽取角色
