#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line describing the entrant's cat to /output/entry.txt.
All paths are resolved relative to this script's location, never cwd.
"""
import os

LINE = "Biscuit, my one-eared ginger tabby, drags the blue bath mat to his food bowl every night at 2 a.m. and sits on it like a king guarding a stolen throne."

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
