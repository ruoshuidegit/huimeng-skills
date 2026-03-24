---
name: huimeng-storyboard
description: 绘梦分镜与渲染技能 — 从剧本生成分镜、生成提示词、批量渲染视频。当用户需要将剧本转为分镜或批量生成视频时使用此技能。
version: 0.1.0
requires:
  env:
    - HUIMENG_API_KEY
---

# 绘梦分镜与渲染

从剧本生成分镜，为每个镜头生成 AI 提示词，批量渲染视频。

## 可用脚本

### generate_storyboard.py — 生成分镜
从分集剧本自动生成分镜镜头。

```bash
python3 scripts/generate_storyboard.py <EPISODE_ID>
```

### generate_prompts.py — 生成提示词
为分镜镜头生成图片/视频 AI 提示词。

```bash
python3 scripts/generate_prompts.py <SHOT_ID>
python3 scripts/generate_prompts.py --episode <EPISODE_ID> --all
```

### render_shots.py — 批量渲染视频
批量渲染分镜镜头为视频。

```bash
python3 scripts/render_shots.py <EPISODE_ID> [--batch]
python3 scripts/render_shots.py --shot <SHOT_ID>
```

### query_batch.py — 查询批量渲染进度
```bash
python3 scripts/query_batch.py <BATCH_ID> [--wait]
```

### manage_shots.py — 管理镜头
```bash
python3 scripts/manage_shots.py list <EPISODE_ID>
python3 scripts/manage_shots.py get <SHOT_ID>
python3 scripts/manage_shots.py update <SHOT_ID> --prompt "新提示词"
python3 scripts/manage_shots.py delete <SHOT_ID>
```

## 典型工作流

1. `generate_storyboard.py` 从剧本生成分镜
2. `generate_prompts.py --all` 批量生成 AI 提示词
3. `render_shots.py --batch` 批量渲染
4. `query_batch.py --wait` 等待渲染完成
