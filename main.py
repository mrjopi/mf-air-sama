#!/usr/bin/env python3
"""Entry for make.fun: Apakah semua air sama? (one line, Indonesian)."""
import os

ENTRY = "Tidak. 97% air di bumi asin, air hujan tawar, air matamu asin — tapi cuma keluar pas tagihan datang."

def main():
    # Self-check gate: satu baris sesuai competition.yaml — UTF-8, tidak
    # kosong, 1-140 karakter, lalu baca ulang dan verifikasi isinya sama.
    assert ENTRY and ENTRY == ENTRY.strip() and "\n" not in ENTRY, "entry must be a single non-empty line"
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    ENTRY.encode("utf-8")
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        path = out
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"

if __name__ == "__main__":
    main()
