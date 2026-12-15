"""Analisi mirata dei due file per preparare il mapping cliente -> Amazon.

Produce:
  docs/amazon_campi.md   campi del foglio "Modello" di SHOES.xlsm arricchiti con
                         Definizioni dati (obbligatorio, descrizione) e Valori validi
  docs/cliente_campi.md  colonne del file cliente con riempimento, valori distinti,
                         e valori ammessi dal foglio "Values"

Uso:
    .venv/bin/python analyze_fields.py
"""
import re
from collections import Counter
from pathlib import Path

import openpyxl
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).parent
TEMPLATE_DIR = ROOT / "template"
DOCS_DIR = ROOT / "docs"

AMAZON_FILE = TEMPLATE_DIR / "SHOES.xlsm"
CLIENT_FILE = next(p for p in TEMPLATE_DIR.glob("*.xlsx"))


def s(v, width=None):
    if v is None:
        return ""
    t = str(v).replace("\n", " ").replace("|", "/").strip()
    if width and len(t) > width:
        t = t[: width - 1] + "…"
    return t


def md_table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


# ---------------------------------------------------------------- Amazon
def analyze_amazon():
    wb = openpyxl.load_workbook(AMAZON_FILE, data_only=True, keep_vba=True)

    # Definizioni dati: nome campo -> (etichetta, descrizione, esempio, obbligatorio)
    defs = {}
    ws = wb["Definizioni dati"]
    for r in range(3, ws.max_row + 1):
        name = ws.cell(r, 2).value
        if name:
            defs[str(name).strip()] = {
                "label": s(ws.cell(r, 3).value),
                "desc": s(ws.cell(r, 4).value),
                "example": s(ws.cell(r, 5).value),
                "required": s(ws.cell(r, 6).value),
            }

    # Valori validi: etichetta -> lista valori
    valid = {}
    ws = wb["Valori validi"]
    for r in range(1, ws.max_row + 1):
        head = ws.cell(r, 2).value
        if not head:
            continue
        label = re.sub(r"\s*-\s*\[.*\]\s*$", "", str(head)).strip()
        vals = [s(ws.cell(r, c).value) for c in range(3, ws.max_column + 1)]
        vals = [v for v in vals if v]
        if vals:
            valid[label] = vals

    # Modello: riga 3 gruppo, 4 etichetta, 5 nome campo, 6 esempio, 8 precompilato
    ws = wb["Modello"]
    rows = []
    group = ""
    required_count = 0
    for c in range(1, ws.max_column + 1):
        if ws.cell(3, c).value:
            group = s(ws.cell(3, c).value)
        label = s(ws.cell(4, c).value)
        field = s(ws.cell(5, c).value)
        if not field:
            continue
        d = defs.get(field, {})
        req = d.get("required", "")
        if req.lower().startswith("obblig"):
            required_count += 1
        vv = valid.get(label, [])
        vv_txt = f"({len(vv)}) " + "; ".join(vv[:8]) + ("; …" if len(vv) > 8 else "") if vv else ""
        rows.append(
            [
                get_column_letter(c),
                group,
                label,
                f"`{field}`",
                req,
                s(ws.cell(6, c).value, 40),
                s(ws.cell(8, c).value, 40),
                s(vv_txt, 160),
            ]
        )

    out = [
        f"# Campi Amazon — {AMAZON_FILE.name} (foglio Modello)",
        "",
        f"- colonne totali: {len(rows)}",
        f"- obbligatori (da Definizioni dati): {required_count}",
        f"- campi con Definizioni dati non presenti nel Modello: "
        f"{len(set(defs) - {r[3].strip('`') for r in rows})}",
        "",
        "Colonne: Col = lettera nel foglio Modello; Precompilato = riga 8 (valori già inseriti da Amazon/cliente).",
        "",
        md_table(
            ["Col", "Gruppo", "Etichetta", "Campo", "Obbl.", "Esempio", "Precompilato", "Valori validi"],
            rows,
        ),
        "",
        "## Descrizioni (Definizioni dati) dei soli campi obbligatori",
        "",
    ]
    for r in rows:
        if r[4].lower().startswith("obblig"):
            d = defs[r[3].strip("`")]
            out.append(f"### {r[0]} — {r[2]} ({r[3]})")
            out.append(d["desc"])
            out.append("")

    (DOCS_DIR / "amazon_campi.md").write_text("\n".join(out), encoding="utf-8")
    print("scritto docs/amazon_campi.md")


