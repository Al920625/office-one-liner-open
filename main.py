#!/usr/bin/env python3
"""Entri make.fun: The Office One-Liner Open.

Program menulis satu joke pendek tentang kantor ke /output/entry.txt.
Gate panjang tidak tertulis di ringkasan bounty; dijaga <=160 karakter
(batas paling ketat yang pernah terverifikasi di bounty sejenis).
"""

from pathlib import Path

LINE = "Our meeting could have been an email, so I sent the email to the meeting and now neither of them replies."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
