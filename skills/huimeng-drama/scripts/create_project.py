"""创建短剧项目"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, output


def main():
    parser = argparse.ArgumentParser(description="创建短剧项目")
    parser.add_argument("name", help="项目名称")
    parser.add_argument("--description", default="", help="项目描述")
    args = parser.parse_args()

    result = api_request("POST", "/api/v1/open/drama/projects", {
        "name": args.name,
        "description": args.description,
    })
    output(result)


if __name__ == "__main__":
    main()