# ---------------------------------------------------------------- Cliente
def analyze_client():
    wb = openpyxl.load_workbook(CLIENT_FILE, data_only=True)

    # Values: chiave -> valori ammessi
    allowed = {}
    ws = wb["Values"]
    for c in range(1, ws.max_column + 1):
        key = ws.cell(1, c).value
        if not key:
            continue
        vals = [s(ws.cell(r, c).value) for r in range(2, ws.max_row + 1)]
        allowed[str(key).strip()] = [v for v in vals if v]

    ws = wb["Seller Template"]
    first_data, last_data = 3, ws.max_row
    n_rows = last_data - first_data + 1
    rows = []
    for c in range(1, ws.max_column + 1):
        label = s(ws.cell(1, c).value)
        key = s(ws.cell(2, c).value)
        if not key:
            continue
        values = [ws.cell(r, c).value for r in range(first_data, last_data + 1)]
        filled = [s(v) for v in values if v not in (None, "")]
        cnt = Counter(filled)
        distinct = len(cnt)
        if distinct <= 12:
            sample = "; ".join(f"{v} ×{n}" for v, n in cnt.most_common())
        else:
            sample = "; ".join(v for v, _ in cnt.most_common(3))
        av = allowed.get(key, [])
        av_txt = f"({len(av)}) " + "; ".join(av[:8]) + ("; …" if len(av) > 8 else "") if av else ""
        rows.append(
            [
                get_column_letter(c),
                label,
                f"`{key}`",
                f"{len(filled)}/{n_rows}",
                distinct,
                s(sample, 120),
                s(av_txt, 120),
            ]
        )

    # Riepilogo: categorie, modelli, brand
    def col_values(key):
        for c in range(1, ws.max_column + 1):
            if s(ws.cell(2, c).value) == key:
                return Counter(s(ws.cell(r, c).value) for r in range(first_data, last_data + 1))
        return Counter()

    cats = col_values("category")
    models = col_values("model")
    brands = col_values("brand")

    out = [
        f"# Colonne cliente — {CLIENT_FILE.name} (foglio Seller Template)",
        "",
        f"- righe prodotto (varianti): {n_rows}",
        f"- colonne: {len(rows)}",
        f"- colonne valorizzate almeno una volta: {sum(1 for r in rows if not r[3].startswith('0/'))}",
        f"- modelli distinti (`model`): {len(models)}",
        f"- brand: {', '.join(f'{b} ×{n}' for b, n in brands.most_common())}",
        "",
        "## Categorie presenti",
        "",
        md_table(["Categoria", "Righe"], [[k, v] for k, v in cats.most_common()]),
        "",
        "## Colonne",
        "",
        "Valorizzate = celle non vuote / righe prodotto. Se i valori distinti sono ≤12 vengono elencati tutti con conteggio.",
        "",
        md_table(
            ["Col", "Etichetta", "Chiave", "Valorizzate", "Distinti", "Valori / esempi", "Ammessi (foglio Values)"],
            rows,
        ),
    ]
    (DOCS_DIR / "cliente_campi.md").write_text("\n".join(out), encoding="utf-8")
    print("scritto docs/cliente_campi.md")


if __name__ == "__main__":
    DOCS_DIR.mkdir(exist_ok=True)
    analyze_amazon()
    analyze_client()
