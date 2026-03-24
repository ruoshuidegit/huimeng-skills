"""生成小说章节"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, output


def main():
    parser = argparse.ArgumentParser(description="生成小说章节内容")
    parser.add_argument("project_id", help="小说项目 ID")
    parser.add_argument("--chapter", type=int, help="指定章节编号")
    parser.add_argument("--all", action="store_true", help="批量生成所有章节")
    args = parser.parse_args()

    if args.all:
        result = api_request("POST", f"/api/v1/open/novel/projects/{args.project_id}/chapters/generate", {
            "batch": True,
        })
    elif args.chapter:
        result = api_request("POST", f"/api/v1/open/novel/projects/{args.project_id}/chapters/generate", {
            "chapter_number": args.chapter,
        })
    else:
        print("请指定 --chapter 或 --all", file=sys.stderr)
        sys.exit(1)
    output(result)


if __name__ == "__main__":
    main()
