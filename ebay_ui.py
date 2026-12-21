"""Interfaccia locale per preparare i file eBay."""
import csv
import hashlib
from zipfile import BadZipFile

import pandas as pd
import streamlit as st

from amazonconv.reader_cliente import leggi_cliente
from ebayconv import (
    CATEGORIE, CHIAVI_RICHIESTE, DATI_PRODUTTORE, DATI_RESPONSABILE, SUGGERIMENTI,
    SUGGERIMENTI_STILE_TIPO, TIPO_RESPONSABILE_EBAY, Impostazioni, SceltaCategoria,
    carica_profilo_ebay,
    categorie_cliente, converti_ebay, modelli_cliente, profilo_ebay_predefinito,
    serializza_profilo_ebay,
)


def mostra():
    st.title("CSV cliente → inserzioni eBay")
    st.warning(
        "I file usano lo stock dell'Excel: non sincronizzano gli altri canali. "
        "Il caricamento su eBay può pubblicare le inserzioni; verifica prima un solo modello."
    )
    file = st.file_uploader("File cliente (.xlsx / .csv)", type=["xlsx", "xlsm", "csv"], key="ebay_file")
    if not file:
        st.info("Carica lo stesso file cliente usato per Amazon.")
        return
    try:
        cliente = leggi_cliente(file.getvalue(), file.name)
    except (ValueError, KeyError, OSError, csv.Error, BadZipFile) as exc:
        st.error(f"Impossibile leggere il file cliente: {exc}")
        return
    if not cliente.righe:
        st.error("Il file cliente non contiene righe prodotto.")
        return

    mancanti = cliente.chiavi_mancanti(CHIAVI_RICHIESTE)
    if mancanti:
        st.warning("Colonne cliente mancanti, da completare: " + ", ".join(mancanti))
    with st.expander("Controlla o correggi i dati del file cliente", expanded=bool(mancanti)):
        st.caption("Le correzioni valgono solo per questa sessione e non modificano il file originale.")
        campi_editor = CHIAVI_RICHIESTE + tuple(f"image_url_{i}" for i in range(2, 9))
        tabella = pd.DataFrame([{k: r.get(k, "") for k in campi_editor} for r in cliente.righe])
        firma = hashlib.sha256(file.getvalue()).hexdigest()[:16]
        modifiche = st.data_editor(tabella, hide_index=True, width="stretch",
                                   key=f"ebay_dati:{firma}")
        for i, valori in enumerate(modifiche.to_dict("records")):
            cliente.righe[i].update({k: str(v).strip() if pd.notna(v) else "" for k, v in valori.items()})
        cliente.chiavi = list(dict.fromkeys(cliente.chiavi + list(CHIAVI_RICHIESTE)))

    file_profilo = st.file_uploader("Profilo eBay (.json)", type=["json"], key="ebay_profilo_file")
    try:
        profilo = (carica_profilo_ebay(file_profilo.getvalue()) if file_profilo
                   else profilo_ebay_predefinito())
    except ValueError as exc:
        st.error(f"Profilo eBay non valido: {exc}")
        return
    firma_profilo = hashlib.sha256(serializza_profilo_ebay(profilo)).hexdigest()[:12]

    st.subheader("Impostazioni eBay")
    c1, c2, c3 = st.columns(3)
    luogo = c1.text_input("Luogo dell'oggetto", value=profilo["impostazioni"]["luogo"],
                          key=f"ebay_luogo:{firma_profilo}")
    condizione = c2.text_input("ID condizione eBay", value=profilo["impostazioni"]["condition_id"],
                               help="Per articoli nuovi il valore predefinito è 1000; verificare il report eBay.",
                               key=f"ebay_condizione:{firma_profilo}")
    spedizione_giorni = c3.text_input(
        "Tempo massimo di spedizione (giorni)", value=profilo["impostazioni"]["tempo_spedizione"],
        key=f"ebay_giorni:{firma_profilo}")
    st.subheader("Regole di vendita eBay")
    st.caption("Incolla i nomi completi delle regole configurate nell'account eBay, non il nome del negozio.")
    c1, c2, c3 = st.columns(3)
    spedizione = c1.text_input("Nome regola spedizione", value=profilo["impostazioni"]["profilo_spedizione"],
                               key=f"ebay_spedizione:{firma_profilo}")
    reso = c2.text_input("Nome regola restituzione", value=profilo["impostazioni"]["profilo_reso"],
                         key=f"ebay_reso:{firma_profilo}")
    pagamento = c3.text_input("Nome regola pagamento", value=profilo["impostazioni"]["profilo_pagamento"],
                              key=f"ebay_pagamento:{firma_profilo}")
    impostazioni = Impostazioni(luogo, condizione, spedizione_giorni, spedizione, reso, pagamento)

    st.subheader("Esportazione")
    modalita = st.radio("Ambito CSV", ["Catalogo completo", "Prova di un solo modello"],
                        horizontal=True, key="ebay_ambito_export")
    modelli_selezionati = None
    if modalita == "Prova di un solo modello":
        modelli_disponibili = modelli_cliente(cliente)
        modello_prova = st.selectbox(
            "Modello padre (include tutte le varianti disponibili)", modelli_disponibili,
            key=f"ebay_modello_prova:{firma_profilo}")
        modelli_selezionati = {modello_prova}

    st.subheader("Categorie e specifiche")
    st.caption(
        "Controlla la categoria proposta e inserisci i valori eBay di Stile e Tipo. "
        "Vengono applicati a tutti i prodotti della stessa categoria cliente e genere."
    )
    scelte = {}
    for categoria, genere in categorie_cliente(cliente):
        key = f"{categoria}:{genere}"
        chiave_profilo = f"{categoria}|{genere}"
        valori_profilo = profilo["scelte_categoria"].get(chiave_profilo, {})
        stile_tipo = SUGGERIMENTI_STILE_TIPO.get((categoria, genere), ("", ""))
        with st.container(border=True):
            st.markdown(f"**{categoria or 'Categoria mancante'} — {genere or 'Genere mancante'}**")
            opzioni = [("", "— seleziona —", 0)] + [c for c in CATEGORIE if c[1].startswith(genere + " - ")]
            suggerita = valori_profilo.get("categoria") or SUGGERIMENTI.get((categoria, genere), "")
            indice = next((i for i, c in enumerate(opzioni) if c[0] == suggerita), 0)
            destinazione = st.selectbox("Categoria eBay", opzioni, index=indice,
                                       format_func=lambda c: f"{c[1]} ({c[0]})" if c[0] else c[1],
                                       key=f"ebay_cat:{key}:{firma_profilo}")
            c1, c2 = st.columns(2)
            stile = c1.text_input("Stile eBay", value=valori_profilo.get("stile", stile_tipo[0]),
                                  key=f"ebay_stile:{key}:{firma_profilo}")
            tipo = c2.text_input("Tipo eBay", value=valori_profilo.get("tipo", stile_tipo[1]),
                                 key=f"ebay_tipo:{key}:{firma_profilo}")
            scelte[(categoria, genere)] = SceltaCategoria(destinazione[0], stile, tipo)

    anagrafiche = {}
    with st.expander("Dati produttore e persona responsabile"):
        st.caption(
            "Compila solo dati verificati. Il produttore e la persona responsabile possono essere diversi. "
            "Se compili un'anagrafica, completane tutti i campi; se la lasci vuota, verificala su eBay."
        )
        chiavi = sorted({(r.get("brand", ""), r.get("manufacturer_information", "")) for r in cliente.righe})
        for marca, origine in chiavi:
            st.markdown(f"**Marca: {marca or 'non indicata'}**")
            if origine:
                st.caption(f"Informazioni nel file cliente da verificare: {origine}")
            valori = {}
            for etichetta, campi, sezione in (("Produttore", DATI_PRODUTTORE, "produttore"),
                                               ("Persona responsabile", DATI_RESPONSABILE, "responsabile")):
                st.markdown(f"**{etichetta}**")
                for campo, label in campi.items():
                    chiave = hashlib.sha256(f"{marca}\0{origine}\0{campo}".encode()).hexdigest()[:20]
                    predefinito = profilo["anagrafiche"][sezione].get(campo, "")
                    if campo == "Responsible Person 1 Type":
                        valori[campo] = st.selectbox(
                            f"{etichetta} — {label}", [TIPO_RESPONSABILE_EBAY],
                            help="Valore GPSR attualmente supportato da eBay.",
                            key=f"ebay_anagrafica:{chiave}:{firma_profilo}")
                    else:
                        valori[campo] = st.text_input(
                            f"{etichetta} — {label}", value=predefinito,
                            key=f"ebay_anagrafica:{chiave}:{firma_profilo}")
            anagrafiche[(marca, origine)] = valori

    scelte_salvate = dict(profilo["scelte_categoria"])
    scelte_salvate.update({
        f"{categoria}|{genere}": {
            "categoria": scelta.categoria, "stile": scelta.stile, "tipo": scelta.tipo,
        }
        for (categoria, genere), scelta in scelte.items()
    })
    anagrafica_salvata = dict(profilo["anagrafiche"])
    if anagrafiche:
        valori_correnti = next(iter(anagrafiche.values()))
        anagrafica_salvata = {
            "produttore": {campo: valori_correnti.get(campo, "") for campo in DATI_PRODUTTORE},
            "responsabile": {campo: valori_correnti.get(campo, "") for campo in DATI_RESPONSABILE},
        }
    profilo_aggiornato = {
        "schema_version": profilo["schema_version"],
        "impostazioni": {
            "luogo": impostazioni.luogo,
            "condition_id": impostazioni.condition_id,
            "tempo_spedizione": impostazioni.tempo_spedizione,
            "profilo_spedizione": impostazioni.profilo_spedizione,
            "profilo_reso": impostazioni.profilo_reso,
            "profilo_pagamento": impostazioni.profilo_pagamento,
        },
        "scelte_categoria": scelte_salvate,
        "anagrafiche": anagrafica_salvata,
    }
    st.download_button(
        "Scarica profilo eBay aggiornato (.json)", serializza_profilo_ebay(profilo_aggiornato),
        "profilo_ebay.json", "application/json", key="ebay_profilo_download")

    st.info(
        "Le varianti con quantità zero vengono elencate a parte: la guida eBay richiede "
        "una quantità positiva per le nuove varianti. Verifica anche gli obblighi di conformità "
        "e i dati di produttore/persona responsabile prima di pubblicare."
    )
    try:
        risultato = converti_ebay(cliente, impostazioni, scelte, anagrafiche=anagrafiche,
                                  modelli_selezionati=modelli_selezionati)
    except (OSError, ValueError, StopIteration, csv.Error) as exc:
        st.error(f"Impossibile preparare i modelli eBay: {exc}")
        return
    if risultato.errori:
        with st.expander(f"Dati da correggere ({len(risultato.errori)})", expanded=True):
            for messaggio in risultato.errori:
                st.error(messaggio)
    if risultato.esclusi:
        st.subheader(f"Varianti a quantità zero escluse ({len(risultato.esclusi)})")
        st.dataframe(pd.DataFrame(risultato.esclusi), hide_index=True, width="stretch")
        report = pd.DataFrame(risultato.esclusi).to_csv(index=False, sep=";").encode("utf-8-sig")
        st.download_button("Scarica elenco varianti escluse", report, "ebay_varianti_escluse.csv", "text/csv")
    if risultato.anteprima:
        st.subheader("Anteprima inserzioni preparate")
        st.dataframe(pd.DataFrame(risultato.anteprima), hide_index=True, width="stretch")
        st.warning(
            "La sintassi degli EAN e delle immagini per variante va confermata con il report "
            "di eBay. Prima del catalogo completo carica un solo modello e controlla il risultato."
        )
        for numero, dati in sorted(risultato.file.items()):
            prefisso = "EBAY_PROVA" if modelli_selezionati is not None else "EBAY"
            st.download_button(f"Scarica CSV eBay — template {numero}", dati,
                               f"{prefisso}_MODELLO_{numero}.csv", "text/csv",
                               key=f"ebay_download:{numero}")
