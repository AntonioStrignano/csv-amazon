TIPO_RESPONSABILE_EBAY = "EUResponsiblePerson"
"""Preparazione dei CSV eBay a partire dalle righe del file cliente."""
import csv
import io
import json
import re
from collections import Counter, OrderedDict
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import urlparse

from amazonconv.reader_cliente import FileCliente, foglia_categoria


TEMPLATE_DIR = Path(__file__).resolve().parent / "template" / "ebay"
SCHEMA_TEMPLATE = Path(__file__).resolve().parent / "config" / "ebay_templates.json"
MODELLI = {
    1: "eBay-category-listing-template-dic-18-2026-12-6-50.csv",
    2: "eBay-category-listing-template-dic-18-2026-12-7-45.csv",
    3: "eBay-category-listing-template-dic-18-2026-12-8-17.csv",
}
# (ID, descrizione, modello)
CATEGORIE = (
    ("11632", "Donna - Pantofole", 1),
    ("62107", "Donna - Sandali", 1),
    ("45333", "Donna - Scarpe basse", 1),
    ("55793", "Donna - Scarpe col tacco", 1),
    ("53548", "Donna - Scarpe comfort", 1),
    ("95672", "Donna - Scarpe da ginnastica", 2),
    ("53557", "Donna - Stivali", 2),
    ("15709", "Uomo - Scarpe da ginnastica", 2),
    ("11498", "Uomo - Stivali", 2),
    ("24087", "Uomo - Scarpe casual", 2),
    ("11505", "Uomo - Pantofole", 3),
    ("11504", "Uomo - Sandali e scarpe da mare", 3),
    ("53120", "Uomo - Scarpe classiche", 3),
)
CATEGORIE_PER_ID = {c[0]: c for c in CATEGORIE}
SUGGERIMENTI = {
    ("SNEAKERS", "Donna"): "95672",
    ("SNEAKERS", "Uomo"): "15709",
    ("STIVALETTI", "Donna"): "53557",
    ("STIVALETTI", "Uomo"): "11498",
}
CHIAVI_RICHIESTE = (
    "sku", "gtin", "model", "name", "category", "morphogender",
    "size", "color", "brand", "composition", "stock", "selling_price", "image_url_1",
)
COLONNE_EBAY = {
    "CustomLabel", "*Category", "*Title", "Relationship", "RelationshipDetails",
    "*ConditionID", "*C:Marca", "*C:Reparto", "*C:Materiale tomaia", "*C:Stile",
    "*C:Tipo", "*C:Colore", "*C:Numero di scarpa EU", "C:Modello", "PicURL",
    "C:Paese di origine",
    "*Description", "*Format", "*Duration", "*StartPrice", "*Quantity", "*Location",
    "*DispatchTimeMax", "ShippingProfileName", "ReturnProfileName", "PaymentProfileName",
}
DATI_PRODUTTORE = {
    "Manufacturer Name": "Nome",
    "Manufacturer AddressLine1": "Indirizzo",
    "Manufacturer City": "Città",
    "Manufacturer PostalCode": "CAP",
    "Manufacturer Country": "Paese",
    "Manufacturer Email": "Email",
}
DATI_RESPONSABILE = {
    "Responsible Person 1": "Nome",
    "Responsible Person 1 Type": "Tipo soggetto",
    "Responsible Person 1 AddressLine1": "Indirizzo",
    "Responsible Person 1 City": "Città",
    "Responsible Person 1 PostalCode": "CAP",
    "Responsible Person 1 StateOrProvince": "Provincia",
    "Responsible Person 1 Country": "Paese",
    "Responsible Person 1 Phone": "Telefono",
    "Responsible Person 1 Email": "Email",
}
VERSIONE_PROFILO = 1
SUGGERIMENTI_STILE_TIPO = {
    ("SNEAKERS", "Donna"): ("Sneaker", "Sneaker"),
    ("SNEAKERS", "Uomo"): ("Sneaker", "Sneaker"),
    ("STIVALETTI", "Donna"): ("Stivaletto", "Stivale"),
    ("STIVALETTI", "Uomo"): ("Stivaletto", "Stivale"),
}
CAMPI_IMPOSTAZIONI = (
    "luogo", "condition_id", "tempo_spedizione", "profilo_spedizione",
    "profilo_reso", "profilo_pagamento",
)


