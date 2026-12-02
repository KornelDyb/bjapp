# Trener Blackjacka

Lokalna aplikacja desktopowa (Windows) do nauki strategii podstawowej i liczenia kart Hi-Lo. Python + pywebview, offline.
Plan: [PLAN.md](PLAN.md) · Feature'y: [FEATURES.md](FEATURES.md) · Stan: [PROGRESS.md](PROGRESS.md)

## Instalacja (Windows) — najprościej

1. Wejdź w [Releases](https://github.com/KornelDyb/bjapp/releases) i pobierz **`TrenerBlackjacka-Setup-<wersja>.exe`**.
2. Uruchom instalator → **Dalej → Zainstaluj**. Nie trzeba uprawnień administratora. Program trafia do `%LOCALAPPDATA%\Programs\TrenerBlackjacka`, a ikona pojawia się na pulpicie i w menu Start.
3. **SmartScreen** („System Windows ochronił ten komputer”): instalator nie jest podpisany certyfikatem, więc kliknij **Więcej informacji → Uruchom mimo to**.
4. Aplikacja korzysta z **Microsoft Edge WebView2**, który jest wbudowany w Windows 10/11. Gdyby go brakowało, program pokaże komunikat; WebView2 Runtime pobierzesz ze strony Microsoft.

**Aktualizacja:** uruchom nowszy instalator na starej wersji. Twoje statystyki i ustawienia (`%APPDATA%\TrenerBlackjack`) zostają.
**Odinstalowanie:** Ustawienia → Aplikacje → Trener Blackjacka → Odinstaluj.
**Bez instalacji:** pobierz `TrenerBlackjacka-<wersja>-portable.zip`, rozpakuj i uruchom `TrenerBlackjacka.exe`.

Każdy push na `main` buduje instalator w GitHub Actions (zakładka *Actions*, artefakt do pobrania). Tag `v*` publikuje Release.

## Budowanie exe lokalnie (Windows)
```
pip install pyinstaller pillow
python tools/build_exe.py                 # → dist\TrenerBlackjacka\TrenerBlackjacka.exe
dist\TrenerBlackjacka\TrenerBlackjacka.exe --selftest
"%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" /DMyAppVersion=0.5.0 packaging\installer.iss
```
Ikona: `python tools/make_icon.py` (generuje `assets/icon.ico`).

## Start ze źródeł (Windows)
```
py -3.12 -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python -m app
```
Dane: `%APPDATA%\TrenerBlackjack\data.db`, log: `app.log` w tym samym folderze.

## Testy
```
python -m pytest
```
Testy e2e UI wymagają `playwright` (`python -m playwright install chromium`); bez niego są pomijane.

## Podgląd UI w przeglądarce (bez okna)
```
python tools/dev_server.py
```
→ http://localhost:8765 — to samo UI, z prawdziwym Pythonowym API.
