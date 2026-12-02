# PROGRESS

- **Bieżący:** BJ-09 Paczka .exe + instalator — zbudowane (152 testy zielone, exe + selftest sprawdzone na Linuksie); instalator buduje GitHub Actions na Windows → test instalacji na PC.
- **Ostatnia sesja (10.11.2026, chmura):** F-00, BJ-01, BJ-02, BJ-03 ✅; BJ-05 zbudowany (ukryty licznik, pytanie co 3 rozdania, przełącznik, ekran Liczenie, stały pasek akcji). Screenshoty docs/bj05-*.png.
- **Do sprawdzenia na PC:** instalator z Releases/Actions → ikona na pulpicie → okno startuje, w stopce „Połączono · v0.5.0”; potem liczenie (BJ-05).
- **Dalej:** BJ-04 Ściąga strategii (tabela z podświetloną bieżącą sytuacją; wygląd jak docs/bj02-strategia.png), potem BJ-06 podpowiedź stawki z true count.
- **Otwarte pytania:** brak (mapa błędów od 1. błędu, solver potwierdzony — 02.12).
- **Tabele strategii:** po zmianie solvera przelicz `python tools/build_strategy.py` (~7 min na 4 rdzeniach).
- **Repo:** https://github.com/KornelDyb/bjapp (publiczne), gałąź `main`.
- **Uruchomienie:** `python -m app` · testy: `python -m pytest` (w chmurze: `PW_CHROMIUM_PATH=/opt/pw-browsers/chromium`) · podgląd: `python tools/dev_server.py`.
