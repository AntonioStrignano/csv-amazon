"""UI locale: trascina il file cliente, controlla l'anteprima, scarica il file Amazon."""
import hashlib
import subprocess
from collections import Counter
from datetime import datetime

import pandas as pd
import streamlit as st

from amazonconv import TemplateAmazon, Mapper, leggi_cliente, scrivi_xlsm, scrivi_txt, carica_config
from amazonconv.config import TEMPLATE_SHOES, CONFIG_DIR, ROOT
from amazonconv.mapper import COLONNE_ANTEPRIMA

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
    conv = Mapper(cfg, template()).converti(fc, limite or None)
    xlsm = scrivi_xlsm(conv.righe, template()) if conv.righe else b""
    txt = scrivi_txt(conv.righe, template()) if conv.righe else b""
    return conv, xlsm, txt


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
conv, xlsm, txt = converti(dati, file.name, int(limite), firma_config())

errori = [a for a in conv.avvisi if a.livello == "errore"]
avvisi = [a for a in conv.avvisi if a.livello == "avviso"]
assunti = [a for a in conv.avvisi if a.livello == "assunto"]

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
    st.error(f"{a.messaggio}" + (f" — `{a.campo}`" if a.campo else "") + (f" — {a.sku}" if a.sku else ""))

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
        t = template()
        st.dataframe(
            pd.DataFrame([{"Campo": t.campo(k).etichetta if t.campo(k) else k, "Tecnico": k, "Valore": v}
                          for k, v in riga.items() if not k.startswith("_") and v != ""]),
            hide_index=True, width="stretch", height=600,
        )
