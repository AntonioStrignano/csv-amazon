"""UI locale: trascina il file cliente, controlla l'anteprima, scarica il file Amazon."""
import hashlib
import json
import subprocess
from datetime import datetime

import pandas as pd
import streamlit as st

from amazonconv import TemplateAmazon, Mapper, leggi_cliente, scrivi_xlsm, scrivi_txt, carica_config
from amazonconv.config import TEMPLATE_SHOES, CONFIG_DIR, ROOT, salva_correzioni
from amazonconv.mapper import COLONNE_ANTEPRIMA, applica_correzioni, rivalida, valori_in_uso

st.set_page_config(page_title="CSV → Amazon SHOES", page_icon="👟", layout="wide")


def accesso():
    """Password da st.secrets['APP_PASSWORD']; se non configurata l'app è aperta (uso locale)."""
    pw = st.secrets.get("APP_PASSWORD", "") if hasattr(st, "secrets") else ""
    if not pw or st.session_state.get("ok"):
        return
    with st.form("login"):
        tentativo = st.text_input("Password", type="password")
        if st.form_submit_button("Entra") and tentativo == pw:
            st.session_state["ok"] = True
            st.rerun()
    st.stop()


accesso()

destinazione = st.sidebar.radio("Destinazione", ["Amazon", "eBay"])
if destinazione == "eBay":
    from ebay_ui import mostra
    mostra()
    st.stop()


@st.cache_resource(show_spinner="Leggo il template Amazon…")
def template():
    return TemplateAmazon(TEMPLATE_SHOES)


def firma_config() -> str:
    h = hashlib.sha1()
    for p in sorted(CONFIG_DIR.glob("*.yaml")):
        h.update(p.read_bytes())
    return h.hexdigest()[:8]


def versione() -> str:
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True,
                              text=True, timeout=3).stdout.strip() or "n/d"
    except Exception:
        return "n/d"


@st.cache_data(show_spinner="Converto…")
def converti(dati: bytes, nome: str, limite: int, _firma: str):
    """_firma entra nella chiave di cache: cambiando i YAML si riconverte."""
    cfg = carica_config()
    fc = leggi_cliente(dati, nome)
    return Mapper(cfg, template()).converti(fc, limite or None), cfg["defaults"]


@st.cache_data(show_spinner="Genero il file…")
def genera(_righe: list, chiave: str):
    """chiave = hash di file+correzioni: _righe non entra nella cache key."""
    return scrivi_xlsm(_righe, template()), scrivi_txt(_righe, template())


def tabella(righe):
    return pd.DataFrame([{lab: r.get(k, "") for k, lab in COLONNE_ANTEPRIMA} for r in righe])


st.title("CSV cliente → file Amazon SHOES")
st.caption(f"Template: `{TEMPLATE_SHOES.name}` · configurazione in `config/*.yaml` · versione `{versione()}` · config `{firma_config()}`")

file = st.file_uploader("Trascina qui il file del cliente (.xlsx / .csv)", type=["xlsx", "xlsm", "csv"])
test = st.toggle("Solo i primi modelli (caricamento di test Amazon, max 15 prodotti)", value=False)
limite = st.number_input("Numero di modelli", 1, 50, 2, disabled=not test) if test else 0

if not file:
    st.info("In attesa del file.")
    st.stop()

dati = file.getvalue()
conv, defaults = converti(dati, file.name, int(limite), firma_config())

# correzioni della sessione (oltre a quelle già in config/correzioni.yaml, applicate dal mapper)
corr = st.session_state.setdefault("correzioni", {})
if corr:
    applica_correzioni(conv.righe, corr)
    rivalida(conv, template(), defaults)

errori = [a for a in conv.avvisi if a.livello == "errore"]
avvisi = [a for a in conv.avvisi if a.livello == "avviso"]
assunti = [a for a in conv.avvisi if a.livello == "assunto"]
fuori_lista = [a for a in errori if a.valore]

chiave_out = hashlib.sha1(dati + json.dumps(corr, sort_keys=True).encode() + firma_config().encode()
                          + str(limite).encode()).hexdigest()
xlsm, txt = genera(conv.righe, chiave_out) if conv.righe else (b"", b"")

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Righe cliente", conv.n_righe_cliente)
c2.metric("Parent", len(conv.parent))
c3.metric("Child", len(conv.child))
c4.metric("Errori", len(errori))
c5.metric("Avvisi", len(avvisi))

if conv.righe:
    stamp = datetime.now().strftime("%Y%m%d_%H%M")
    d1, d2 = st.columns([2, 1])
    d1.download_button(
        "⬇️  Scarica file Amazon (.xlsm)", xlsm, f"AMAZON_SHOES_{stamp}.xlsm",
        "application/vnd.ms-excel.sheet.macroEnabled.12", type="primary", width="stretch",
    )
    d2.download_button(
        "Scarica versione testo (.txt)", txt, f"AMAZON_SHOES_{stamp}.txt", "text/tab-separated-values",
        width="stretch",
    )
    st.caption("Su Seller Central: Catalogo → Aggiungi prodotti tramite caricamento → Carica foglio di calcolo.")

