"""查询任务状态"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, poll_task, output


def main():
    parser = argparse.ArgumentParser(description="查询生成任务状态")
    parser.add_argument("task_id", help="任务 ID")
    parser.add_argument("--wait", action="store_true", help="等待任务完成（轮询模式）")
    parser.add_argument("--interval", type=int, default=3, help="轮询间隔秒数")
    parser.add_argument("--max-wait", type=int, default=600, help="最大等待秒数")
    args = parser.parse_args()

    if args.wait:
        result = poll_task(args.task_id, interval=args.interval, max_wait=args.max_wait)
    else:
        result = api_request("GET", f"/api/v1/open/generate/query/{args.task_id}")
    output(result)


if __name__ == "__main__":
    main()
