"""查询批量渲染进度"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, poll_task, output


def main():
    parser = argparse.ArgumentParser(description="查询批量渲染进度")
    parser.add_argument("batch_id", help="批次 ID")
    parser.add_argument("--wait", action="store_true", help="等待渲染完成")
    parser.add_argument("--interval", type=int, default=5, help="轮询间隔秒数")
    parser.add_argument("--max-wait", type=int, default=1800, help="最大等待秒数")
    args = parser.parse_args()

    if args.wait:
        result = poll_task(args.batch_id, interval=args.interval, max_wait=args.max_wait)
    else:
        result = api_request("GET", f"/api/v1/open/storyboard/batch/{args.batch_id}/progress")
    output(result)


if __name__ == "__main__":
    main()