def profilo_ebay_predefinito() -> dict:
    responsabile = {
        "Responsible Person 1": "FOCUS INTERNATIONAL SRL",
        "Responsible Person 1 Type": TIPO_RESPONSABILE_EBAY,
        "Responsible Person 1 AddressLine1": "Via Callano, 161/163",
        "Responsible Person 1 City": "Barletta",
        "Responsible Person 1 PostalCode": "76121",
        "Responsible Person 1 StateOrProvince": "BT",
        "Responsible Person 1 Country": "IT",
        "Responsible Person 1 Phone": "0883536237",
        "Responsible Person 1 Email": "info@focusinternational.biz",
    }
    return {
        "schema_version": VERSIONE_PROFILO,
        "impostazioni": {
            "luogo": "Barletta",
            "condition_id": "1000",
            "tempo_spedizione": "2",
            "profilo_spedizione": "Tariffa fissa:Altro corriere(EUR 5,00)/Tariff",
            "profilo_reso": "Restituzione accettata,Acquirente,14 giorni",
            "profilo_pagamento": "eBay Payments:Immediate pay",
        },
        "scelte_categoria": {
            f"{categoria}|{genere}": {
                "categoria": SUGGERIMENTI.get((categoria, genere), ""),
                "stile": valori[0],
                "tipo": valori[1],
            }
            for (categoria, genere), valori in SUGGERIMENTI_STILE_TIPO.items()
        },
        "anagrafiche": {
            "produttore": {campo: "" for campo in DATI_PRODUTTORE},
            "responsabile": responsabile,
        },
    }


def carica_profilo_ebay(dati) -> dict:
    try:
        testo = dati.decode("utf-8-sig") if isinstance(dati, bytes) else dati
        profilo = json.loads(testo)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("Il profilo eBay non è un JSON valido in UTF-8.") from exc
    if not isinstance(profilo, dict) or profilo.get("schema_version") != VERSIONE_PROFILO:
        raise ValueError(f"Versione profilo eBay non supportata: attesa {VERSIONE_PROFILO}.")

    predefinito = profilo_ebay_predefinito()
    for sezione in ("impostazioni", "scelte_categoria", "anagrafiche"):
        if not isinstance(profilo.get(sezione), dict):
            raise ValueError(f"Sezione profilo mancante o non valida: {sezione}.")

    for campo in CAMPI_IMPOSTAZIONI:
        valore = profilo["impostazioni"].get(campo, predefinito["impostazioni"][campo])
        if not isinstance(valore, str):
            raise ValueError(f"Valore impostazione non valido: {campo} deve essere testo.")
        predefinito["impostazioni"][campo] = valore.strip()

    for chiave, scelta in profilo["scelte_categoria"].items():
        if not isinstance(chiave, str) or not isinstance(scelta, dict):
            raise ValueError("Le scelte categoria devono essere oggetti JSON indicizzati per categoria e genere.")
        normalizzata = {}
        for campo in ("categoria", "stile", "tipo"):
            valore = scelta.get(campo, "")
            if not isinstance(valore, str):
                raise ValueError(f"Scelta categoria non valida: {campo} deve essere testo.")
            normalizzata[campo] = valore.strip()
        predefinito["scelte_categoria"][chiave] = normalizzata

    for sezione, campi in (("produttore", DATI_PRODUTTORE), ("responsabile", DATI_RESPONSABILE)):
        dati_anagrafici = profilo["anagrafiche"].get(sezione, {})
        if not isinstance(dati_anagrafici, dict):
            raise ValueError(f"Anagrafica non valida: {sezione}.")
        for campo in campi:
            valore = dati_anagrafici.get(campo, predefinito["anagrafiche"][sezione].get(campo, ""))
            if not isinstance(valore, str):
                raise ValueError(f"Valore anagrafico non valido: {campo} deve essere testo.")
            valore = valore.strip()
            if campo.endswith(" Country"):
                valore = _normalizza_paese_ebay(valore)
            elif sezione == "responsabile" and campo == "Responsible Person 1 Type":
                valore = _normalizza_tipo_responsabile_ebay(valore)
            predefinito["anagrafiche"][sezione][campo] = valore
    return predefinito


