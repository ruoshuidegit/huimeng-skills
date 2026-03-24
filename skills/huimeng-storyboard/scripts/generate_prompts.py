"""生成提示词"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, output


def main():
    parser = argparse.ArgumentParser(description="为分镜镜头生成 AI 提示词")
    parser.add_argument("shot_id", nargs="?", help="镜头 ID")
    parser.add_argument("--episode", help="分集 ID（批量模式）")
    parser.add_argument("--all", action="store_true", help="为分集下所有镜头生成提示词")
    args = parser.parse_args()

    if args.episode and args.all:
        result = api_request("POST", f"/api/v1/open/storyboard/episodes/{args.episode}/generate-all-prompts")
    elif args.shot_id:
        result = api_request("POST", f"/api/v1/open/storyboard/shots/{args.shot_id}/generate-prompts")
    else:
        print("请提供 shot_id 或使用 --episode + --all 批量模式", file=sys.stderr)
        sys.exit(1)
    output(result)


if __name__ == "__main__":
    main()
