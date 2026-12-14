#!/usr/bin/env python3
"""두 URL 내용 유사도 비교 — 두 페이지의 내용이 얼마나 비슷한지 점수로 비교합니다. 도용·중복 콘텐츠 점검에 씁니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