def _normalizza_paese_ebay(valore: str) -> str:
    if valore.casefold() in ("italy", "italia"):
        return "IT"
    if re.fullmatch(r"[a-zA-Z]{2}", valore):
        return valore.upper()
    return valore


def _normalizza_tipo_responsabile_ebay(valore: str) -> str:
    if valore.strip().casefold() in {
        "business", "company", "eu_responsible_person", "euresponsibleperson",
    }:
        return TIPO_RESPONSABILE_EBAY
    return valore.strip()


def serializza_profilo_ebay(profilo: dict) -> bytes:
    normalizzato = carica_profilo_ebay(json.dumps(profilo, ensure_ascii=False))
    testo = json.dumps(normalizzato, ensure_ascii=False, indent=2) + "\n"
    return testo.encode("utf-8")


@dataclass
class Impostazioni:
    luogo: str = ""
    condition_id: str = ""
    tempo_spedizione: str = ""
    profilo_spedizione: str = ""
    profilo_reso: str = ""
    profilo_pagamento: str = ""


@dataclass
class SceltaCategoria:
    categoria: str = ""
    stile: str = ""
    tipo: str = ""


@dataclass
class Risultato:
    file: dict = field(default_factory=dict)
    errori: list = field(default_factory=list)
    esclusi: list = field(default_factory=list)
    anteprima: list = field(default_factory=list)


def categorie_cliente(cliente: FileCliente) -> list:
    return sorted({(foglia_categoria(r.get("category", "")), r.get("morphogender", ""))
                   for r in cliente.righe})


def modelli_cliente(cliente: FileCliente) -> list:
    return list(dict.fromkeys(_modello_base(r.get("model", "")) for r in cliente.righe
                              if _modello_base(r.get("model", ""))))


def _modello_base(valore: str) -> str:
    return valore.split("-", 1)[0].strip()


def _titolo(riga: dict, modello: str) -> str:
    parti = [riga["brand"], riga["category"].split(">")[-1].split("[")[0].strip(),
             riga["morphogender"], modello]
    titolo = " ".join(x for x in parti if x)
    return re.sub(r"\s+", " ", titolo).strip()


def _numero(valore: str, intero: bool = False):
    try:
        n = Decimal(valore.replace(",", "."))
        if not n.is_finite() or (intero and n != n.to_integral_value()):
            return None
        return n
    except InvalidOperation:
        return None


def _url(valore: str) -> bool:
    u = urlparse(valore)
    return u.scheme in ("http", "https") and bool(u.netloc) and "|" not in valore


def _paese_origine_ebay(valore: str) -> str:
    valore = valore.strip()
    return {
        "china": "Cina",
        "cina": "Cina",
        "cn": "Cina",
        "italy": "Italia",
        "italia": "Italia",
        "it": "Italia",
    }.get(valore.casefold(), valore)


def _ean(valore: str) -> bool:
    if not valore.isascii() or not valore.isdigit() or len(valore) not in (8, 13):
        return False
    totale = sum(int(cifra) * (3 if (len(valore) - i) % 2 == 0 else 1)
                 for i, cifra in enumerate(valore))
    return totale % 10 == 0


def _immagini(riga: dict) -> list:
    return list(dict.fromkeys(riga.get(f"image_url_{i}", "") for i in range(1, 9)
                              if riga.get(f"image_url_{i}", "")))


