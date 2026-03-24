---
name: huimeng-script
description: 绘梦剧本与主体抽取技能 — 从分集生成剧本、自动抽取角色/场景/道具、管理角色库。当用户需要生成剧本、抽取故事元素或管理角色时使用此技能。
version: 0.1.0
requires:
  env:
    - HUIMENG_API_KEY
---

# 绘梦剧本与主体抽取

从短剧分集生成结构化剧本，自动抽取角色、场景、道具等故事主体。

## 可用脚本

### generate_script.py — 生成剧本
从分集内容生成结构化剧本。

```bash
python3 scripts/generate_script.py <EPISODE_ID>
```

### extract_characters.py — 抽取角色
从分集剧本中自动抽取角色信息。

```bash
python3 scripts/extract_characters.py <EPISODE_ID>
```

### extract_scenes.py — 抽取场景
```bash
python3 scripts/extract_scenes.py <EPISODE_ID>
```

### extract_props.py — 抽取道具
```bash
python3 scripts/extract_props.py <EPISODE_ID>
```

### bootstrap_init.py — 全量初始化抽取
对整个短剧项目进行全量角色/场景/道具初始化抽取。

```bash
python3 scripts/bootstrap_init.py <DRAMA_ID> [--wait]
```

### manage_characters.py — 管理角色库
```bash
python3 scripts/manage_characters.py list [--page 1]
python3 scripts/manage_characters.py get <CHARACTER_ID>
python3 scripts/manage_characters.py create --name "角色名" --appearance "外观描述"
python3 scripts/manage_characters.py four-view <CHARACTER_ID>
```

## 典型工作流

1. 先使用 `huimeng-drama` 的 `import_novel.py` 导入小说
2. `generate_script.py` 生成每集剧本
3. `bootstrap_init.py` 全量抽取角色/场景/道具
4. 使用 `huimeng-storyboard` 生成分镜
