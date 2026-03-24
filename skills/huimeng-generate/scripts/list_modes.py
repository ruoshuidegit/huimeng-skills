"""列出可用生成模式"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, output


def main():
    parser = argparse.ArgumentParser(description="列出可用的图片/视频生成模式")
    parser.add_argument("--type", choices=["image", "video"], help="筛选类型")
    args = parser.parse_args()

    params = {}
    if args.type:
        params["type"] = args.type

    result = api_request("GET", "/api/v1/open/generate/modes", params=params)
    output(result)


if __name__ == "__main__":
    main()
