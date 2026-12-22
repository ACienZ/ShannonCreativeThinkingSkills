"""检查双语用户文档的导航、章节结构和安装示例。"""

from pathlib import Path
import re
from urllib.parse import unquote

import pytest

ROOT = Path(__file__).resolve().parents[1]
MAIN = "https://github.com/ACienZ/ShannonCreativeThinkingSkills/blob/main/"
GUIDES = ROOT / "docs/user"
PAIRS = [
    (ROOT / "README.md", ROOT / "README.zh-CN.md"),
    (ROOT / "docs/README.md", ROOT / "docs/README.zh-CN.md"),
]
# 已发布的安装包直接链接到 main 上的三个旧地址，保留双语入口。
LEGACY = [GUIDES / name for name in ("getting-started.md", "overview.md", "configuration.md")]
for page in LEGACY:
    PAIRS.append((GUIDES / "en" / page.name, GUIDES / "zh-CN" / page.name))

PAGES = [page for pair in PAIRS for page in pair]
MAINTAINER_PAGES = sorted((ROOT / "docs/team").glob("*.md")) + [ROOT / "tests/README.md"]


def prose(page):
    return re.sub(r"^```.*?^```", "", page.read_text(), flags=re.M | re.S)


def internal_links(page):
    text = prose(page)
    for href in re.findall(r"\]\(([^)]+)\)", text):
        path, _, anchor = unquote(href).partition("#")
        # 安装包附带两版首页，指南链接指向 GitHub 上的 main。
        if path.startswith(MAIN):
            target = ROOT / path.removeprefix(MAIN)
        elif "://" in path:
            continue
        else:
            target = page.parent / path if path else page
        yield target.resolve(), anchor


def test_guide_pairs():
    guides = {p for p in PAGES if GUIDES in p.parents}
    assert set(GUIDES.rglob("*.md")) == guides.union(LEGACY)


@pytest.mark.parametrize("page", LEGACY)
def test_published_guide_links(page):
    targets = {target for target, anchor in internal_links(page) if not anchor}
    assert targets == {GUIDES / lang / page.name for lang in ("en", "zh-CN")}


@pytest.mark.parametrize("english,chinese", PAIRS)
def test_navigation(english, chinese):
    for page, translation in ((english, chinese), (chinese, english)):
        switch, *links = internal_links(page)
        assert switch == (translation, ""), page
        targets = {target for target, _ in links}
        same_language = {en if page == english else zh for en, zh in PAIRS}
        assert targets.intersection(PAGES) <= same_language, page
        if page.name.startswith("README"):
            # 首页和文档目录都应直接链接到当前语言的三篇指南。
            assert {p for p in same_language if GUIDES in p.parents} <= targets, page


def heading_levels(page):
    levels = [len(h) for h in re.findall(r"^(#+) ", prose(page), re.M)]
    assert levels[0] == 1 and levels.count(1) == 1, page
    assert all(b <= a + 1 for a, b in zip(levels, levels[1:])), page
    return levels


@pytest.mark.parametrize("english,chinese", PAIRS)
def test_matching_examples_and_sections(english, chinese):
    assert heading_levels(english) == heading_levels(chinese)
    for pattern in (r"^```sh\n(.*?)^```", r"`(npx skills [^`]+|-[a-z](?: [^`\n]+)?)`"):
        assert re.findall(pattern, english.read_text(), re.M | re.S) == re.findall(
            pattern, chinese.read_text(), re.M | re.S
        )


@pytest.mark.parametrize("page", PAGES + LEGACY + MAINTAINER_PAGES)
def test_internal_links(page):
    for target, anchor in internal_links(page):
        assert target.is_relative_to(ROOT) and target.exists(), (page, target)
        if anchor:
            # 当前文档使用不重复的 Markdown 标题，标点删除，空格转为连字符。
            headings = re.findall(r"^#+ (.+)$", prose(target), re.M)
            slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
            assert anchor in slugs, (page, target, anchor)


def test_prompt_matches_installer():
    prompt = (ROOT / "installer/trigger.md").read_text().split()
    for page in PAGES:
        if page.parent == ROOT or page.name == "getting-started.md":
            blocks = re.findall(r"^```text\n(.*?)^```", page.read_text(), re.M | re.S)
            assert [block.split() for block in blocks].count(prompt) == 1, page
