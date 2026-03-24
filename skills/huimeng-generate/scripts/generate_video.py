"""生成视频 — 文生视频 / 图生视频"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, upload_file, output


def main():
    parser = argparse.ArgumentParser(description="绘梦 AI 生成视频")
    parser.add_argument("prompt", help="视频描述提示词")
    parser.add_argument("--mode", default="seedance", help="生成模式（默认 seedance）")
    parser.add_argument("--reference", help="参考图片路径（图生视频模式）")
    parser.add_argument("--duration", type=int, default=5, help="视频时长秒数")
    args = parser.parse_args()

    data = {
        "prompt": args.prompt,
        "mode_id": args.mode,
        "duration": args.duration,
    }

    if args.reference:
        if not os.path.exists(args.reference):
            print(f"参考图片不存在: {args.reference}", file=sys.stderr)
            sys.exit(1)
        upload_result = upload_file("/api/v1/open/assets/upload", args.reference)
        data["reference_url"] = upload_result.get("url", "")

    result = api_request("POST", "/api/v1/open/generate/video", data)
    output(result)


if __name__ == "__main__":
    main()
