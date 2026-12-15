"""Controlli sulle righe Amazon prima della scrittura. Non blocca: restituisce avvisi."""
from collections import Counter

from .template import TemplateAmazon

# obbligatori che il parent legittimamente non ha
PARENT_ESENTI = {"amzn1.volt.ca.product_id_type", "amzn1.volt.ca.product_id_value"}


def valida(righe: list, t: TemplateAmazon, defaults: dict) -> list:
    from .mapper import Avviso as _Avviso  # import tardivo per evitare ciclo

    def Avviso(*a, **k):
        return _Avviso(*a, da_validator=True, **k)

    avvisi = []
    lim = defaults.get("limiti", {})
    sku_visti = Counter(r["_sku"] for r in righe)
    parent_sku = {r["_sku"] for r in righe if r["_tipo"] == "parent"}
    campi_ignoti = set()
    fuori_lista = Counter()
    obbligatori_vuoti = Counter()

    for sku, n in sku_visti.items():
        if n > 1:
            avvisi.append(Avviso("errore", f"SKU duplicato ({n} volte)", sku=sku))

    for r in righe:
        sku = r["_sku"]
        if r["_tipo"] == "child" and r.get("child_parent_sku_relationship#1.parent_sku") not in parent_sku:
            avvisi.append(Avviso("errore", "parent SKU inesistente", "child_parent_sku_relationship#1.parent_sku", sku))

        for c in t.obbligatori:
            if r["_tipo"] == "parent" and c.short in PARENT_ESENTI:
                continue
            if not r.get(c.short):
                obbligatori_vuoti[c.etichetta] += 1

        for k, v in r.items():
            if k.startswith("_") or v in (None, ""):
                continue
            c = t.campo(k)
            if c is None:
                campi_ignoti.add(k)
                continue
            if c.lista_chiusa and str(v) not in c.validi:
                fuori_lista[(c.short, c.etichetta, str(v))] += 1

        titolo = r.get("item_name#1.value", "")
        if lim.get("titolo_max") and len(titolo) > lim["titolo_max"]:
            avvisi.append(Avviso("avviso", f"titolo di {len(titolo)} caratteri (max {lim['titolo_max']})", "item_name#1.value", sku))
        desc = r.get("product_description#1.value", "")
        if lim.get("descrizione_max") and len(desc) > lim["descrizione_max"]:
            avvisi.append(Avviso("avviso", f"descrizione di {len(desc)} caratteri", "product_description#1.value", sku))

    for etichetta, n in obbligatori_vuoti.items():
        avvisi.append(Avviso("errore", f"campo obbligatorio «{etichetta}» vuoto in {n} righe", etichetta))
    for (short, etichetta, v), n in fuori_lista.items():
        avvisi.append(Avviso("errore", f"«{v}» non è tra i valori ammessi per «{etichetta}» ({n} righe)", short, valore=v))
    for k in sorted(campi_ignoti):
        avvisi.append(Avviso("errore", f"campo «{k}» non presente nel template Amazon: non verrà scritto", k))
    return avvisi
