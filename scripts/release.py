"""生成和复核发行附件。只调用 npm、npx 和 Python 标准库。"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tarfile
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
NAME = "shannon-thinking"
SKILL = ROOT / "skills" / NAME
CONFIG = ".github/release-please-config.json"
MANIFEST = ".github/.release-please-manifest.json"


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def check_version(tag):
    """首版之前清单是空的。正式交付时必须能从版本 PR 的清单找到这个版本。"""
    package = read_json("package.json")
    version = package["version"]
    lock = read_json("package-lock.json")
    manifest = read_json(MANIFEST)
    config = read_json(CONFIG)["packages"]["."]
    initial = config["initial-version"]
    if (package["name"] != NAME or lock["version"] != version
            or lock["packages"][""]["version"] != version):
        raise ValueError("package.json 与锁文件不一致")
    if manifest != {".": version} and not (not tag and manifest == {} and version == initial):
        raise ValueError("版本清单与安装包不一致")
    if tag and tag != f"v{version}":
        raise ValueError(f"标签 {tag} 与安装包 {version} 不一致")
    for file in config["extra-files"]:
        text = (ROOT / file).read_text(encoding="utf-8")
        example = text.partition("<!-- x-release-please-start-version -->")[2]
        command, end, _ = example.partition("<!-- x-release-please-end -->")
        if not end or f"{NAME}-{version}.tgz" not in command:
            raise ValueError(f"{file} 的安装命令没有使用当前版本")
    return version


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def checksums(paths):
    return "".join(f"{digest(path)}  {path.name}\n" for path in paths)


def package_files():
    # npm 自带 README 与 package.json，其余文件以 package.json 的白名单为准。
    paths = {ROOT / "README.md", ROOT / "package.json"}
    for pattern in read_json("package.json")["files"]:
        paths.update(ROOT.glob(pattern))
    return sorted(paths)


def build(folder, installer, standalone):
    folder.mkdir(parents=True)
    subprocess.run(
        ["npm", "pack", "--silent", "--ignore-scripts", "--pack-destination", str(folder)],
        check=True, cwd=ROOT,
    )
    # 统一文件时间与权限。同一份内容重复打包时不受工作目录时间戳影响。
    with ZipFile(standalone, "x") as archive:
        for path in package_files():
            if path.is_relative_to(SKILL):
                info = ZipInfo(path.relative_to(SKILL.parent).as_posix())
                info.external_attr = 0o100644 << 16
                archive.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED)
    (folder / "SHA256SUMS").write_text(checksums([installer, standalone]), encoding="ascii")


def verify(folder, installer, standalone):
    """不解压到磁盘，按标签检出的文件逐个核对字节和路径。"""
    expected = {installer.name, standalone.name, "SHA256SUMS"}
    if {path.name for path in folder.iterdir()} != expected:
        raise ValueError("发行附件的名字或数量不对")
    if (folder / "SHA256SUMS").read_bytes() != checksums([installer, standalone]).encode():
        raise ValueError("下载文件的 SHA-256 校验失败")

    files = package_files()
    npm_files = {"package/" + path.relative_to(ROOT).as_posix(): path for path in files}
    with tarfile.open(installer, "r:gz") as archive:
        if sorted(archive.getnames()) != sorted(npm_files):
            raise ValueError("npm 包多了文件或缺少文件")
        for item in archive:
            if not item.isfile() or archive.extractfile(item).read() != npm_files[item.name].read_bytes():
                raise ValueError(f"npm 包内文件不匹配 {item.name}")

    skill_files = {
        path.relative_to(SKILL.parent).as_posix(): path for path in files if path.is_relative_to(SKILL)
    }
    with ZipFile(standalone) as archive:
        if len(skill_files) != 4 or sorted(archive.namelist()) != sorted(skill_files):
            raise ValueError("ZIP 应当只包含 shannon-thinking 目录下的四个文件")
        for item in archive.infolist():
            if ((item.external_attr >> 16) != 0o100644
                    or archive.read(item) != skill_files[item.filename].read_bytes()):
                raise ValueError(f"ZIP 内文件不匹配 {item.filename}")


def try_install(package):
    """照用户文档直接运行压缩包。只在临时项目和临时 HOME 操作。"""
    with TemporaryDirectory() as tmp:
        home, project = Path(tmp) / "home", Path(tmp) / "project"
        home.mkdir()
        project.mkdir()
        env = dict(os.environ, HOME=str(home), npm_config_ignore_scripts="true",
                   npm_config_audit="false", npm_config_fund="false")
        for key in ("CODEX_HOME", "CLAUDE_CONFIG_DIR", "GH_TOKEN", "GITHUB_TOKEN", "NODE_AUTH_TOKEN"):
            env.pop(key, None)
        command = ["npx", "--yes", f"--package={package}", NAME]
        subprocess.run([*command, "install", "--trigger", "--yes"], check=True, cwd=project, env=env)
        record = json.loads((project / ".shannon-thinking/install.json").read_text())
        if record["version"] != read_json("package.json")["version"]:
            raise ValueError("实际装入的版本不匹配")
        codex = project / ".agents" / "skills" / NAME
        claude = project / ".claude" / "skills" / NAME
        if not claude.is_symlink() or claude.resolve() != codex.resolve():
            raise ValueError("两个客户端没有共享同一份 Skill")
        for path in package_files():
            if (path.is_relative_to(SKILL)
                    and (claude / path.relative_to(SKILL)).read_bytes() != path.read_bytes()):
                raise ValueError(f"安装内容不匹配 {path.name}")
        if (ROOT / "installer/trigger.md").read_text().strip() not in (project / "AGENTS.md").read_text():
            raise ValueError("触发句没有写入项目")
        subprocess.run([*command, "uninstall", "--yes"], check=True, cwd=project, env=env)
        personal = (".agents", ".claude", ".codex", ".shannon-thinking")
        if any(project.iterdir()) or any((home / name).exists() for name in personal):
            raise ValueError("卸载后项目仍有文件，或安装意外影响了个人目录")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["build", "check"])
    parser.add_argument("directory", type=Path)
    parser.add_argument("--tag", help="在正式发版时核对 v 开头的标签和版本清单")
    parser.add_argument("--install", action="store_true", help="用 npx 在临时目录试装和卸载")
    args = parser.parse_args()
    version = check_version(args.tag)
    folder = args.directory.resolve()
    installer = folder / f"{NAME}-{version}.tgz"
    standalone = folder / f"{NAME}-{version}.zip"
    if args.action == "build":
        build(folder, installer, standalone)
    verify(folder, installer, standalone)
    if args.install:
        try_install(installer)
    print(f"已核对 {version} 的三个附件  {folder}")


if __name__ == "__main__":
    main()
