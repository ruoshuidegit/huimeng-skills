"""管理角色库"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, output


def main():
    parser = argparse.ArgumentParser(description="管理角色库")
    subparsers = parser.add_subparsers(dest="action", required=True)

    # 列出角色
    list_p = subparsers.add_parser("list", help="列出角色")
    list_p.add_argument("--page", type=int, default=1, help="页码")
    list_p.add_argument("--page-size", type=int, default=20, help="每页数量")

    # 获取角色详情
    get_p = subparsers.add_parser("get", help="获取角色详情")
    get_p.add_argument("character_id", help="角色 ID")

    # 创建角色
    create_p = subparsers.add_parser("create", help="创建角色")
    create_p.add_argument("--name", required=True, help="角色名称")
    create_p.add_argument("--appearance", default="", help="外观描述")

    # 生成四视图
    four_p = subparsers.add_parser("four-view", help="生成角色四视图")
    four_p.add_argument("character_id", help="角色 ID")

    args = parser.parse_args()

    if args.action == "list":
        result = api_request("GET", "/api/v1/open/characters/", params={
            "page": args.page,
            "page_size": args.page_size,
        })
    elif args.action == "get":
        result = api_request("GET", f"/api/v1/open/characters/{args.character_id}")
    elif args.action == "create":
        result = api_request("POST", "/api/v1/open/characters/", {
            "name": args.name,
            "appearance": args.appearance,
        })
    elif args.action == "four-view":
        result = api_request("POST", f"/api/v1/open/characters/{args.character_id}/four-view")
    output(result)


if __name__ == "__main__":
    main()
