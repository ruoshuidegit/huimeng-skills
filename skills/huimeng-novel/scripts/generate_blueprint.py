"""生成小说大纲/世界观"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, output


def main():
    parser = argparse.ArgumentParser(description="生成小说大纲和世界观")
    parser.add_argument("project_id", help="小说项目 ID")
    parser.add_argument("--chapters", type=int, default=10, help="规划章节数")
    args = parser.parse_args()

    result = api_request("POST", f"/api/v1/open/novel/projects/{args.project_id}/blueprint/generate", {
        "target_chapters": args.chapters,
    })
    output(result)


if __name__ == "__main__":
    main()
