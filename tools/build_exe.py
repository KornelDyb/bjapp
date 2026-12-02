"""Buduje dist/TrenerBlackjacka/ (PyInstaller, onedir). Uruchom: python tools/build_exe.py"""
import os
import sys
from pathlib import Path

import PyInstaller.__main__

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    sep = os.pathsep
    args = [
        str(ROOT / "packaging" / "launcher.py"),
        "--name", "TrenerBlackjacka",
        "--onedir",
        "--windowed",
        "--noconfirm",
        "--clean",
        "--icon", str(ROOT / "assets" / "icon.ico"),
        "--add-data", f"{ROOT / 'ui'}{sep}ui",
        "--add-data", f"{ROOT / 'app' / 'strategy' / 'tables'}{sep}app/strategy/tables",
        "--add-data", f"{ROOT / 'assets' / 'icon.ico'}{sep}assets",
        "--paths", str(ROOT),
        "--distpath", str(ROOT / "dist"),
        "--workpath", str(ROOT / "build"),
        "--specpath", str(ROOT / "build"),
    ]
    if sys.platform == "win32":
        args += ["--version-file", str(ROOT / "build" / "version.txt")]
        write_version_file()
    PyInstaller.__main__.run(args)


def write_version_file() -> None:
    sys.path.insert(0, str(ROOT))
    from app import __version__
    nums = tuple(int(x) for x in __version__.split(".")) + (0,)
    (ROOT / "build").mkdir(exist_ok=True)
    (ROOT / "build" / "version.txt").write_text(f"""VSVersionInfo(
  ffi=FixedFileInfo(filevers={nums}, prodvers={nums}),
  kids=[StringFileInfo([StringTable('041504B0', [
    StringStruct('CompanyName', 'Trener Blackjacka'),
    StringStruct('FileDescription', 'Trener Blackjacka'),
    StringStruct('FileVersion', '{__version__}'),
    StringStruct('ProductName', 'Trener Blackjacka'),
    StringStruct('ProductVersion', '{__version__}'),
    StringStruct('OriginalFilename', 'TrenerBlackjacka.exe')])]),
    VarFileInfo([VarStruct('Translation', [0x0415, 1200])])]
)
""", encoding="utf-8")


if __name__ == "__main__":
    main()
