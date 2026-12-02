"""BJ-09: zasoby po spakowaniu, selftest, ikona, instalator."""
import sys
from pathlib import Path

from app import __main__ as main_mod
from app import paths

ROOT = Path(__file__).resolve().parents[1]


def test_resource_root_in_source():
    assert (paths.UI_DIR / "index.html").exists()
    assert (paths.TABLES_DIR / "enhc-s17.json").exists()


def test_resource_root_when_frozen(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "_MEIPASS", str(tmp_path), raising=False)
    assert paths.resource_root() == tmp_path


def test_selftest_passes_and_does_not_touch_real_data(data_dir, capsys):
    assert main_mod.selftest() == 0
    assert "SELFTEST OK" in capsys.readouterr().out
    assert not (data_dir / "data.db").exists()  # selftest używa katalogu tymczasowego


def test_main_selftest_flag_exits_zero(monkeypatch):
    called = []
    monkeypatch.setattr(main_mod, "selftest", lambda: called.append(1) or 0)
    assert main_mod.main(["--selftest"]) == 0 and called


def test_startup_error_is_logged_and_shown(data_dir, monkeypatch):
    shown = []
    monkeypatch.setattr(main_mod, "start_window", lambda: (_ for _ in ()).throw(RuntimeError("brak WebView2")))
    monkeypatch.setattr(main_mod, "show_error", lambda msg: shown.append(msg))
    assert main_mod.main([]) == 1
    assert shown and "app.log" in shown[0]
    assert "brak WebView2" in (data_dir / "app.log").read_text(encoding="utf-8")


def test_icon_exists_with_sizes():
    from PIL import Image
    ico = Image.open(ROOT / "assets" / "icon.ico")
    sizes = set(ico.info.get("sizes", []))
    assert {(16, 16), (32, 32), (48, 48), (256, 256)} <= sizes


def test_installer_script_basics():
    iss = (ROOT / "packaging" / "installer.iss").read_text(encoding="utf-8")
    assert "PrivilegesRequired=lowest" in iss
    assert "{autodesktop}" in iss and "{autoprograms}" in iss
    assert "postinstall" in iss
    assert "AppId={{" in iss


def test_workflow_builds_tests_and_releases():
    wf = (ROOT / ".github" / "workflows" / "windows.yml").read_text(encoding="utf-8")
    for needle in ("windows-latest", "pytest", "--selftest", "ISCC", "upload-artifact", "tags:"):
        assert needle in wf, needle
