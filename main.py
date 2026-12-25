#!/usr/bin/env python3
"""Toaster excuse entrypoint for make.fun bounty."""
import os
import sys

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
ENTRY_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# One-line first-person excuse from a guilty toaster for burning breakfast
# Concrete detail: the crumb tray the toaster resents; owner habit: walking away
ENTRY = (
    "Setting 6 was supposed to toast, not cremate—I blame the crumb tray "
    "you never empty and your habit of walking away while I scream for mercy."
)

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
