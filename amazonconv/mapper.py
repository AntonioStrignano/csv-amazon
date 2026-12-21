"""Trasforma le righe cliente in righe Amazon (parent + child) usando config/*.yaml."""
import re
import string
import unicodedata
from collections import Counter, OrderedDict
from dataclasses import dataclass, field

from .config import aggiungi_stub_categoria
from .reader_cliente import FileCliente, foglia_categoria, is_scarpe
from .template import TemplateAmazon
from . import validator

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
FORMATTER = string.Formatter()

# chiave config (defaults.campi / categorie.yaml) -> campo Amazon (nome tecnico senza [..])
CHIAVE_CAMPO = {
    "paese_origine": "country_of_origin#1.value",
    "lifestyle": "lifestyle#1.value",
    "fascia_eta": "age_range_description#1.value",
    "resistenza_acqua": "water_resistance_level#1.value",
    "materiale_suola": "sole_material#1.value",
    "materiale_interno": "inner#1.material#1.value",
    "larghezza_calzatura": "footwear_size#1.width",
    "classe_misura": "footwear_size#1.size_class",
    "sistema_taglie": "footwear_size#1.size_system",
    "numero_articoli": "number_of_items#1.value",
    "condizione": "condition_type#1.value",
    "canale_evasione": "fulfillment_availability#1.fulfillment_channel_code",
    "modello_spedizione": "merchant_shipping_group#1.value",
    "batterie": "batteries_required#1.value",
    "conformita_suola": "compliance_sole_material#1.value",
    "conformita_punta": "compliance_toe_style#1.value",
    "stagione": "seasons#1.value",
    "stile": "style#1.value",
    "tipo_scarpa": "shoe_type#1.value",
    "altezza_collo": "height_map#1.value",
    "altezza_asta": "shaft#1.height#1.value",
    "tipo_tacco": "heel#1.type#1.value",
    "tipo_spalline": "strap_type#1.value",
    "conformita_tipo_scarpa": "compliance_shoe_type#1.value",
    "conformita_altezza": "compliance_height_map#1.value",
}

# campi che il parent NON deve avere (sono specifici della variante / offerta).
# Tutto il blocco footwear_size va solo sui child: Amazon rifiuta il parent se ha
# sistema/classe/larghezza senza size (errore 99022).
SOLO_CHILD = {
    "amzn1.volt.ca.product_id_type", "amzn1.volt.ca.product_id_value",
    "child_parent_sku_relationship#1.parent_sku",
    "color#1.value", "color#1.standardized_values#1",
    "footwear_size#1.size_system", "footwear_size#1.age_group", "footwear_size#1.gender",
    "footwear_size#1.size_class", "footwear_size#1.width", "footwear_size#1.size",
    "condition_type#1.value", "list_price#1.value_with_tax",
    "fulfillment_availability#1.quantity", "fulfillment_availability#1.fulfillment_channel_code",
    "merchant_shipping_group#1.value",
    "purchasable_offer#1.our_price#1.schedule#1.value_with_tax",
    "item_package_dimensions#1.length.value", "item_package_dimensions#1.length.unit",
    "item_package_dimensions#1.width.value", "item_package_dimensions#1.width.unit",
    "item_package_dimensions#1.height.value", "item_package_dimensions#1.height.unit",
    "item_package_weight#1.value", "item_package_weight#1.unit",
    "compliance_insole_length#1.value", "number_of_items#1.value",
    "swatch_product_image_locator#1.media_location",
}

COLONNE_ANTEPRIMA = [
    ("contribution_sku#1.value", "SKU"),
    ("parentage_level#1.value", "Livello"),
    ("child_parent_sku_relationship#1.parent_sku", "Parent"),
    ("amzn1.volt.ca.product_id_value", "EAN"),
    ("item_name#1.value", "Titolo"),
    ("brand#1.value", "Brand"),
    ("color#1.value", "Colore"),
    ("footwear_size#1.size", "Taglia"),
    ("list_price#1.value_with_tax", "Listino"),
    ("purchasable_offer#1.our_price#1.schedule#1.value_with_tax", "Prezzo"),
    ("fulfillment_availability#1.quantity", "Qtà"),
    ("style#1.value", "Stile"),
    ("recommended_browse_nodes#1.value", "Browse node"),
]