for a in errori:
    if a.valore:
        continue
    st.error(f"{a.messaggio}" + (f" — `{a.campo}`" if a.campo else "") + (f" — {a.sku}" if a.sku else ""))

# ---------------------------------------------------------------- correzioni in blocco
t = template()
if fuori_lista:
    st.subheader(f"Valori non accettati da Amazon ({len(fuori_lista)})")
    st.caption("Scegli il sostituto: viene applicato a tutte le righe con quel valore.")
    scelte = {}
    for a in fuori_lista:
        c = t.campo(a.campo)
        col1, col2 = st.columns([3, 2])
        col1.error(a.messaggio)
        scelte[(a.campo, a.valore)] = col2.selectbox(
            f"Sostituisci «{a.valore}» in {c.etichetta}", ["— scegli —"] + list(c.validi),
            key=f"fix:{a.campo}:{a.valore}", label_visibility="collapsed",
        )
    b1, b2, _ = st.columns([1, 1, 3])
    if b1.button("Applica correzioni", type="primary"):
        for (campo, vecchio), nuovo in scelte.items():
            if nuovo and not nuovo.startswith("—"):
                corr.setdefault(campo, {})[vecchio] = nuovo
        st.rerun()

with st.expander("Sostituisci un valore in blocco (qualsiasi campo a lista chiusa)"):
    in_uso = valori_in_uso(conv.righe, t)
    if in_uso:
        campo = st.selectbox("Campo", sorted(in_uso), format_func=lambda k: f"{t.campo(k).etichetta}  ·  {k}")
        s1, s2, s3 = st.columns([2, 2, 1])
        vecchio = s1.selectbox("Valore attuale", [f"{v}  ({n} righe)" for v, n in in_uso[campo].most_common()])
        vecchio = vecchio.rsplit("  (", 1)[0]
        nuovo = s2.selectbox("Nuovo valore", t.campo(campo).validi)
        if s3.button("Applica", key="applica_generico"):
            corr.setdefault(campo, {})[vecchio] = nuovo
            st.rerun()

if corr:
    with st.container(border=True):
        st.markdown("**Correzioni attive in questa sessione**")
        for campo, mappa in corr.items():
            for v, n in mappa.items():
                st.markdown(f"- {t.campo(campo).etichetta}: «{v}» → **{n}**")
        k1, k2, _ = st.columns([1, 1, 3])
        if k1.button("Salva in config (permanente)"):
            salva_correzioni(corr)
            st.session_state["correzioni"] = {}
            st.success("Salvate in config/correzioni.yaml: da ora si applicano sempre. Ricorda il commit.")
            st.rerun()
        if k2.button("Annulla correzioni"):
            st.session_state["correzioni"] = {}
            st.rerun()

with st.expander(f"Rilevato nel file — {len(conv.categorie)} categorie, {len(conv.brand)} brand", expanded=True):
    r1, r2 = st.columns(2)
    r1.dataframe(
        pd.DataFrame([{"Categoria": k, "Righe": v["righe"], "Profilo": v["profilo"]} for k, v in conv.categorie.items()]),
        hide_index=True, width="stretch",
    )
    r2.dataframe(
        pd.DataFrame([{"Brand": k, "Righe": v} for k, v in conv.brand.most_common()]),
        hide_index=True, width="stretch",
    )
    if conv.non_riconosciuti:
        st.warning("Valori cliente non riconosciuti (aggiungerli a `config/lookup.yaml`): "
                   + " · ".join(f"**{k}**" for k in conv.non_riconosciuti))

if avvisi:
    with st.expander(f"Avvisi ({len(avvisi)})", expanded=True):
        for a in avvisi:
            st.markdown(f"- {a.messaggio}" + (f" — `{a.campo}`" if a.campo else "") + (f" — {a.sku}" if a.sku else ""))

with st.expander(f"Valori assunti ({len(assunti)}) — modificabili in `config/defaults.yaml`"):
    for a in assunti:
        st.markdown(f"- {a.messaggio}")

if conv.righe:
    st.subheader("Anteprima")
    st.dataframe(tabella(conv.righe), hide_index=True, width="stretch", height=min(600, 38 * len(conv.righe) + 40))
    with st.expander("Riga completa (tutti i campi compilati)"):
        sku = st.selectbox("SKU", [r["_sku"] for r in conv.righe])
        riga = next(r for r in conv.righe if r["_sku"] == sku)
        st.dataframe(
            pd.DataFrame([{"Campo": t.campo(k).etichetta if t.campo(k) else k, "Tecnico": k, "Valore": v}
                          for k, v in riga.items() if not k.startswith("_") and v != ""]),
            hide_index=True, width="stretch", height=600,
        )
