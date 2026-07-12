#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
big-feet environment checker.
Verifies all dependencies and CloakBrowser accessibility.
"""

import os
import sys
from pathlib import Path


def check_package(name, min_version=None):
    """Check if a pip package is installed."""
    try:
        import importlib.metadata as ilm
        dist = ilm.distribution(name)
        ver = dist.version
        if min_version:
            from packaging.version import parse as vparse
            ok = vparse(ver) >= vparse(min_version)
        else:
            ok = True
        return ok, ver
    except Exception:
        return False, None


def check_cloak_browser(paths):
    """Check if CloakBrowser binary exists at any given path."""
    for p in paths:
        resolved = Path(p).expanduser().resolve()
        if resolved.exists() and resolved.is_file():
            return True, str(resolved)
    return False, None


def main():
    print("=" * 50)
    print("  big-feet (\u5927\u811a) \u2014 Environment Check")
    print("=" * 50)

    exit_code = 0

    # --- Python ---
    print(f"\n[Python] {sys.version.split()[0]}")

    # --- DrissionPage ---
    ok, ver = check_package("DrissionPage", "4.0")
    if ok:
        print(f"[OK] DrissionPage  {ver}")
    else:
        print("[FAIL] DrissionPage  NOT FOUND (pip install DrissionPage)")
        exit_code = 1

    # --- Scrapy ---
    ok, ver = check_package("Scrapy", "2.5")
    if ok:
        print(f"[OK] Scrapy        {ver}")
    else:
        print("[FAIL] Scrapy        NOT FOUND (pip install Scrapy)")
        exit_code = 1

    # --- openpyxl ---
    ok, ver = check_package("openpyxl")
    if ok:
        print(f"[OK] openpyxl      {ver}")
    else:
        print("[WARN] openpyxl      NOT FOUND (Excel export won't work)")

    # --- CloakBrowser ---
    print("\n[CloakBrowser]")
    search_paths = [
        r"C:\CloakBrowser\CloakBrowser.exe",
        r"C:\Program Files\CloakBrowser\CloakBrowser.exe",
        str(Path.home() / "CloakBrowser" / "CloakBrowser.exe"),
        str(Path.home() / "AppData/Local/CloakBrowser/CloakBrowser.exe"),
    ]
    env_path = os.environ.get("CLOAK_BROWSER_PATH", "")
    if env_path:
        search_paths.insert(0, env_path)

    found, resolved = check_cloak_browser(search_paths)
    if found:
        print(f"[OK] Found at: {resolved}")
    else:
        print("[WARN] NOT FOUND \u2014 DrissionPage will fall back to system Chrome")
        print("    Searched:")
        for p in search_paths:
            print(f"      {p}")
        print("    Set env CLOAK_BROWSER_PATH or install from:")
        print("    https://github.com/CloakHQ/CloakBrowser/releases")

    # --- Summary ---
    print("\n" + "-" * 50)
    if exit_code == 0:
        print("  All clear \u2014 big-feet is ready to crawl!")
    else:
        print("  Please install missing dependencies above.")
    print("-" * 50)

    return exit_code


if __name__ == "__main__":
    sys.exit(main())