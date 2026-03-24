"""管理分镜镜头"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, output


def main():
    parser = argparse.ArgumentParser(description="管理分镜镜头")
    subparsers = parser.add_subparsers(dest="action", required=True)

    # 列出镜头
    list_p = subparsers.add_parser("list", help="列出分集的所有镜头")
    list_p.add_argument("episode_id", help="分集 ID")

    # 获取镜头详情
    get_p = subparsers.add_parser("get", help="获取镜头详情")
    get_p.add_argument("shot_id", help="镜头 ID")

    # 更新镜头
    update_p = subparsers.add_parser("update", help="更新镜头")
    update_p.add_argument("shot_id", help="镜头 ID")
    update_p.add_argument("--prompt", help="新提示词")
    update_p.add_argument("--action", dest="shot_action", help="动作描述")
    update_p.add_argument("--dialogue", help="对白")

    # 删除镜头
    delete_p = subparsers.add_parser("delete", help="删除镜头")
    delete_p.add_argument("shot_id", help="镜头 ID")

    args = parser.parse_args()

    if args.action == "list":
        result = api_request("GET", f"/api/v1/open/storyboard/episodes/{args.episode_id}/sections")
    elif args.action == "get":
        result = api_request("GET", f"/api/v1/open/storyboard/shots/{args.shot_id}")
    elif args.action == "update":
        data = {}
        if args.prompt:
            data["seedance_prompt"] = args.prompt
        if args.shot_action:
            data["action"] = args.shot_action
        if args.dialogue:
            data["dialogue"] = args.dialogue
        result = api_request("PATCH", f"/api/v1/open/storyboard/shots/{args.shot_id}", data)
    elif args.action == "delete":
        result = api_request("DELETE", f"/api/v1/open/storyboard/shots/{args.shot_id}")
    output(result)


if __name__ == "__main__":
    main()
