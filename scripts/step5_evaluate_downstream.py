#!/usr/bin/env python3
"""Stage 5 placeholder: run downstream evaluation."""

from __future__ import annotations

import argparse


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Evaluate trained models.")
    parser.add_argument("--checkpoint", required=True, help="Model checkpoint.")
    return parser.parse_args()


def main() -> int:
    parse_args()
    print("TODO: implement downstream evaluation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())