#!/usr/bin/env python3
"""Stage 2 placeholder: train the shared multilingual tokenizer."""

from __future__ import annotations

import argparse


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train shared tokenizer.")
    parser.add_argument("--corpus", required=True, help="Training corpus path.")
    return parser.parse_args()


def main() -> int:
    parse_args()
    print("TODO: implement tokenizer training.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())