def _template(numero: int, directory: Path) -> tuple:
    path = directory / MODELLI[numero]
    if path.is_file():
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.reader(f, delimiter=";")
            info = next(reader)
            intestazioni = next(reader)
            categorie = set()
            for riga in reader:
                for cella in riga:
                    match = re.search(r">>> For categoryId:\s*(\d+)", cella)
                    if match:
                        categorie.add(match.group(1))
    else:
        try:
            schema = json.loads(SCHEMA_TEMPLATE.read_text(encoding="utf-8"))
            if schema.get("schema_version") != 1:
                raise ValueError("versione schema non supportata")
            modello = schema["templates"][str(numero)]
            info = modello["info"]
            intestazioni = modello["headers"]
            categorie = set(modello["categories"])
        except (OSError, ValueError, KeyError, TypeError) as exc:
            raise ValueError(
                f"Template eBay {numero} assente e schema compatto non disponibile o non valido."
            ) from exc
    if not info or info[0] != "Info" or not intestazioni or not intestazioni[0].startswith("*Action("):
        raise ValueError(f"Formato del modello eBay non riconosciuto: {path.name}")
    intestazioni = [x.strip() for x in intestazioni]
    mancanti = COLONNE_EBAY.difference(intestazioni)
    if mancanti:
        raise ValueError(f"Colonne mancanti nel modello {path.name}: {', '.join(sorted(mancanti))}")
    if len(set(intestazioni)) != len(intestazioni):
        raise ValueError(f"Colonne duplicate nel modello {path.name}")
    if "P:EAN" not in intestazioni:
        intestazioni.append("P:EAN")
    return info, intestazioni, categorie


def _csv(info: list, intestazioni: list, righe: list) -> bytes:
    testo = io.StringIO(newline="")
    writer = csv.writer(testo, delimiter=";", lineterminator="\r\n")
    writer.writerow(info)
    writer.writerow(intestazioni)
    for riga in righe:
        writer.writerow([riga.get(col, "") for col in intestazioni])
    return testo.getvalue().encode("utf-8-sig")


