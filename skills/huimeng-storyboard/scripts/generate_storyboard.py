"""生成分镜"""
import argparse
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
from _common import api_request, output


def main():
    parser = argparse.ArgumentParser(description="从分集剧本生成分镜")
    parser.add_argument("episode_id", help="分集 ID")
    args = parser.parse_args()

    result = api_request("POST", f"/api/v1/open/drama/episodes/{args.episode_id}/generate-storyboards")
    output(result)


if __name__ == "__main__":
    main()
