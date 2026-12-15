# csv-amazon

Traduzione file cliente -> template Amazon SHOES (flat file per Seller Central).

## Uso

Doppio click su `avvia.command` → si apre il browser → trascina il file del cliente → **Scarica file Amazon (.xlsm)**.
Poi su Seller Central: Catalogo → Aggiungi prodotti tramite caricamento → Carica foglio di calcolo.

Da terminale: `.venv/bin/python convert.py <file cliente> [--limit N]` → scrive in `output/`.

## Configurazione (`config/`)

- `defaults.yaml` — struttura parent/child, valori assunti (paese, collo, materiali…)
- `categorie.yaml` — profilo per categoria cliente (stile, tipo scarpa, browse node…). Categorie nuove ricevono il profilo `_generico` e uno stub da compilare
- `lookup.yaml` — traduzioni valore cliente → valore Amazon (colori, chiusure, generi, materiali)
- `testi.yaml` — template di descrizione, punti elenco, parole chiave

## Cartelle

- `template/`: `SHOES.xlsm` Amazon (base dell'output) + file cliente di esempio
- `amazonconv/`: motore (reader cliente, template Amazon, mapper, validator, writer)
- `input/`, `output/`: per l'uso da CLI
- `docs/`: analisi e piano

## Setup (lo fa `avvia.command` da solo la prima volta)

```sh
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

## Documentazione

1. [docs/01_template_amazon.md](docs/01_template_amazon.md) — cosa vuole Amazon (struttura SHOES.xlsm, parent/child, obbligatori, liste valori)
2. [docs/02_dati_cliente.md](docs/02_dati_cliente.md) — cosa ha il cliente e cosa manca
3. [docs/03_mapping_e_piano.md](docs/03_mapping_e_piano.md) — mapping campo per campo, decisioni aperte, piano del convertitore

Report generati (riferimento): `docs/amazon_campi.md`, `docs/cliente_campi.md`, `docs/inspect_*.md`.

## Script di studio

- `inspect_files.py`: dump grezzo di ogni foglio/riga dei file in `template/` → `docs/inspect_*.md`
- `analyze_fields.py`: tabella campi Amazon (Modello + Definizioni dati + Valori validi) → `docs/amazon_campi.md`; colonne cliente con riempimento e valori → `docs/cliente_campi.md`
