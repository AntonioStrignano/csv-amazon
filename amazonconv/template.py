"""Lettura del template Amazon (SHOES.xlsm): colonne del foglio Modello, obbligatorietà, valori validi."""
import re
import warnings
from dataclasses import dataclass, field
from pathlib import Path

import openpyxl

BRACKETS = re.compile(r"\[[^\]]*\]")
SUFFISSO_LABEL = re.compile(r"\s*-\s*\[.*\]\s*$")

SHEET_MODELLO = "Modello"
SHEET_DEFINIZIONI = "Definizioni dati"
SHEET_VALIDI = "Valori validi"
RIGA_GRUPPO, RIGA_ETICHETTA, RIGA_CAMPO, RIGA_ESEMPIO, PRIMA_RIGA_DATI = 3, 4, 5, 6, 8

# campi la cui lista in "Valori validi" non è una vera lista chiusa
NON_VALIDARE = {"purchasable_offer#1.our_price#1.schedule#1.value_with_tax"}


def short_name(nome: str) -> str:
    return BRACKETS.sub("", nome)


@dataclass
class Campo:
    col: int
    nome: str
    short: str
    etichetta: str
    gruppo: str
    obbligatorio: str = ""
    validi: list = field(default_factory=list)

    @property
    def is_obbligatorio(self) -> bool:
        return self.obbligatorio == "Obbligatorio"

    @property
    def lista_chiusa(self) -> bool:
        return bool(self.validi) and self.short not in NON_VALIDARE


class TemplateAmazon:
    def __init__(self, path: Path):
        self.path = Path(path)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            wb = openpyxl.load_workbook(self.path, read_only=True, data_only=True)
        definizioni = self._leggi_definizioni(wb[SHEET_DEFINIZIONI])
        validi = self._leggi_validi(wb[SHEET_VALIDI])
        self.campi: list[Campo] = []
        self.by_nome: dict[str, Campo] = {}
        self.by_short: dict[str, Campo] = {}
        self.righe_testa: list[list] = []
        self._leggi_modello(wb[SHEET_MODELLO], definizioni, validi)
        wb.close()

    # ---- parsing
    @staticmethod
    def _leggi_definizioni(ws) -> dict:
        out = {}
        for row in ws.iter_rows(min_row=3, values_only=True):
            nome = row[1] if len(row) > 1 else None
            if nome:
                out[str(nome).strip()] = str(row[5] or "").strip() if len(row) > 5 else ""
        return out

    @staticmethod
    def _leggi_validi(ws) -> dict:
        out = {}
        for row in ws.iter_rows(min_row=1, values_only=True):
            testa = row[1] if len(row) > 1 else None
            if not testa:
                continue
            label = SUFFISSO_LABEL.sub("", str(testa)).strip()
            vals = [str(v).strip() for v in row[2:] if v not in (None, "")]
            if vals:
                out[label] = vals
        return out

    def _leggi_modello(self, ws, definizioni, validi):
        righe = {}
        for i, row in enumerate(ws.iter_rows(min_row=1, max_row=PRIMA_RIGA_DATI - 1, values_only=True), start=1):
            righe[i] = list(row)
        self.righe_testa = [righe.get(i, []) for i in range(1, PRIMA_RIGA_DATI)]
        gruppi, etichette, nomi = righe[RIGA_GRUPPO], righe[RIGA_ETICHETTA], righe[RIGA_CAMPO]
        gruppo = ""
        conteggio_short = {}
        for idx, nome in enumerate(nomi):
            if idx < len(gruppi) and gruppi[idx]:
                gruppo = str(gruppi[idx]).strip()
            if not nome:
                continue
            nome = str(nome).strip()
            etichetta = str(etichette[idx] or "").strip() if idx < len(etichette) else ""
            c = Campo(
                col=idx + 1, nome=nome, short=short_name(nome), etichetta=etichetta, gruppo=gruppo,
                obbligatorio=definizioni.get(nome, ""), validi=validi.get(etichetta, []),
            )
            self.campi.append(c)
            self.by_nome[nome] = c
            conteggio_short[c.short] = conteggio_short.get(c.short, 0) + 1
        for c in self.campi:
            if conteggio_short[c.short] == 1:
                self.by_short[c.short] = c

    # ---- API
    def applica_valori_amazon(self, override: dict) -> None:
        """Sostituisce le liste del template con quelle verificate dal report Amazon."""
        for chiave, vals in (override or {}).items():
            c = self.campo(chiave)
            if c and vals:
                c.validi = [str(v) for v in vals]

    def campo(self, chiave: str):
        return self.by_short.get(chiave) or self.by_nome.get(chiave)

    def ha(self, chiave: str) -> bool:
        return self.campo(chiave) is not None

    def validi(self, chiave: str) -> list:
        c = self.campo(chiave)
        return c.validi if c else []

    @property
    def n_colonne(self) -> int:
        return max(c.col for c in self.campi)

    @property
    def obbligatori(self) -> list:
        return [c for c in self.campi if c.is_obbligatorio]
