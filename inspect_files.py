"""Ispeziona i file Excel in template/ e scrive un report in docs/.

Uso:
    .venv/bin/python inspect_files.py                 # report di tutti i file
    .venv/bin/python inspect_files.py SHOES.xlsm      # solo un file
    .venv/bin/python inspect_files.py SHOES.xlsm --rows 20 --sheet Template
"""
import argparse
import sys
from pathlib import Path

import openpyxl

ROOT = Path(__file__).parent
TEMPLATE_DIR = ROOT / "template"
DOCS_DIR = ROOT / "docs"


def fmt(v, width=40):
    if v is None:
        return ""
    s = str(v).replace("\n", " ").strip()
    return s if len(s) <= width else s[: width - 1] + "…"


def inspect_sheet(ws, max_rows, max_cols, out):
    out.append(f"\n## Foglio: {ws.title}")
    out.append(f"- dimensioni: {ws.max_row} righe x {ws.max_column} colonne (range {ws.dimensions})")
    if ws.sheet_state != "visible":
        out.append(f"- stato: {ws.sheet_state}")

    ncols = min(ws.max_column, max_cols)
    nrows = min(ws.max_row, max_rows)
    for r in range(1, nrows + 1):
        cells = [fmt(ws.cell(row=r, column=c).value) for c in range(1, ncols + 1)]
        if not any(cells):
            continue
        out.append(f"\n### Riga {r}")
        for c, val in enumerate(cells, start=1):
            if val:
                out.append(f"- {openpyxl.utils.get_column_letter(c)}{r}: {val}")
    if ws.max_column > max_cols:
        out.append(f"\n(… altre {ws.max_column - max_cols} colonne non mostrate)")
    if ws.max_row > max_rows:
        out.append(f"(… altre {ws.max_row - max_rows} righe non mostrate)")


def inspect_file(path: Path, max_rows, max_cols, only_sheet=None):
    out = [f"# {path.name}", f"- dimensione: {path.stat().st_size:,} byte"]
    wb = openpyxl.load_workbook(path, read_only=False, data_only=True, keep_vba=path.suffix == ".xlsm")
    out.append(f"- fogli: {', '.join(wb.sheetnames)}")
    for ws in wb.worksheets:
        if only_sheet and ws.title != only_sheet:
            continue
        inspect_sheet(ws, max_rows, max_cols, out)
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*", help="nomi file in template/ (default: tutti)")
    ap.add_argument("--rows", type=int, default=8, help="righe per foglio da mostrare")
    ap.add_argument("--cols", type=int, default=300, help="colonne max da mostrare")
    ap.add_argument("--sheet", help="solo questo foglio")
    ap.add_argument("--stdout", action="store_true", help="stampa a video invece di scrivere in docs/")
    args = ap.parse_args()

    files = (
        [TEMPLATE_DIR / f for f in args.files]
        if args.files
        else sorted(p for p in TEMPLATE_DIR.iterdir() if p.suffix.lower() in (".xlsx", ".xlsm"))
    )
    DOCS_DIR.mkdir(exist_ok=True)
    for path in files:
        if not path.exists():
            print(f"non trovato: {path}", file=sys.stderr)
            continue
        report = inspect_file(path, args.rows, args.cols, args.sheet)
        if args.stdout:
            print(report)
        else:
            dest = DOCS_DIR / f"inspect_{path.stem}.md"
            dest.write_text(report, encoding="utf-8")
            print(f"scritto {dest.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
