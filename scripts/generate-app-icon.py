#!/usr/bin/env python3
"""The launcher icon uses the committed rasters under assets/images/.

This script checks that assets/images/icon.png exists and does not paint a
3x3 mark over it.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICON = ROOT / "assets" / "images" / "icon.png"


def main() -> None:
    if not ICON.is_file():
        raise SystemExit("assets/images/icon.png is missing")
    print("launcher is the committed GRIDGO RIDER lockup; not regenerating a 3x3")


if __name__ == "__main__":
    main()
