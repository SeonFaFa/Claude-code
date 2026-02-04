#!/usr/bin/env python3
"""
투자 파일 시스템 인덱스 자동 업데이트 스크립트
Claude Code Hook (PostToolUse)에서 자동 실행됩니다.
"""

import os
import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent
INDEX_FILE = BASE_DIR / "INDEX.md"

SCAN_DIRS = [
    "telegram-channels",
    "investment-files",
    "daily-notes",
]

IGNORE_FILES = {".gitkeep", ".DS_Store", "Thumbs.db"}


def scan_directory(base: Path, rel_dir: str) -> list[dict]:
    """디렉토리 스캔하여 파일 목록 반환"""
    target = base / rel_dir
    files = []
    if not target.exists():
        return files

    for path in sorted(target.rglob("*")):
        if path.is_file() and path.name not in IGNORE_FILES:
            stat = path.stat()
            files.append({
                "path": str(path.relative_to(base)),
                "size": stat.st_size,
                "modified": datetime.datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M"),
            })
    return files


def generate_index(base: Path) -> str:
    """INDEX.md 내용 생성"""
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    lines = [
        f"# 파일 인덱스",
        f"",
        f"> 자동 생성 | 마지막 업데이트: {now}",
        f"",
    ]

    total_count = 0
    for dir_name in SCAN_DIRS:
        files = scan_directory(base, dir_name)
        total_count += len(files)

        lines.append(f"## {dir_name}/ ({len(files)}개 파일)")
        lines.append("")

        if files:
            lines.append("| 파일 | 크기 | 수정일 |")
            lines.append("|------|------|--------|")
            for f in files:
                size_str = format_size(f["size"])
                lines.append(f"| `{f['path']}` | {size_str} | {f['modified']} |")
        else:
            lines.append("_(파일 없음)_")

        lines.append("")

    lines.insert(3, f"> 총 {total_count}개 파일")

    return "\n".join(lines)


def format_size(size_bytes: int) -> str:
    """파일 크기를 읽기 쉬운 형식으로 변환"""
    if size_bytes < 1024:
        return f"{size_bytes}B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f}KB"
    else:
        return f"{size_bytes / (1024 * 1024):.1f}MB"


if __name__ == "__main__":
    index_content = generate_index(BASE_DIR)
    INDEX_FILE.write_text(index_content, encoding="utf-8")
    print(f"INDEX.md updated ({INDEX_FILE})")