@dataclass
class Avviso:
    livello: str          # errore | avviso | assunto | info
    messaggio: str
    campo: str = ""
    sku: str = ""
    da_validator: bool = False
    valore: str = ""      # per i "fuori lista": il valore incriminato, così la UI può proporre la correzione


@dataclass
class Conversione:
    righe: list = field(default_factory=list)       # dict campo_short -> valore, con _tipo/_sku/_gruppo
    avvisi: list = field(default_factory=list)
    categorie: "OrderedDict[str, dict]" = field(default_factory=OrderedDict)
    brand: Counter = field(default_factory=Counter)
    non_riconosciuti: Counter = field(default_factory=Counter)
    n_righe_cliente: int = 0
    n_escluse: int = 0

    @property
    def parent(self):
        return [r for r in self.righe if r["_tipo"] == "parent"]

    @property
    def child(self):
        return [r for r in self.righe if r["_tipo"] == "child"]

    def conta(self, livello):
        return sum(1 for a in self.avvisi if a.livello == livello)


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", str(s or ""))
    return "".join(ch for ch in s if not unicodedata.combining(ch)).casefold().strip()


def applica_correzioni(righe: list, correzioni: dict) -> int:
    """correzioni: {campo_short: {vecchio: nuovo}}. Ritorna il numero di celle cambiate."""
    n = 0
    for campo, mappa in (correzioni or {}).items():
        if not isinstance(mappa, dict):
            continue
        for r in righe:
            v = r.get(campo)
            if v not in (None, "") and str(v) in mappa:
                r[campo] = str(mappa[str(v)])
                n += 1
    return n


def rivalida(conv: "Conversione", t: TemplateAmazon, defaults: dict) -> None:
    """Sostituisce gli avvisi del validator (mantiene quelli del mapper)."""
    conv.avvisi = [a for a in conv.avvisi if not a.da_validator]
    conv.avvisi.extend(validator.valida(conv.righe, t, defaults))


def valori_in_uso(righe: list, t: TemplateAmazon) -> dict:
    """{campo_short: Counter(valore)} per i soli campi a lista chiusa effettivamente usati."""
    out = {}
    for r in righe:
        for k, v in r.items():
            if k.startswith("_") or v in (None, ""):
                continue
            c = t.campo(k)
            if c and c.lista_chiusa:
                out.setdefault(k, Counter())[str(v)] += 1
    return out


def _cap(s: str) -> str:
    return s[:1].upper() + s[1:] if s else ""


