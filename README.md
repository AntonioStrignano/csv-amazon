# csv-amazon

Traduzione file cliente -> template Amazon SHOES (flat file per Seller Central).

## Uso

Doppio click su `avvia.command` → si apre il browser → scegli **Amazon** o **eBay** nella barra laterale → trascina il file del cliente.

Per Amazon: **Scarica file Amazon (.xlsm)**.
Poi su Seller Central: Catalogo → Aggiungi prodotti tramite caricamento → Carica foglio di calcolo.

Da terminale: `.venv/bin/python convert.py <file cliente> [--limit N]` → scrive in `output/`.

### eBay: nuove inserzioni

Seleziona **eBay** e carica il file cliente. In **Regole di vendita eBay**, incolla i nomi completi delle regole di spedizione, restituzione e pagamento dell'account eBay. Il valore iniziale `amazingshoes` è da verificare: il nome del negozio non coincide necessariamente con i nomi delle regole. Le altre impostazioni iniziali sono luogo Barletta, articoli nuovi e 2 giorni. Puoi caricare un tuo profilo JSON e scaricarlo aggiornato: non viene salvato in un database; contiene impostazioni e anagrafiche, quindi tienilo fuori da Git. Per ogni categoria cliente e genere, controlla la categoria proposta e i valori **Stile** e **Tipo**; restano modificabili e vengono salvati nel JSON. I dati cliente possono essere corretti nell'app senza modificare il file originale. Gli articoli con dati mancanti o incoerenti vengono segnalati ed esclusi dal CSV.

I modelli vengono raggruppati usando la parte del codice cliente prima del primo trattino, con taglia e colore come varianti. In modalità **Prova di un solo modello**, seleziona un parent: il CSV contiene tutte le sue varianti disponibili e non gli altri parent. La modalità completa resta separata. Controlla nell'anteprima i codici associati al modello. Le varianti con quantità zero vengono escluse e riportate separatamente. L'app non aggiorna le inserzioni esistenti, non carica file su eBay e non sincronizza le giacenze: lo stock proviene dall'Excel e può essere già cambiato sugli altri canali.

Il CSV usa l'azione `Add`: **l'importazione manuale può pubblicare le inserzioni**. Verifica il CSV di prova e il report eBay, in particolare EAN e immagini per variante. I template non hanno `P:EAN` nelle intestazioni; il codice lo aggiunge e la sua accettazione non è verificata. I dati di FOCUS INTERNATIONAL SRL sono configurati come importatore/persona responsabile; i produttori variano e non sono identificati, quindi i relativi campi restano vuoti. Verifica sul report eBay gli obblighi di conformità prima del caricamento completo. La categoria sneakers riporta inoltre nel template `Tipo=Scarpa col tacco`; l'app propone `Sneaker`, valore modificabile da confermare nel report.

I template eBay originali restano locali ed esclusi da Git. In locale il convertitore li usa se presenti in `template/ebay/`; sul deploy usa `config/ebay_templates.json`, una copia compatta e versionata delle sole intestazioni e degli ID categoria necessari a generare i CSV. I tre file sorgente sono:

1. `eBay-category-listing-template-dic-18-2026-12-6-50.csv` — donna: pantofole, sandali, scarpe basse, col tacco, comfort.
2. `eBay-category-listing-template-dic-18-2026-12-7-45.csv` — donna: ginnastica, stivali; uomo: ginnastica, stivali, casual.
3. `eBay-category-listing-template-dic-18-2026-12-8-17.csv` — uomo: pantofole, sandali e scarpe da mare, scarpe classiche.

Il file cliente d'esempio utilizza categorie del secondo modello; file futuri possono richiedere più modelli. Una categoria non riconosciuta richiede una scelta esplicita, senza assegnazioni automatiche arbitrarie.

Documentazione eBay: [docs/ebay_template.md](docs/ebay_template.md) descrive template e aspetti richiesti; [docs/ebay_mapping_e_piano.md](docs/ebay_mapping_e_piano.md) riporta mapping, profilo JSON e verifiche.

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
