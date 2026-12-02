#!/usr/bin/env python3
"""Check v1_cells.json against arXiv's source for 2609.31870v1.

The registration (reports/r7-wang-zhang-retest/preregistration.md, section
5.3 and decision D10) fixes this check: the eprint's sha256, main.tex's
sha256, and every printed string transcribed in v1_cells.json occurring on
its recorded main.tex line.  The eprint is not committed and is not written
anywhere by this script.  Run once, outside A0's Steps 0-11:

    python check_v1_cells.py --eprint /path/to/2609.31870v1

Exit status is 1 on any mismatch; nothing is faked or skipped.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_CELLS = HERE / "v1_cells.json"
DEFAULT_OUT = HERE / "v1_cells_check.txt"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def find_main_tex(eprint: bytes) -> bytes:
    """Return main.tex from a gzipped tar, a plain tar, or a gzipped file."""
    try:
        raw = gzip.decompress(eprint)
    except OSError:
        raw = eprint
    try:
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:") as tar:
            for member in tar.getmembers():
                name = member.name.rsplit("/", 1)[-1]
                if name == "main.tex" and member.isfile():
                    handle = tar.extractfile(member)
                    if handle is None:
                        break
                    return handle.read()
    except tarfile.TarError:
        pass
    # A bare gzip of main.tex; the sha256 check decides whether it is right.
    return raw


def iter_printed(cells: dict):
    """Yield (where, line, printed) for every transcribed string."""
    for table_key in ("table4", "table3"):
        for cell in cells[f"{table_key}_cells"]:
            where = cell["cell_id"]
            yield where, cell["line"], cell["printed"]
    for item in cells["text_numbers"]:
        where = f"text/{item['claim']}/{item['printed']}"
        yield where, item["line"], item["printed"]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--eprint", required=True, type=Path,
                        help="arXiv e-print file for 2609.31870v1")
    parser.add_argument("--cells", type=Path, default=DEFAULT_CELLS)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args(argv)

    cells = json.loads(args.cells.read_text(encoding="utf-8"))
    lines_out: list[str] = []
    failures: list[str] = []

    def emit(text: str = "") -> None:
        lines_out.append(text)

    emit("R7 A0 v1-cell transcription check")
    emit(f"arxiv {cells['arxiv']}")
    emit("")

    eprint = args.eprint.read_bytes()
    eprint_hash = sha256_bytes(eprint)
    expected_eprint = cells["eprint_sha256"]
    if eprint_hash == expected_eprint:
        emit(f"eprint sha256 {eprint_hash} OK ({len(eprint)} bytes)")
    else:
        failures.append(f"eprint sha256 {eprint_hash} != {expected_eprint}")
        emit(f"eprint sha256 {eprint_hash} FAIL (expected {expected_eprint})")

    main_bytes = b""
    if eprint_hash == expected_eprint:
        try:
            main_bytes = find_main_tex(eprint)
        except (ValueError, OSError) as exc:
            failures.append(f"extract main.tex: {exc}")
            emit(f"main.tex extraction FAIL: {exc}")
        else:
            main_hash = sha256_bytes(main_bytes)
            expected_main = cells["main_tex_sha256"]
            if main_hash == expected_main:
                emit(f"main.tex sha256 {main_hash} OK ({len(main_bytes)} bytes)")
            else:
                failures.append(f"main.tex sha256 {main_hash} != {expected_main}")
                emit(f"main.tex sha256 {main_hash} FAIL (expected {expected_main})")

    if not failures:
        text = main_bytes.decode("utf-8")
        source_lines = text.splitlines()
        counts = {"table4": [0, 0], "table3": [0, 0], "text": [0, 0]}
        for where, line_no, printed in iter_printed(cells):
            table = where.split("/", 1)[0]
            if table == "text":
                bucket = counts["text"]
            else:
                bucket = counts[table]
            bucket[1] += 1
            line = source_lines[line_no - 1] if 0 < line_no <= len(source_lines) else ""
            if printed in line:
                bucket[0] += 1
            else:
                failures.append(
                    f"{where}: {printed!r} not on main.tex line {line_no}")
        emit(f"table4 cells on their lines: {counts['table4'][0]}/{counts['table4'][1]}")
        emit(f"table3 cells on their lines: {counts['table3'][0]}/{counts['table3'][1]}")
        emit(f"text numbers on their lines: {counts['text'][0]}/{counts['text'][1]}")
        emit(f"table4 cells transcribed: {counts['table4'][1]}")
        emit(f"table3 cells transcribed: {counts['table3'][1]}")

    emit("")
    if failures:
        emit(f"RESULT FAIL ({len(failures)} failure(s))")
        for failure in failures:
            emit(f"  {failure}")
    else:
        emit("RESULT PASS")
    report = "\n".join(lines_out) + "\n"
    args.out.write_text(report, encoding="utf-8")
    sys.stdout.write(report)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
