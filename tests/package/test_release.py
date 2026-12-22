"""损坏下载、夹带额外文件和指错版本的标签都必须停止交付。"""

import io
from pathlib import Path
import tarfile
from zipfile import ZipFile

import pytest

from scripts import release


def test_tag_requires_the_recorded_release(monkeypatch):
    version = release.check_version(None)
    read = release.read_json

    def use_manifest(manifest):
        monkeypatch.setattr(
            release, "read_json",
            lambda path: manifest if path == release.MANIFEST else read(path),
        )

    use_manifest({})
    with pytest.raises(ValueError, match="版本清单"):
        release.check_version(f"v{version}")
    use_manifest({".": version})
    assert release.check_version(f"v{version}") == version
    with pytest.raises(ValueError, match="标签"):
        release.check_version("v99.999.999")


def test_release_paths_and_installation_guides():
    workflow = (release.ROOT / ".github/workflows/release.yml").read_text()
    assert f"config-file: {release.CONFIG}" in workflow
    assert f"manifest-file: {release.MANIFEST}" in workflow
    config = release.read_json(release.CONFIG)["packages"]["."]
    assert config["changelog-path"] == ".github/CHANGELOG.md"
    assert (release.ROOT / config["changelog-path"]).is_file()
    assert set(config["extra-files"]) == {
        "README.md", "docs/README.zh-CN.md", "docs/user/getting-started.md",
    }


def test_outdated_chinese_example_fails_release_check(tmp_path, monkeypatch):
    version = release.check_version(None)
    guide = "docs/README.zh-CN.md"
    for name in ("package.json", "package-lock.json", release.CONFIG, release.MANIFEST,
                 "README.md", guide, "docs/user/getting-started.md"):
        target = tmp_path / name
        target.parent.mkdir(exist_ok=True, parents=True)
        text = (release.ROOT / name).read_text()
        target.write_text(text.replace(f"-{version}.tgz", "-0.0.0.tgz") if name == guide else text)
    monkeypatch.setattr(release, "ROOT", tmp_path)
    with pytest.raises(ValueError, match="README.zh-CN.md"):
        release.check_version(f"v{version}")


def mock_tarball(target: Path, extra=False):
    # 只测验收程序。CI 另用真实 npm pack 和 npx 核对同一份内容。
    with tarfile.open(target, "w:gz") as archive:
        for path in release.package_files():
            archive.add(path, arcname="package/" + path.relative_to(release.ROOT).as_posix())
        if extra:
            item = tarfile.TarInfo("package/tests/behavior/runs/notes.txt")
            item.size = 1
            archive.addfile(item, io.BytesIO(b"x"))


@pytest.mark.parametrize("damage", ["bad-download", "extra-tar", "extra-zip", "missing-file"])
def test_reject_invalid_downloads(tmp_path, monkeypatch, damage):
    folder = tmp_path / "delivery"
    installer = folder / "test.tgz"
    standalone = folder / "test.zip"
    monkeypatch.setattr(release.subprocess, "run", lambda *args, **kwargs: mock_tarball(installer))
    release.build(folder, installer, standalone)
    release.verify(folder, installer, standalone)

    if damage == "bad-download":
        standalone.write_bytes(b"partial download")
    elif damage == "extra-tar":
        mock_tarball(installer, extra=True)
    elif damage == "extra-zip":
        with ZipFile(standalone, "a") as archive:
            archive.writestr("shannon-thinking/tests/notes.txt", "unexpected")
    else:
        installer.unlink()

    if damage.startswith("extra"):
        # 即使摘要按错误清单重新生成，验收也应发现额外文件。
        (folder / "SHA256SUMS").write_text(release.checksums([installer, standalone]))
    with pytest.raises(ValueError, match="校验失败|npm 包|ZIP|附件"):
        release.verify(folder, installer, standalone)