def converti_ebay(cliente: FileCliente, impostazioni: Impostazioni, scelte: dict,
                  template_dir: Path = TEMPLATE_DIR, anagrafiche: dict = None,
                  modelli_selezionati: set = None) -> Risultato:
    risultato = Risultato()
    anagrafiche = anagrafiche or {}
    mancanti = cliente.chiavi_mancanti(CHIAVI_RICHIESTE)
    if mancanti:
        risultato.errori.append("Colonne cliente mancanti: " + ", ".join(mancanti))
        return risultato

    campi = {
        "Luogo dell'oggetto": impostazioni.luogo,
        "ID condizione": impostazioni.condition_id,
        "Tempo massimo di spedizione": impostazioni.tempo_spedizione,
        "Profilo spedizione": impostazioni.profilo_spedizione,
        "Profilo reso": impostazioni.profilo_reso,
        "Profilo pagamento": impostazioni.profilo_pagamento,
    }
    for nome, valore in campi.items():
        if not valore.strip():
            risultato.errori.append(f"Impostazione mancante: {nome}")
    if impostazioni.condition_id and not impostazioni.condition_id.isdigit():
        risultato.errori.append("L'ID condizione deve essere numerico.")
    if impostazioni.tempo_spedizione and not impostazioni.tempo_spedizione.isdigit():
        risultato.errori.append("Il tempo massimo di spedizione deve essere un numero intero.")
    impostazioni_valide = not risultato.errori

    gruppi = OrderedDict()
    sku_counts = Counter(r.get("sku", "") for r in cliente.righe if r.get("sku", ""))
    for r in cliente.righe:
        modello = _modello_base(r.get("model", ""))
        gruppi.setdefault(modello, []).append(r)
    if modelli_selezionati is not None:
        selezionati = {str(modello).strip() for modello in modelli_selezionati}
        sconosciuti = selezionati.difference(gruppi)
        if sconosciuti:
            risultato.errori.append("Modelli selezionati non presenti: " + ", ".join(sorted(sconosciuti)))
            return risultato
        if not selezionati:
            risultato.errori.append("Selezionare almeno un modello per l'esportazione di prova.")
            return risultato
        gruppi = OrderedDict((modello, righe) for modello, righe in gruppi.items()
                             if modello in selezionati)

    righe_per_modello = {}
    templates = {}
    for modello, righe in gruppi.items():
        problemi = []
        if not modello:
            problemi.append("modello mancante")
        caratteristiche = {(foglia_categoria(r["category"]), r["morphogender"],
                            r["brand"], r["composition"], r.get("manufacturer_information", ""),
                            r.get("manufacturing_country", ""))
                           for r in righe}
        if len(caratteristiche) != 1:
            problemi.append("categoria, genere, marca, materiale, produttore o paese di produzione non sono uniformi")
        categoria_cliente = (foglia_categoria(righe[0]["category"]), righe[0]["morphogender"])
        chiave_anagrafica = (righe[0]["brand"], righe[0].get("manufacturer_information", ""))
        anagrafica = anagrafiche.get(chiave_anagrafica, {})
        for etichetta, campi_anagrafica in (("Produttore", DATI_PRODUTTORE),
                                             ("Persona responsabile", DATI_RESPONSABILE)):
            valori = [anagrafica.get(k, "").strip() for k in campi_anagrafica]
            if any(valori) and not all(valori):
                problemi.append(f"{etichetta}: completare tutti i dati anagrafici oppure lasciarli vuoti")
        scelta = scelte.get(categoria_cliente, SceltaCategoria())
        destinazione = CATEGORIE_PER_ID.get(scelta.categoria)
        if not destinazione:
            problemi.append("categoria eBay non selezionata")
        elif not destinazione[1].startswith(categoria_cliente[1] + " - "):
            problemi.append("categoria eBay incompatibile con il genere")
        if not scelta.stile.strip() or not scelta.tipo.strip():
            problemi.append("specifiche eBay Stile e Tipo mancanti")

        varianti = []
        coppie = set()
        immagini = {}
        for r in righe:
            sku = r.get("sku", "")
            mancanti_riga = [k for k in CHIAVI_RICHIESTE if not r.get(k, "").strip()]
            if mancanti_riga:
                problemi.append(f"{sku or '(SKU mancante)'}: campi mancanti {', '.join(mancanti_riga)}")
                continue
            if sku_counts[sku] > 1:
                problemi.append(f"{sku}: SKU duplicato")
            quantita = _numero(r["stock"], intero=True)
            prezzo = _numero(r["selling_price"])
            if quantita is None or quantita < 0:
                problemi.append(f"{sku}: quantità non valida")
                continue
            if prezzo is None or prezzo <= 0 or not re.fullmatch(r"\d+(?:[.,]\d{1,2})?", r["selling_price"]):
                problemi.append(f"{sku}: prezzo non valido")
            if not _ean(r["gtin"]):
                problemi.append(f"{sku}: EAN non valido")
            foto = _immagini(r)
            if not all(_url(url) for url in foto):
                problemi.append(f"{sku}: URL immagine non valido")
            colore, taglia = r["color"], r["size"]
            if any(c in colore or c in taglia for c in ("|", ";", "=")):
                problemi.append(f"{sku}: colore o taglia contiene separatori non supportati")
            if (colore, taglia) in coppie:
                problemi.append(f"{sku}: combinazione colore/taglia duplicata")
            coppie.add((colore, taglia))
            if colore in immagini and immagini[colore] != foto:
                problemi.append(f"{sku}: immagini diverse per lo stesso colore")
            immagini[colore] = foto
            if quantita == 0:
                risultato.esclusi.append({"Modello": modello, "SKU": sku,
                                           "Motivo": "Quantità zero: non ammessa alla creazione"})
                continue
            varianti.append((r, quantita, prezzo))
        if not varianti:
            problemi.append("nessuna variante con quantità disponibile")
        titolo = _titolo(righe[0], modello) if modello and all(righe[0].get(k) for k in ("brand", "category", "morphogender")) else ""
        if not titolo or len(titolo) > 80:
            problemi.append("titolo mancante o oltre 80 caratteri")
        if problemi:
            risultato.errori.append(f"{modello or '(senza modello)'}: " + "; ".join(dict.fromkeys(problemi)))
            continue
        if not impostazioni_valide:
            continue
        numero = destinazione[2]
        if numero not in templates:
            templates[numero] = _template(numero, template_dir)
        info, intestazioni, ids = templates[numero]
        if scelta.categoria not in ids:
            raise ValueError(f"Categoria {scelta.categoria} non presente nel modello {numero}.")
        action = intestazioni[0]
        prima = varianti[0][0]
        descrizione = f"{titolo}. Materiale tomaia: {prima['composition']}."
        parent = {
            action: "Add", "CustomLabel": modello, "*Category": scelta.categoria,
            "*Title": titolo, "*ConditionID": impostazioni.condition_id,
            "*C:Marca": prima["brand"], "*C:Reparto": prima["morphogender"],
            "*C:Materiale tomaia": prima["composition"], "*C:Stile": scelta.stile,
            "*C:Tipo": scelta.tipo, "C:Modello": modello,
            "PicURL": "|".join(_immagini(prima)), "*Description": descrizione,
            "*Format": "FixedPrice", "*Duration": "GTC", "*Location": impostazioni.luogo,
            "*DispatchTimeMax": impostazioni.tempo_spedizione,
            "ShippingProfileName": impostazioni.profilo_spedizione,
            "ReturnProfileName": impostazioni.profilo_reso,
            "PaymentProfileName": impostazioni.profilo_pagamento,
        }
        paese_produzione = _paese_origine_ebay(prima.get("manufacturing_country", ""))
        if paese_produzione:
            parent["C:Paese di origine"] = paese_produzione
        for campo in (*DATI_PRODUTTORE, *DATI_RESPONSABILE):
            valore = anagrafica.get(campo, "").strip()
            if valore:
                if campo not in intestazioni:
                    raise ValueError(f"Colonna {campo} mancante nel modello {numero}.")
                parent[campo] = valore
        out = righe_per_modello.setdefault(numero, [])
        if len(varianti) == 1:
            r, qty, prezzo = varianti[0]
            parent.update({"CustomLabel": r["sku"], "*C:Colore": r["color"],
                           "*C:Numero di scarpa EU": r["size"], "P:EAN": r["gtin"],
                           "*Quantity": str(int(qty)), "*StartPrice": str(prezzo)})
            out.append(parent)
        else:
            colori = list(dict.fromkeys(r["color"] for r, _, _ in varianti))
            taglie = list(dict.fromkeys(r["size"] for r, _, _ in varianti))
            parent["RelationshipDetails"] = f"Colore={';'.join(colori)}|Numero di scarpa EU={';'.join(taglie)}"
            out.append(parent)
            colori_foto = set()
            for r, qty, prezzo in varianti:
                child = {
                    "Relationship": "Variation",
                    "RelationshipDetails": f"Colore={r['color']}|Numero di scarpa EU={r['size']}",
                    "CustomLabel": r["sku"], "P:EAN": r["gtin"],
                    "*Quantity": str(int(qty)), "*StartPrice": str(prezzo),
                }
                if r["color"] not in colori_foto:
                    child["PicURL"] = f"{r['color']}={'|'.join(_immagini(r))}"
                    colori_foto.add(r["color"])
                out.append(child)
        risultato.anteprima.append({
            "Modello": modello,
            "Codici cliente": ", ".join(dict.fromkeys(r["model"] for r, _, _ in varianti)),
            "Categoria eBay": destinazione[1], "Titolo": titolo,
            "Varianti disponibili": len(varianti),
        })
    for numero, righe in righe_per_modello.items():
        info, intestazioni, _ = templates[numero]
        risultato.file[numero] = _csv(info, intestazioni, righe)
    return risultato
