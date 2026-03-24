# 🎬 huimeng-skills

AI Agent Skills for [绘梦 AI](https://huimengai.com) — 让你的 AI Agent 轻松调用绘梦的 AI 生图、生视频、短剧创作等 AIGC 能力。

## ✨ 简介

huimeng-skills 是一组面向 AI Agent 的技能包（Skills），通过绘梦 AI 的 OpenAPI 提供以下能力：

- 🎨 **AI 生图** — 文生图、图生图，支持多种模式
- 🎥 **AI 生视频** — 文生视频、图生视频
- 🎬 **短剧项目管理** — 创建短剧、导入小说、分集管理
- 📝 **剧本与主体抽取** — 剧本生成、角色/场景/道具抽取
- 🖼️ **分镜与渲染** — 分镜生成、提示词生成、批量视频渲染
- 📖 **AI 小说创作** — 小说创作全链路

本项目遵循 [OpenClaw](https://github.com/openclaw/openclaw) 技能规范，可被支持该规范的 AI Agent 平台直接识别和调用。

## 📦 技能列表

| 技能包 | 说明 | 脚本 |
|--------|------|------|
| `huimeng-generate` | AI 生图/生视频 | `generate_image.py` `generate_video.py` `query_task.py` `list_modes.py` `download_result.py` |
| `huimeng-drama` | 短剧项目管理 | `create_project.py` `manage_episodes.py` `import_novel.py` `query_progress.py` `list_projects.py` |
| `huimeng-script` | 剧本 + 主体抽取 | `generate_script.py` `extract_characters.py` `extract_scenes.py` `extract_props.py` `bootstrap_init.py` `manage_characters.py` |
| `huimeng-storyboard` | 分镜 + 渲染 | `generate_storyboard.py` `generate_prompts.py` `render_shots.py` `query_batch.py` `manage_shots.py` |
| `huimeng-novel` | AI 小说创作 | `create_novel.py` `generate_blueprint.py` `generate_chapters.py` `review_novel.py` `export_novel.py` |

## 📥 快速安装

通过 npx skills 一键安装技能到你的项目中：

```bash
npx skills add ruoshuidegit/huimeng-skills
```

或安装指定技能包：

```bash
npx skills add ruoshuidegit/huimeng-skills --skill huimeng-generate
```

安装完成后，设置环境变量即可使用：

```bash
export HUIMENG_API_KEY="your-api-key"
```

🎉 就这么简单！技能文件会被添加到你的项目中，AI Agent 将自动识别并调用。

### 可选配置

| 环境变量 | 说明 | 默认值 |
|---------|------|--------|
| `HUIMENG_API_KEY` | **必填** API 访问密钥 | — |
| `HUIMENG_API_BASE` | API 基础地址 | `https://api.huimengai.com` |

## 🛠️ 手动使用 / 调试

### 前置要求

- Python 3.6+（仅使用标准库，无需安装额外依赖）
- `HUIMENG_API_KEY` 环境变量已设置

### 快速生成图片

```bash
# 文生图
python3 skills/huimeng-generate/scripts/generate_image.py "一只可爱的橘猫在阳光下打盹"

# 指定模式和尺寸
python3 skills/huimeng-generate/scripts/generate_image.py "赛博朋克城市夜景" --mode flux --width 1920 --height 1080

# 图生图（提供参考图）
python3 skills/huimeng-generate/scripts/generate_image.py "将这张照片转为动漫风格" --reference /path/to/image.png
```

### 生成视频

```bash
# 文生视频
python3 skills/huimeng-generate/scripts/generate_video.py "一只蝴蝶在花丛中飞舞"

# 图生视频
python3 skills/huimeng-generate/scripts/generate_video.py "让这张图片动起来" --reference /path/to/image.png
```

### 查询任务状态

```bash
python3 skills/huimeng-generate/scripts/query_task.py <TASK_ID>
```

### 下载结果

```bash
python3 skills/huimeng-generate/scripts/download_result.py <TASK_ID> --output-dir ./output
```

### 完整短剧创作流程

```bash
# 1. 创建短剧项目
python3 skills/huimeng-drama/scripts/create_project.py "我的第一部短剧" --description "一个关于冒险的故事"

# 2. 导入小说内容
python3 skills/huimeng-drama/scripts/import_novel.py <PROJECT_ID> --file ./novel.txt --target-episodes 5

# 3. 查询导入进度
python3 skills/huimeng-drama/scripts/query_progress.py <TASK_ID>

# 4. 生成剧本
python3 skills/huimeng-script/scripts/generate_script.py <EPISODE_ID>

# 5. 抽取角色/场景
python3 skills/huimeng-script/scripts/extract_characters.py <EPISODE_ID>
python3 skills/huimeng-script/scripts/extract_scenes.py <EPISODE_ID>

# 6. 生成分镜
python3 skills/huimeng-storyboard/scripts/generate_storyboard.py <EPISODE_ID>

# 7. 批量渲染视频
python3 skills/huimeng-storyboard/scripts/render_shots.py <EPISODE_ID> --batch

# 8. 查询渲染进度
python3 skills/huimeng-storyboard/scripts/query_batch.py <BATCH_ID>
```

## 📁 项目结构

```
huimeng-skills/
├── README.md
├── LICENSE
└── skills/
    ├── huimeng-generate/          # AI 生图/生视频
    │   ├── SKILL.md
    │   └── scripts/
    │       ├── _common.py
    │       ├── generate_image.py
    │       ├── generate_video.py
    │       ├── query_task.py
    │       ├── list_modes.py
    │       └── download_result.py
    │
    ├── huimeng-drama/             # 短剧项目管理
    │   ├── SKILL.md
    │   └── scripts/
    │       ├── _common.py
    │       ├── create_project.py
    │       ├── manage_episodes.py
    │       ├── import_novel.py
    │       ├── query_progress.py
    │       └── list_projects.py
    │
    ├── huimeng-script/            # 剧本 + 主体抽取
    │   ├── SKILL.md
    │   └── scripts/
    │       ├── _common.py
    │       ├── generate_script.py
    │       ├── extract_characters.py
    │       ├── extract_scenes.py
    │       ├── extract_props.py
    │       ├── bootstrap_init.py
    │       └── manage_characters.py
    │
    ├── huimeng-storyboard/        # 分镜 + 渲染
    │   ├── SKILL.md
    │   └── scripts/
    │       ├── _common.py
    │       ├── generate_storyboard.py
    │       ├── generate_prompts.py
    │       ├── render_shots.py
    │       ├── query_batch.py
    │       └── manage_shots.py
    │
    └── huimeng-novel/             # AI 小说创作
        ├── SKILL.md
        └── scripts/
            ├── _common.py
            ├── create_novel.py
            ├── generate_blueprint.py
            ├── generate_chapters.py
            ├── review_novel.py
            └── export_novel.py
```

## 🤖 Agent 集成指南

本技能包设计为被 AI Agent 自动调用。典型的工作流如下：

### 快速生成模式

```
用户: "帮我画一只猫"
  → Agent 调用 generate_image.py "一只可爱的猫"
  → 轮询 query_task.py 获取结果
  → download_result.py 下载图片
  → 向用户展示生成结果
```

### 完整 Pipeline 模式

```
用户: "把这个小说改编成5集短剧视频"
  → [huimeng-drama] create_project.py 创建项目
  → [huimeng-drama] import_novel.py 导入小说
  → [huimeng-drama] query_progress.py 轮询导入进度
  → 对每集循环:
    → [huimeng-script] generate_script.py 生成剧本
    → [huimeng-script] extract_characters.py 抽取角色
    → [huimeng-script] extract_scenes.py 抽取场景
    → [huimeng-storyboard] generate_storyboard.py 生成分镜
    → [huimeng-storyboard] render_shots.py 批量渲染
    → [huimeng-storyboard] query_batch.py 轮询渲染进度
  → 向用户展示完成的短剧
```

### 最佳实践

- **增量轮询**: 使用 `query_task.py` 和 `query_batch.py` 轮询时，建议间隔 3-5 秒
- **错误重试**: 网络错误时建议最多重试 3 次，指数退避
- **资源管理**: 批量渲染时注意并发限制，建议逐集处理
- **结果下载**: 生成完成后及时使用 `download_result.py` 下载，结果有效期有限

## 🔧 API 参考

### 鉴权

所有 API 请求通过 HTTP Header 进行 Bearer Token 鉴权：

```
Authorization: Bearer <HUIMENG_API_KEY>
```

### 积分消耗

- 所有生成操作会消耗对应的积分
- 积分余额可在绘梦 AI 平台查看
- API Key 绑定账户的积分池

## 🤝 贡献

欢迎提交 Pull Request 来添加新的技能或改进现有技能！

### 添加新技能

1. 在 `skills/` 目录下创建新的技能文件夹
2. 编写 `SKILL.md` 技能描述文件（遵循 OpenClaw 规范）
3. 在 `scripts/` 子目录中实现功能脚本
4. 更新本 README 的技能列表

## 📄 License

MIT License - 详见 [LICENSE](LICENSE) 文件
