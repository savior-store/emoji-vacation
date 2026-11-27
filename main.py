#!/usr/bin/env python3
import os

EMOJI = "🏝️"
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EMOJI)
    print(f"Emoji written: {EMOJI}")

if __name__ == "__main__":
    main()
