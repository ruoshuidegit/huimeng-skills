"""评审小说"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, output


def main():
    parser = argparse.ArgumentParser(description="评审小说质量")
    parser.add_argument("project_id", help="小说项目 ID")
    parser.add_argument("--type", choices=["consistency", "six-dimension"],
                        default="consistency", help="评审类型")
    args = parser.parse_args()

    endpoint_map = {
        "consistency": f"/api/v1/open/novel/projects/{args.project_id}/review/consistency",
        "six-dimension": f"/api/v1/open/novel/projects/{args.project_id}/review/six-dimension",
    }
    result = api_request("POST", endpoint_map[args.type])
    output(result)


if __name__ == "__main__":
    main()
