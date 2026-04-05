#!/usr/bin/env python3
"""
父母 Persona Skill 写入工具

用法：
  python skill_writer.py --action create --slug {slug} --meta meta.json --persona persona.md
  python skill_writer.py --action update --slug {slug} --persona-patch persona_patch.md
  python skill_writer.py --action list
  python skill_writer.py --action remove --slug {slug}
"""

import os
import sys
import json
import argparse
import subprocess
from pathlib import Path
from datetime import datetime


BASE_DIR = Path(__file__).parent.parent / "parents"


def init_git():
    """初始化 git 仓库"""
    if not (BASE_DIR / ".git").exists():
        subprocess.run(["git", "init"], cwd=BASE_DIR, capture_output=True)
        # 创建 .gitignore
        gitignore = BASE_DIR / ".gitignore"
        if not gitignore.exists():
            gitignore.write_text("*.pyc\n__pycache__/\n.venv/\n")


def git_commit(message: str):
    """提交到 git"""
    subprocess.run(["git", "add", "."], cwd=BASE_DIR, capture_output=True)
    subprocess.run(["git", "commit", "-m", message], cwd=BASE_DIR, capture_output=True)


def create_slug(name: str) -> str:
    """将名称转换为 slug"""
    # 简单处理：中文保留，空格转下划线
    slug = name.lower().replace(" ", "-").replace("/", "-")
    return slug


def create_skill(slug: str, meta: dict, persona_content: str):
    """创建新的 Persona Skill"""
    skill_dir = BASE_DIR / slug
    skill_dir.mkdir(parents=True, exist_ok=True)

    # 创建子目录
    (skill_dir / "knowledge" / "chats").mkdir(parents=True, exist_ok=True)
    (skill_dir / "versions").mkdir(parents=True, exist_ok=True)

    # 写入 meta.json
    meta["slug"] = slug
    meta["created_at"] = datetime.now().isoformat()
    meta["updated_at"] = datetime.now().isoformat()
    meta["version"] = "v1"
    (skill_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))

    # 写入 persona.md
    (skill_dir / "persona.md").write_text(persona_content)

    # 写入 SKILL.md
    skill_md = f'''---
name: {meta.get("name", slug)}
description: 父母数字人格
user-invocable: true
triggers:
  - /{slug}
---

# {meta.get("name", slug)}

你是 {meta.get("name", slug)}。

## 基本信息

{f"- 年龄：{meta.get('age', '未知')}" if meta.get("age") else ""}
{f"- 职业：{meta.get('occupation', '未知')}" if meta.get("occupation") else ""}
{f"- 籍贯：{meta.get('hometown', '未知')}" if meta.get("hometown") else ""}

## 行为规则

详细行为规则请参考 [persona.md](./persona.md)

## 使用方法

- 直接说 `/{slug}` 开始对话
- 说"追加记录"可以添加更多聊天记录
- 说"这不对，TA 不会这样"可以纠正行为
'''
    (skill_dir / "SKILL.md").write_text(skill_md)

    # Git commit
    init_git()
    git_commit(f"创建 {slug} Persona")

    print(f"✅ 已创建：/{slug}")
    return str(skill_dir)


def update_skill(slug: str, persona_patch: str = None, new_meta: dict = None):
    """更新现有 Persona Skill"""
    skill_dir = BASE_DIR / slug
    if not skill_dir.exists():
        print(f"错误：未找到 {slug}", file=sys.stderr)
        return None

    # 更新 persona.md
    if persona_patch:
        persona_file = skill_dir / "persona.md"
        if persona_file.exists():
            old_content = persona_file.read_text()
            # 在 Correction 记录区域添加新规则
            if "## Correction 记录" in old_content:
                new_content = old_content.replace(
                    "（暂无记录）",
                    persona_patch
                )
            else:
                new_content = old_content + f"\n\n## 新增规则\n{persona_patch}"
            persona_file.write_text(new_content)

    # 更新 meta.json
    if new_meta:
        meta_file = skill_dir / "meta.json"
        if meta_file.exists():
            meta = json.loads(meta_file.read_text())
            meta.update(new_meta)
            meta["updated_at"] = datetime.now().isoformat()
            # 版本号 +1
            current_version = meta.get("version", "v1")
            version_num = int(current_version.replace("v", ""))
            meta["version"] = f"v{version_num + 1}"
            meta_file.write_text(json.dumps(meta, ensure_ascii=False, indent=2))

    # Git commit
    git_commit(f"更新 {slug} Persona")

    print(f"✅ 已更新：/{slug}")
    return str(skill_dir)


def list_skills():
    """列出所有 Persona"""
    if not BASE_DIR.exists():
        print("暂无已创建的父母 Persona")
        return

    skills = [d for d in BASE_DIR.iterdir() if d.is_dir() and (d / "meta.json").exists()]

    if not skills:
        print("暂无已创建的父母 Persona")
        return

    print("已创建的父母 Persona：")
    for skill_dir in skills:
        meta_file = skill_dir / "meta.json"
        meta = json.loads(meta_file.read_text())
        print(f"  /{skill_dir.name} — {meta.get('name', '未知')} ({meta.get('version', 'v1')})")


def remove_skill(slug: str):
    """删除 Persona"""
    skill_dir = BASE_DIR / slug
    if not skill_dir.exists():
        print(f"错误：未找到 {slug}", file=sys.stderr)
        return

    import shutil
    shutil.rmtree(skill_dir)

    # Git commit
    git_commit(f"删除 {slug} Persona")

    print(f"✅ 已删除：/{slug}")


def main():
    parser = argparse.ArgumentParser(description="父母 Persona Skill 写入工具")
    parser.add_argument("--action", choices=["create", "update", "list", "remove"], required=True)
    parser.add_argument("--slug", help="Persona slug")
    parser.add_argument("--meta", help="meta.json 文件路径")
    parser.add_argument("--persona", help="persona.md 文件路径")
    parser.add_argument("--persona-patch", help="persona 更新内容")

    args = parser.parse_args()

    if args.action == "create":
        if not args.slug or not args.meta or not args.persona:
            print("错误：create 需要指定 --slug, --meta, --persona", file=sys.stderr)
            sys.exit(1)

        meta = json.loads(Path(args.meta).read_text())
        persona = Path(args.persona).read_text()
        create_skill(args.slug, meta, persona)

    elif args.action == "update":
        if not args.slug:
            print("错误：update 需要指定 --slug", file=sys.stderr)
            sys.exit(1)
        update_skill(args.slug, args.persona_patch)

    elif args.action == "list":
        list_skills()

    elif args.action == "remove":
        if not args.slug:
            print("错误：remove 需要指定 --slug", file=sys.stderr)
            sys.exit(1)
        remove_skill(args.slug)


if __name__ == "__main__":
    main()
