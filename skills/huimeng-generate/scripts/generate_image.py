"""生成图片 — 文生图 / 图生图"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, upload_file, output


def main():
    parser = argparse.ArgumentParser(description="绘梦 AI 生成图片")
    parser.add_argument("prompt", help="图片描述提示词")
    parser.add_argument("--mode", default="flux", help="生成模式（默认 flux）")
    parser.add_argument("--width", type=int, default=1024, help="图片宽度")
    parser.add_argument("--height", type=int, default=1024, help="图片高度")
    parser.add_argument("--reference", help="参考图片路径（图生图模式）")
    args = parser.parse_args()

    data = {
        "prompt": args.prompt,
        "mode_id": args.mode,
        "width": args.width,
        "height": args.height,
    }

    # 如果提供了参考图片，先上传获取 URL
    if args.reference:
        if not os.path.exists(args.reference):
            print(f"参考图片不存在: {args.reference}", file=sys.stderr)
            sys.exit(1)
        upload_result = upload_file("/api/v1/open/assets/upload", args.reference)
        data["reference_url"] = upload_result.get("url", "")

    result = api_request("POST", "/api/v1/open/generate/image", data)
    output(result)


if __name__ == "__main__":
    main()
