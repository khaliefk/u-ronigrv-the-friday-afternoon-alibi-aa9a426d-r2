#!/usr/bin/env python3
"""The Friday Afternoon Alibi — writes one fresh alibi line to /output/entry.txt."""
import os

ALIBI = "I deleted your biggest client folder to free up space, my cleanup log calls it a success, and the undo button is on holiday until Monday."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ALIBI)

if __name__ == "__main__":
    main()
