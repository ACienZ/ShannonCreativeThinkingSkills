"""检查 Skill 独立复制后能否访问随附资料。"""

import re
import shutil
from pathlib import Path
from urllib.parse import urlsplit


def test_standalone_copy(tmp_path: Path):
    source = Path(__file__).resolve().parents[2] / "skills" / "shannon-thinking"
    package = shutil.copytree(
        source, tmp_path / source.name, ignore=shutil.ignore_patterns(".DS_Store")
    )
    entry = package / "SKILL.md"
    assert entry.is_file()

    # 从入口实际遍历可达文件。复制后不能引用仓库里才有的文件或遗留孤立资料。
    pending = [entry.resolve()]
    visited = set()
    while pending:
        page = pending.pop()
        if page in visited:
            continue
        visited.add(page)
        # 演讲原稿是二进制附件，只有 Markdown 文档需要继续解析链接。
        if page.suffix != ".md":
            continue
        for href in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
            url = urlsplit(href)
            if url.scheme == "https":
                continue
            target = (page.parent / url.path).resolve()
            assert target.is_relative_to(package.resolve()) and target.is_file(), href
            pending.append(target)
    assert visited == {path.resolve() for path in package.rglob("*") if path.is_file()}
    # 即使从入口误链到一份开发资料，也不能悄悄把它一起交给用户。
    assert {path.relative_to(package.resolve()).as_posix() for path in visited} == {
        "SKILL.md",
        "references/methods.md",
        "references/cases.md",
        "references/claude-shannon-creative-thinking-1952.pdf",
    }
