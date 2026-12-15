"""Scrittura output: copia di SHOES.xlsm con il foglio Modello compilato, oppure txt tab-delimitato."""
import io
import warnings

import openpyxl

from .template import TemplateAmazon, SHEET_MODELLO, PRIMA_RIGA_DATI


def _celle(riga: dict, t: TemplateAmazon) -> dict:
    out = {}
    for k, v in riga.items():
        if k.startswith("_") or v in (None, ""):
            continue
        c = t.campo(k)
        if c:
            out[c.col] = str(v)
    return out


def scrivi_xlsm(righe: list, t: TemplateAmazon) -> bytes:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        wb = openpyxl.load_workbook(t.path, keep_vba=True)
    ws = wb[SHEET_MODELLO]
    if ws.max_row >= PRIMA_RIGA_DATI:
        ws.delete_rows(PRIMA_RIGA_DATI, ws.max_row - PRIMA_RIGA_DATI + 1)
    for i, riga in enumerate(righe):
        r = PRIMA_RIGA_DATI + i
        for col, v in _celle(riga, t).items():
            ws.cell(row=r, column=col, value=v)
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def scrivi_txt(righe: list, t: TemplateAmazon) -> bytes:
    n = t.n_colonne
    out = []
    for testa in t.righe_testa:
        out.append([("" if v is None else str(v)) for v in testa] + [""] * (n - len(testa)))
    for riga in righe:
        celle = _celle(riga, t)
        out.append([celle.get(c, "") for c in range(1, n + 1)])
    testo = "\n".join("\t".join(x.replace("\t", " ").replace("\n", " ") for x in r) for r in out)
    return testo.encode("utf-8")
