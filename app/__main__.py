"""Start: python -m app  (lub TrenerBlackjacka.exe). Flaga --selftest: sprawdza pakiet bez okna."""
import logging
import os
import sys
import tempfile

from . import __version__
from .paths import TABLES_DIR, UI_DIR, db_path, log_path

log = logging.getLogger("trener_bj")


def selftest() -> int:
    """Smoke test spakowanej aplikacji: zasoby, tabele strategii, jedna runda. Nie dotyka prawdziwych danych."""
    from .api import Api, setup_logging
    from .storage.db import Database

    old = os.environ.get("TRENER_BJ_DATA_DIR")
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["TRENER_BJ_DATA_DIR"] = tmp
        db = None
        try:
            assert (UI_DIR / "index.html").exists(), f"brak UI: {UI_DIR}"
            assert len(list(TABLES_DIR.glob("*.json"))) == 6, f"brak tabel: {TABLES_DIR}"
            db = Database(db_path())
            api = Api(db)
            assert api.ping()["ok"]
            assert api.get_strategy()["ok"]
            res = api.table_new_round(10)
            assert res["ok"], res
            while res["state"]["phase"] == "player":
                res = api.table_act("S")
                assert res["ok"], res
        except Exception as e:  # noqa: BLE001
            print(f"SELFTEST FAILED: {e!r}")
            return 1
        finally:
            for h in list(log.handlers):  # zwolnij app.log w katalogu tymczasowym (Windows)
                h.close()
                log.removeHandler(h)
            if db is not None:
                db.close()
            if old is None:
                os.environ.pop("TRENER_BJ_DATA_DIR", None)
            else:
                os.environ["TRENER_BJ_DATA_DIR"] = old
    print(f"SELFTEST OK v{__version__}")
    return 0


def start_window() -> None:
    import webview

    from .api import Api
    from .storage.db import Database

    api = Api(Database(db_path()))
    webview.create_window(
        "Trener Blackjacka",
        str(UI_DIR / "index.html"),
        js_api=api,
        width=1280,
        height=800,
        min_size=(1100, 720),
        background_color="#0B0E1F",
    )
    webview.start()


def show_error(msg: str) -> None:
    if sys.platform == "win32":
        import ctypes
        ctypes.windll.user32.MessageBoxW(None, msg, "Trener Blackjacka", 0x10)
    else:
        print(msg, file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if "--selftest" in argv:
        return selftest()
    try:
        start_window()
        return 0
    except Exception:  # noqa: BLE001
        from .api import setup_logging
        setup_logging()
        log.exception("Błąd startu aplikacji")
        show_error(
            "Nie udało się uruchomić Trenera Blackjacka.\n\n"
            "Jeśli brakuje Microsoft Edge WebView2, zainstaluj go ze strony Microsoft.\n"
            f"Szczegóły błędu zapisano w pliku app.log:\n{log_path()}"
        )
        return 1


if __name__ == "__main__":
    sys.exit(main())
