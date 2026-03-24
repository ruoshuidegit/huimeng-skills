"""导入小说到短剧"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, upload_file, output


def main():
    parser = argparse.ArgumentParser(description="将小说导入为短剧")
    parser.add_argument("project_id", help="短剧项目 ID")
    parser.add_argument("--file", help="小说文件路径（.txt）")
    parser.add_argument("--text", help="小说正文内容")
    parser.add_argument("--target-episodes", type=int, default=5, help="目标集数")
    args = parser.parse_args()

    if not args.file and not args.text:
        print("请通过 --file 或 --text 提供小说内容", file=sys.stderr)
        sys.exit(1)

    # 读取小说内容
    if args.file:
        if not os.path.exists(args.file):
            print(f"文件不存在: {args.file}", file=sys.stderr)
            sys.exit(1)
        with open(args.file, "r", encoding="utf-8") as f:
            novel_text = f.read()
    else:
        novel_text = args.text

    result = api_request("POST", f"/api/v1/open/drama/projects/{args.project_id}/import-novel", {
        "content": novel_text,
        "target_episodes": args.target_episodes,
    })
    output(result)


if __name__ == "__main__":
    main()
