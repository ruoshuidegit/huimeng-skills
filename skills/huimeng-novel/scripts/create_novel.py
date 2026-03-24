"""创建小说项目"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, output


def main():
    parser = argparse.ArgumentParser(description="创建小说项目")
    parser.add_argument("title", nargs="?", help="小说标题")
    parser.add_argument("--genre", default="", help="小说类型")
    parser.add_argument("--concept", default="", help="故事构思")
    parser.add_argument("--import-file", help="导入已有小说文件")
    args = parser.parse_args()

    if args.import_file:
        if not os.path.exists(args.import_file):
            print(f"文件不存在: {args.import_file}", file=sys.stderr)
            sys.exit(1)
        with open(args.import_file, "r", encoding="utf-8") as f:
            content = f.read()
        result = api_request("POST", "/api/v1/open/novel/projects/import", {
            "content": content,
            "title": args.title or os.path.splitext(os.path.basename(args.import_file))[0],
        })
    else:
        if not args.title:
            print("请提供小说标题或 --import-file", file=sys.stderr)
            sys.exit(1)
        result = api_request("POST", "/api/v1/open/novel/projects", {
            "title": args.title,
            "genre": args.genre,
            "concept": args.concept,
        })
    output(result)


if __name__ == "__main__":
    main()
