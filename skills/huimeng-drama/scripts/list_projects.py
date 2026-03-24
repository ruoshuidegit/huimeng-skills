"""列出短剧项目"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, output


def main():
    parser = argparse.ArgumentParser(description="列出短剧项目")
    parser.add_argument("--page", type=int, default=1, help="页码")
    parser.add_argument("--page-size", type=int, default=20, help="每页数量")
    args = parser.parse_args()

    result = api_request("GET", "/api/v1/open/drama/projects", params={
        "page": args.page,
        "page_size": args.page_size,
    })
    output(result)


if __name__ == "__main__":
    main()
