#!/usr/bin/env python3
"""Stage 4 placeholder: train the multilingual LM."""

from __future__ import annotations

import argparse


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train multilingual LM.")
    parser.add_argument("--config", required=True, help="Training config path.")
    return parser.parse_args()


def main() -> int:
    parse_args()
    print("TODO: implement LM training.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())