"""카테고리 템플릿으로 새 Markdown 초안을 만든다."""

import argparse
import sys
from pathlib import Path


def draft_filename(value):
    name = value.strip()
    if name.lower().endswith(".md"):
        name = name[:-3].rstrip()
    if name in {"", ".", ".."} or any(char in name for char in ("/", "\\", "\x00")):
        raise argparse.ArgumentTypeError("폴더 경로 없이 초안 파일 이름을 입력하세요.")
    return name + ".md"


def main():
    root = Path(__file__).resolve().parents[1]
    templates = {p.stem: p for p in (root / "templates").glob("*.md") if p.is_file()}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("category", choices=sorted(templates), help="템플릿 카테고리")
    parser.add_argument("filename", type=draft_filename, help="새 초안 이름 (.md 생략 가능)")
    args = parser.parse_args()

    destination = root / "drafts" / args.filename
    try:
        content = templates[args.category].read_text(encoding="utf-8")
        destination.parent.mkdir(exist_ok=True)
        with destination.open("x", encoding="utf-8", newline="\n") as draft:
            draft.write(content)
    except FileExistsError:
        print(f"초안 경로가 이미 존재합니다: {destination}", file=sys.stderr)
        return 1
    except (OSError, UnicodeError) as error:
        print(f"초안을 만들 수 없습니다: {error}", file=sys.stderr)
        return 1

    print(destination.relative_to(root))
    return 0


if __name__ == "__main__":
    sys.exit(main())
