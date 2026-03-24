"""全量初始化抽取"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, poll_task, output


def main():
    parser = argparse.ArgumentParser(description="对短剧项目进行全量角色/场景/道具初始化抽取")
    parser.add_argument("drama_id", help="短剧项目 ID")
    parser.add_argument("--wait", action="store_true", help="等待抽取完成")
    args = parser.parse_args()

    result = api_request("POST", "/api/v1/open/extraction/bootstrap-init/start", {
        "drama_id": args.drama_id,
    })

    if args.wait and "task_id" in result:
        result = poll_task(result["task_id"], interval=5, max_wait=600)

    output(result)


if __name__ == "__main__":
    main()
