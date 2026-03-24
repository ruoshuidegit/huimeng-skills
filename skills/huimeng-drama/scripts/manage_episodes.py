"""管理短剧分集"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, output


def main():
    parser = argparse.ArgumentParser(description="管理短剧分集")
    subparsers = parser.add_subparsers(dest="action", required=True)

    # 列出分集
    list_p = subparsers.add_parser("list", help="列出项目的所有分集")
    list_p.add_argument("project_id", help="项目 ID")

    # 创建分集
    create_p = subparsers.add_parser("create", help="创建新分集")
    create_p.add_argument("project_id", help="项目 ID")
    create_p.add_argument("--title", required=True, help="分集标题")
    create_p.add_argument("--script", default="", help="剧本内容")
    create_p.add_argument("--description", default="", help="分集描述")

    # 更新分集
    update_p = subparsers.add_parser("update", help="更新分集信息")
    update_p.add_argument("episode_id", help="分集 ID")
    update_p.add_argument("--title", help="新标题")
    update_p.add_argument("--script", help="新剧本内容")
    update_p.add_argument("--description", help="新描述")

    # 删除分集
    delete_p = subparsers.add_parser("delete", help="删除分集")
    delete_p.add_argument("episode_id", help="分集 ID")

    args = parser.parse_args()

    if args.action == "list":
        result = api_request("GET", f"/api/v1/open/drama/projects/{args.project_id}/episodes")
    elif args.action == "create":
        result = api_request("POST", "/api/v1/open/drama/episodes", {
            "drama_project_id": args.project_id,
            "title": args.title,
            "script": args.script,
            "description": args.description,
        })
    elif args.action == "update":
        data = {}
        if args.title:
            data["title"] = args.title
        if args.script:
            data["script"] = args.script
        if args.description:
            data["description"] = args.description
        result = api_request("PATCH", f"/api/v1/open/drama/episodes/{args.episode_id}", data)
    elif args.action == "delete":
        result = api_request("DELETE", f"/api/v1/open/drama/episodes/{args.episode_id}")
    output(result)


if __name__ == "__main__":
    main()
