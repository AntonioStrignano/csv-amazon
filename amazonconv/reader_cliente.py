"""Lettura del file cliente: riga 1 etichette, riga 2 chiavi tecniche, dati dalla riga 3."""
import csv
import io
import re
import warnings
from dataclasses import dataclass, field

import openpyxl

SHEET_DATI = "Seller Template"
SHEET_CATEGORIE = "Categories"
CHIAVI_MINIME = ("sku", "gtin", "model", "name", "size")
ID_CATEGORIA = re.compile(r"\s*\[\d+\]\s*$")


@dataclass
class FileCliente:
    righe: list            # list[dict] chiave -> valore (solo righe non vuote)
    chiavi: list           # chiavi tecniche nell'ordine del file
    etichette: dict        # chiave -> etichetta italiana
    categorie_sistema: list = field(default_factory=list)   # dal foglio Categories, se presente
    nome_file: str = ""

    def chiavi_mancanti(self, richieste=CHIAVI_MINIME):
        return [k for k in richieste if k not in self.chiavi]


def _pulisci(v):
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).strip()


def _da_matrice(matrice, nome_file) -> FileCliente:
    if len(matrice) < 2:
        raise ValueError("il file deve avere almeno le due righe di intestazione (etichetta, chiave)")
    etichette_riga, chiavi_riga = matrice[0], matrice[1]
    chiavi, etichette = [], {}
    for i, k in enumerate(chiavi_riga):
        k = _pulisci(k)
        if not k:
            continue
        chiavi.append(k)
        etichette[k] = _pulisci(etichette_riga[i]) if i < len(etichette_riga) else k
    idx = {k: i for i, k in enumerate(chiavi_riga) if _pulisci(k)}
    righe = []
    for raw in matrice[2:]:
        riga = {}
        for k, i in idx.items():
            riga[_pulisci(k)] = _pulisci(raw[i]) if i < len(raw) else ""
        if any(riga.values()):
            righe.append(riga)
    return FileCliente(righe=righe, chiavi=chiavi, etichette=etichette, nome_file=nome_file)


def leggi_cliente(sorgente, nome_file: str = "") -> FileCliente:
    """sorgente: path, bytes o file-like. Supporta .xlsx/.xlsm e .csv."""
    if isinstance(sorgente, (bytes, bytearray)):
        dati = bytes(sorgente)
    elif hasattr(sorgente, "read"):
        dati = sorgente.read()
        nome_file = nome_file or getattr(sorgente, "name", "")
    else:
        nome_file = nome_file or str(sorgente)
        with open(sorgente, "rb") as f:
            dati = f.read()

    if nome_file.lower().endswith(".csv") or not dati[:4] == b"PK\x03\x04":
        return _leggi_csv(dati, nome_file)
    return _leggi_xlsx(dati, nome_file)


def _leggi_csv(dati: bytes, nome_file: str) -> FileCliente:
    testo = dati.decode("utf-8-sig", errors="replace")
    try:
        dialect = csv.Sniffer().sniff(testo[:4096], delimiters=";,\t")
    except csv.Error:
        dialect = csv.excel
    matrice = list(csv.reader(io.StringIO(testo), dialect))
    return _da_matrice(matrice, nome_file)


def _leggi_xlsx(dati: bytes, nome_file: str) -> FileCliente:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        wb = openpyxl.load_workbook(io.BytesIO(dati), read_only=True, data_only=True)
    ws = wb[SHEET_DATI] if SHEET_DATI in wb.sheetnames else wb.worksheets[0]
    matrice = [list(r) for r in ws.iter_rows(values_only=True)]
    fc = _da_matrice(matrice, nome_file)
    if SHEET_CATEGORIE in wb.sheetnames:
        for r in wb[SHEET_CATEGORIE].iter_rows(min_row=2, values_only=True):
            if r and r[0]:
                fc.categorie_sistema.append(str(r[0]).strip())
    wb.close()
    return fc


def foglia_categoria(percorso: str) -> str:
    """'ACCESSORI MODA > SCARPE > SCARPE > SNEAKERS [11526]' -> 'SNEAKERS'"""
    if not percorso:
        return ""
    foglia = percorso.split(">")[-1]
    return re.sub(r"\s+", " ", ID_CATEGORIA.sub("", foglia)).strip().upper()


def is_scarpe(percorso: str) -> bool:
    return not percorso or "SCARPE" in percorso.upper()
