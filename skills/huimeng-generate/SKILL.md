---
name: huimeng-generate
description: 绘梦 AI 生图/生视频技能 — 通过绘梦 AI 平台生成高质量图片和视频。支持文生图、图生图、文生视频、图生视频等模式。当用户需要 AI 生成图片或视频时使用此技能。
version: 0.1.0
requires:
  env:
    - HUIMENG_API_KEY
---

# 绘梦 AI 生图/生视频

通过绘梦 AI 的 OpenAPI 生成高质量图片和视频。

## 可用脚本

### generate_image.py — 生成图片
文生图或图生图。

```bash
python3 scripts/generate_image.py "提示词描述" [--mode MODE] [--width W] [--height H] [--reference IMAGE_PATH]
```

参数：
- `prompt`：图片描述提示词（必填）
- `--mode`：生成模式（默认 flux），可通过 list_modes.py 查看
- `--width`：图片宽度（默认 1024）
- `--height`：图片高度（默认 1024）
- `--reference`：参考图片路径（图生图模式）

输出示例：
```json
{"task_id": "abc123", "status": "processing", "message": "任务已提交"}
```

### generate_video.py — 生成视频
文生视频或图生视频。

```bash
python3 scripts/generate_video.py "提示词描述" [--mode MODE] [--reference IMAGE_PATH] [--duration SECONDS]
```

参数：
- `prompt`：视频描述提示词（必填）
- `--mode`：生成模式（默认 seedance）
- `--reference`：参考图片路径（图生视频模式）
- `--duration`：视频时长秒数（默认 5）

### query_task.py — 查询任务状态
查询生成任务的当前状态和结果。

```bash
python3 scripts/query_task.py <TASK_ID> [--wait]
```

参数：
- `task_id`：任务 ID（必填）
- `--wait`：等待任务完成后返回（轮询模式）

输出示例：
```json
{"task_id": "abc123", "status": "completed", "result_url": "https://..."}
```

### list_modes.py — 列出可用模式
列出当前可用的图片/视频生成模式。

```bash
python3 scripts/list_modes.py [--type image|video]
```

### download_result.py — 下载生成结果
将生成结果下载到本地。

```bash
python3 scripts/download_result.py <TASK_ID> [--output-dir DIR]
```

## 典型工作流

1. 调用 `generate_image.py` 或 `generate_video.py` 提交生成任务
2. 获取返回的 `task_id`
3. 调用 `query_task.py --wait` 等待任务完成
4. 调用 `download_result.py` 下载结果文件
5. 向用户展示生成结果
