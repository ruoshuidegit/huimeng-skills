"""导出小说"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, output


def main():
    parser = argparse.ArgumentParser(description="导出小说内容")
    parser.add_argument("project_id", help="小说项目 ID")
    parser.add_argument("--format", choices=["txt", "json"], default="txt", help="导出格式")
    parser.add_argument("--output", help="输出文件路径")
    args = parser.parse_args()

    # 获取小说项目详情（含所有章节）
    result = api_request("GET", f"/api/v1/open/novel/projects/{args.project_id}/workspace")

    if args.output:
        if args.format == "txt":
            # 拼接所有章节内容
            chapters = result.get("chapters", [])
            content_parts = []
            for ch in chapters:
                title = ch.get("title", f"第{ch.get('number', '?')}章")
                content_parts.append(f"# {title}\n\n{ch.get('content', '')}\n")
            text = "\n\n".join(content_parts)
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(text)
            output({"exported": args.output, "chapters": len(chapters)})
        else:
            import json
            with open(args.output, "w", encoding="utf-8") as f:
                json.dump(result, f, ensure_ascii=False, indent=2)
            output({"exported": args.output, "format": "json"})
    else:
        output(result)


if __name__ == "__main__":
    main()
