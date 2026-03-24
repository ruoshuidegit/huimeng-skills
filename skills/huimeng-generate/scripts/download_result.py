"""下载生成结果"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, download_file, output


def main():
    parser = argparse.ArgumentParser(description="下载生成结果到本地")
    parser.add_argument("task_id", help="任务 ID")
    parser.add_argument("--output-dir", default="./huimeng_results", help="输出目录")
    parser.add_argument("--prefix", default="", help="文件名前缀")
    args = parser.parse_args()

    # 先查询任务获取结果 URL
    result = api_request("GET", f"/api/v1/open/generate/query/{args.task_id}")
    status = result.get("status", "unknown")

    if status not in ("completed", "success", "done"):
        print(f"任务尚未完成，当前状态: {status}", file=sys.stderr)
        sys.exit(1)

    # 提取结果 URL 列表
    urls = []
    if "result_url" in result:
        urls = [result["result_url"]] if isinstance(result["result_url"], str) else result["result_url"]
    elif "results" in result:
        urls = [r.get("url", "") for r in result["results"] if r.get("url")]

    if not urls:
        print("未找到可下载的结果", file=sys.stderr)
        sys.exit(1)

    os.makedirs(args.output_dir, exist_ok=True)
    downloaded = []
    for i, url in enumerate(urls):
        ext = os.path.splitext(url.split("?")[0])[1] or ".png"
        filename = f"{args.prefix}{i + 1:02d}{ext}" if args.prefix else f"{i + 1:02d}{ext}"
        filepath = os.path.join(args.output_dir, filename)
        download_file(url, filepath)
        downloaded.append(filepath)

    output({
        "output_dir": os.path.abspath(args.output_dir),
        "downloaded": downloaded,
        "total": len(downloaded),
    })


if __name__ == "__main__":
    main()
