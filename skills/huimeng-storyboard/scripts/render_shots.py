"""批量渲染视频"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, output


def main():
    parser = argparse.ArgumentParser(description="批量渲染分镜镜头为视频")
    parser.add_argument("episode_id", nargs="?", help="分集 ID（批量渲染）")
    parser.add_argument("--shot", help="单个镜头 ID")
    parser.add_argument("--batch", action="store_true", help="批量渲染模式")
    args = parser.parse_args()

    if args.shot:
        result = api_request("POST", f"/api/v1/open/storyboard/shots/{args.shot}/generate-video")
    elif args.episode_id:
        result = api_request("POST", "/api/v1/open/storyboard/batch-generate", {
            "episode_id": args.episode_id,
        })
    else:
        print("请提供 episode_id 或 --shot", file=sys.stderr)
        sys.exit(1)
    output(result)


if __name__ == "__main__":
    main()
