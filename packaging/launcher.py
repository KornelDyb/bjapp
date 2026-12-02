"""Punkt wejścia exe (PyInstaller nie obsługuje importów względnych w skrypcie startowym)."""
import sys

from app.__main__ import main

if __name__ == "__main__":
    sys.exit(main())