class Mapper:
    def __init__(self, cfg: dict, template: TemplateAmazon):
        self.cfg = cfg
        self.t = template
        self.t.applica_valori_amazon(cfg.get("valori_amazon", {}))
        self.d = cfg["defaults"]
        self.lk = cfg["lookup"]
        self.cat = cfg["categorie"]
        self.testi = cfg["testi"]
        self.conv: Conversione = None
        self._lookup_warned = set()

    # ------------------------------------------------------------ helpers
    def avv(self, livello, msg, campo="", sku=""):
        self.conv.avvisi.append(Avviso(livello, msg, campo, sku))

    def lookup(self, tabella: str, valore: str, campo_amazon: str = "", sku: str = "") -> str:
        """Traduce un valore cliente. Vuoto resta vuoto, senza avviso."""
        if not valore:
            return ""
        tab = self.lk.get(tabella, {})
        if valore in tab:
            return tab[valore] or ""
        nv = _norm(valore)
        for k, v in tab.items():
            if k != "_default" and _norm(k) == nv:
                return v or ""
        validi = self.t.validi(campo_amazon) if campo_amazon else []
        for v in validi:
            if _norm(v) == nv:
                return v
        chiave = (tabella, valore)
        if chiave not in self._lookup_warned:
            self._lookup_warned.add(chiave)
            self.conv.non_riconosciuti[f"{tabella}: {valore}"] += 1
            default = tab.get("_default")
            self.avv("avviso", f"valore non riconosciuto in lookup '{tabella}': «{valore}»"
                     + (f" → usato default «{default}»" if default else " → campo lasciato vuoto"),
                     campo_amazon, sku)
        return tab.get("_default", "") or ""

    def profilo(self, foglia: str) -> dict:
        p = dict(self.d.get("campi", {}))
        p.update(self.cat.get("_generico", {}))
        spec = self.cat.get(foglia)
        if isinstance(spec, dict):
            p.update(spec)
        return p

    def _render(self, tpl: str, ctx: dict) -> str:
        nomi = [f for _, f, _, _ in FORMATTER.parse(tpl) if f]
        if any(not ctx.get(n) for n in nomi):
            return ""
        return tpl.format(**ctx)

    def _contesto_testi(self, r: dict, base: str, foglia: str, parent: bool = False) -> dict:
        ctx = {
            "name": r.get("name", ""), "brand": r.get("brand", ""), "modello": base,
            "colore": "" if parent else r.get("color", ""), "taglia": "" if parent else r.get("size", ""),
            "categoria": foglia.lower(), "genere": self.lookup("genere_testo", r.get("morphogender", "")),
            "composizione": r.get("composition", "").lower(),
            "chiusura": r.get("closure_type", "").lower(),
            "punta": r.get("shoe_tip_type", "").lower(),
        }
        for k in ("categoria", "composizione", "chiusura", "punta"):
            ctx[_cap(k)] = _cap(ctx[k])
        return ctx

    # ------------------------------------------------------------ main
    def converti(self, fc: FileCliente, limite_modelli: int = None) -> Conversione:
        self.conv = Conversione(n_righe_cliente=len(fc.righe))
        self._lookup_warned = set()
        st = self.d["struttura"]

        mancanti = fc.chiavi_mancanti()
        if mancanti:
            self.avv("errore", f"colonne cliente mancanti: {', '.join(mancanti)} (controllare la riga 2 del file)")
            return self.conv
        for k in ("brand", "color", "selling_price", "stock", "category", "morphogender"):
            if k not in fc.chiavi:
                self.avv("avviso", f"colonna cliente «{k}» assente: i campi derivati resteranno vuoti")

        # --- selezione righe
        gruppi: "OrderedDict[str, list]" = OrderedDict()
        for r in fc.righe:
            cat = r.get("category", "")
            foglia = foglia_categoria(cat)
            info = self.conv.categorie.setdefault(foglia or "(nessuna)", {"righe": 0, "profilo": "", "percorso": cat})
            info["righe"] += 1
            if not is_scarpe(cat):
                info["profilo"] = "escluso (non scarpe)"
                self.conv.n_escluse += 1
                continue
            if foglia in self.cat:
                info["profilo"] = "specifico"
            else:
                info["profilo"] = "generico"
            if not st.get("includi_stock_zero", True) and r.get("stock", "") in ("0", ""):
                self.conv.n_escluse += 1
                continue
            base = r["model"].split("-")[0].strip() if st["parent_per"] == "modello_base" else r["model"].strip()
            r["_base"] = base or r["model"]
            r["_foglia"] = foglia
            gruppi.setdefault(r["_base"], []).append(r)
            self.conv.brand[r.get("brand", "")] += 1

        for foglia, info in self.conv.categorie.items():
            if info["profilo"] == "generico":
                self.avv("avviso", f"categoria «{foglia}» senza profilo in config/categorie.yaml: usati default generici "
                         f"({info['righe']} righe). Aggiunto stub da compilare.")
                aggiungi_stub_categoria(foglia)
            elif info["profilo"].startswith("escluso"):
                self.avv("avviso", f"categoria «{foglia}» non è scarpe: {info['righe']} righe escluse "
                         f"(serve un template Amazon diverso da SHOES)")

        if limite_modelli:
            gruppi = OrderedDict(list(gruppi.items())[:limite_modelli])

        # --- costruzione righe
        for base, figli in gruppi.items():
            parent_sku = base + st.get("suffisso_sku_parent", "")
            self.conv.righe.append(self._riga_parent(figli, parent_sku))
            for r in figli:
                self.conv.righe.append(self._riga_child(r, parent_sku))

        self._avvisi_assunti()
        applica_correzioni(self.conv.righe, self.cfg.get("correzioni", {}))
        rivalida(self.conv, self.t, self.d)
        return self.conv

    # ------------------------------------------------------------ righe
    def _riga_comune(self, r: dict, base: str, parent: bool = False) -> dict:
        st = self.d["struttura"]
        foglia = r["_foglia"]
        p = self.profilo(foglia)
        sku = r["sku"]
        o = {}
        o["product_type#1.value"] = "SHOES"
        o["variation_theme#1.name"] = st["tema_variazione"]
        titolo = r.get("name", "")
        colore = r.get("color", "")
        if parent and st["parent_per"] == "modello_base" and colore and _norm(titolo).endswith(_norm(colore)):
            titolo = titolo[: -len(colore)].rstrip(" -,")
        o["item_name#1.value"] = titolo
        o["brand#1.value"] = r.get("brand", "")
        o["manufacturer#1.value"] = st.get("produttore") or r.get("brand", "")
        o["model_number#1.value"] = base
        o["model_name#1.value"] = base
        nodo = (p.get("browse_node") or {}).get(r.get("morphogender", ""), "")
        if nodo:
            o["recommended_browse_nodes#1.value"] = nodo
        for i in range(1, 9):
            url = r.get(f"image_url_{i}", "")
            if url:
                o["main_product_image_locator#1.media_location" if i == 1
                  else f"other_product_image_locator_{i-1}#1.media_location"] = url

        ctx = self._contesto_testi(r, base, foglia, parent)
        ctx["name"] = titolo
        desc = " ".join(s for s in (self._render(t, ctx) for t in self.testi.get("descrizione", [])) if s)
        o["product_description#1.value"] = desc
        bullets = [b for b in (self._render(t, ctx) for t in self.testi.get("bullet", [])) if b][:5]
        for i, b in enumerate(bullets, start=1):
            o[f"bullet_point#{i}.value"] = b
        kw = self._render(self.testi.get("keyword", ""), ctx)
        if kw:
            o["generic_keyword#1.value"] = kw.lower()

        g = r.get("morphogender", "")
        o["target_gender#1.value"] = self.lookup("genere_target", g, "target_gender#1.value", sku)
        o["age_range_description#1.value"] = self.lookup("fascia_eta", g, "age_range_description#1.value", sku)
        o["compliance_age_range#1.value"] = self.lookup("conformita_eta", g, "compliance_age_range#1.value", sku)
        o["footwear_size#1.gender"] = self.lookup("genere_calzatura", g, "footwear_size#1.gender", sku)
        o["footwear_size#1.age_group"] = self.lookup("eta_calzatura", g, "footwear_size#1.age_group", sku)
        o["toe_style#1.value"] = self.lookup("punta", r.get("shoe_tip_type", ""), "toe_style#1.value", sku)
        o["closure#1.type#1.value"] = self.lookup("chiusura", r.get("closure_type", ""), "closure#1.type#1.value", sku)
        o["compliance_shoes_securing_method#1.value"] = self.lookup(
            "chiusura_conformita", r.get("closure_type", ""), "compliance_shoes_securing_method#1.value", sku)
        comp = r.get("composition", "")
        o["leather_type#1.value"] = comp
        o["outer#1.material#1.value"] = self.lookup("materiale_esterno", comp, "outer#1.material#1.value", sku)
        o["compliance_upper_material#1.value"] = self.lookup("conformita_tomaia", comp, "compliance_upper_material#1.value", sku)

        email = EMAIL.search(r.get("manufacturer_information", "") or "")
        if email:
            o["dsa_responsible_party_address#1.value"] = email.group(0)
            o["gpsr_manufacturer_reference#1.gpsr_manufacturer_email_address"] = email.group(0)

        for chiave, campo in CHIAVE_CAMPO.items():
            v = p.get(chiave)
            if v not in (None, "") and campo not in o:
                o[campo] = str(v)
        paese_produzione = r.get("manufacturing_country", "").strip()
        if paese_produzione:
            o["country_of_origin#1.value"] = self.lookup(
                "paese_origine", paese_produzione, "country_of_origin#1.value", sku)
        return o

    def _riga_parent(self, figli: list, parent_sku: str) -> dict:
        r0 = figli[0]
        o = self._riga_comune(r0, r0["_base"], parent=True)
        o = {k: v for k, v in o.items() if k not in SOLO_CHILD}
        o["contribution_sku#1.value"] = parent_sku
        o["parentage_level#1.value"] = "Articolo parent"
        o.update(_tipo="parent", _sku=parent_sku, _gruppo=r0["_base"])
        return o

    def _riga_child(self, r: dict, parent_sku: str) -> dict:
        st, collo = self.d["struttura"], self.d["collo"]
        sku = r["sku"]
        o = self._riga_comune(r, r["_base"])
        o["contribution_sku#1.value"] = sku
        o["parentage_level#1.value"] = "Bambino"
        o["child_parent_sku_relationship#1.parent_sku"] = parent_sku
        o["amzn1.volt.ca.product_id_type"] = st["tipo_id_prodotto"]
        o["amzn1.volt.ca.product_id_value"] = r.get("gtin", "")
        if r.get("image_url_1"):
            o["swatch_product_image_locator#1.media_location"] = r["image_url_1"]

        o["color#1.value"] = r.get("color", "")
        o["color#1.standardized_values#1"] = self.lookup(
            "colore_mappa", r.get("color_normalized") or r.get("color", ""), "color#1.standardized_values#1", sku)
        o["footwear_size#1.size"] = r.get("size", "")

        o["list_price#1.value_with_tax"] = r.get("manufacturer_recommended_price", "")
        o["purchasable_offer#1.our_price#1.schedule#1.value_with_tax"] = r.get("selling_price", "")
        o["fulfillment_availability#1.quantity"] = r.get("stock", "0") or "0"

        o["item_package_dimensions#1.length.value"] = str(collo["lunghezza"])
        o["item_package_dimensions#1.length.unit"] = collo["unita"]
        o["item_package_dimensions#1.width.value"] = str(collo["larghezza"])
        o["item_package_dimensions#1.width.unit"] = collo["unita"]
        o["item_package_dimensions#1.height.value"] = str(collo["altezza"])
        o["item_package_dimensions#1.height.unit"] = collo["unita"]
        o["item_package_weight#1.value"] = str(collo["peso"])
        o["item_package_weight#1.unit"] = collo["unita_peso"]

        try:
            soglia = float(self.d["soletta"]["soglia_taglia"])
            o["compliance_insole_length#1.value"] = "Entro 24CM" if float(r.get("size")) <= soglia else "Oltre 24 CM"
        except (TypeError, ValueError):
            pass

        o.update(_tipo="child", _sku=sku, _gruppo=r["_base"])
        return o

    def _avvisi_assunti(self):
        st, collo, c = self.d["struttura"], self.d["collo"], self.d["campi"]
        for msg in (
            f"parent per {st['parent_per'].replace('_', ' ')} con tema {st['tema_variazione']}, SKU parent = modello{st.get('suffisso_sku_parent','')}",
            f"paese di origine dal file cliente quando presente; altrimenti default = {c.get('paese_origine')}",
            f"collo = {collo['lunghezza']}×{collo['larghezza']}×{collo['altezza']} {collo['unita']}, {collo['peso']} {collo['unita_peso']}",
            "descrizione, punti elenco e parole chiave generati da config/testi.yaml",
            f"materiale suola = {c.get('materiale_suola')}, interno = {c.get('materiale_interno')}, "
            f"resistenza acqua = {c.get('resistenza_acqua')}, stagione = {c.get('stagione')}",
            "righe con stock 0 " + ("incluse" if st.get("includi_stock_zero", True) else "escluse"),
        ):
            self.avv("assunto", msg)
