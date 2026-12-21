# Mapping cliente → eBay e piano

## Dati e impostazioni confermati

| Dato | Valore | Uso nel CSV / regola |
|---|---|---|
| Luogo | Barletta | `*Location` |
| Condizione | Nuovo | `*ConditionID=1000` come valore predefinito da verificare nel report eBay; i template non documentano gli ID validi |
| Preparazione | 2 giorni | `*DispatchTimeMax` |
| Profilo spedizione | `amazingshoes`, da verificare | `ShippingProfileName` |
| Profilo reso | `amazingshoes`, da verificare | `ReturnProfileName` |
| Profilo pagamento | `amazingshoes`, da verificare | `PaymentProfileName` |
| Persona responsabile/importatore | FOCUS INTERNATIONAL SRL | campi `Responsible Person 1 ...`; `Responsible Person 1 Type=EUResponsiblePerson`, valore supportato dalla specifica Trading API eBay |
| Produttore | Fabbriche diverse, non identificate | lasciare vuoti i campi `Manufacturer ...`; non assumere che FOCUS sia il produttore |

Il profilo eBay è un JSON di versione 1, importabile e scaricabile dall'app; non viene salvato in un database. Comprende le impostazioni sopra, le scelte categoria/Stile/Tipo e le anagrafiche inserite. Non contiene credenziali.
I nomi delle tre regole vanno copiati integralmente dal gestore delle regole di vendita eBay; il nome del negozio non è necessariamente il nome di una regola.

## Mapping dei campi

| Dato cliente o configurazione | Campo eBay | Regola |
|---|---|---|
| `sku` | `CustomLabel` | SKU della variante; il parent usa il modello base |
| `model` | `CustomLabel` parent / gruppo varianti | parte prima del primo trattino, secondo il comportamento già esistente |
| `brand` | `*C:Marca` | invariato |
| `morphogender` | `*C:Reparto` | Uomo/Donna |
| `composition` | `*C:Materiale tomaia` | valore cliente; controllare che eBay lo accetti |
| `color` e `size` | `*C:Colore`, `*C:Numero di scarpa EU`, `RelationshipDetails` | colore e taglia sono gli aspetti di variazione |
| `name` e dati categoria | `*Title`, `*Description` | titolo generato; descrizione sintetica già prevista dal convertitore |
| `image_url_1…8` | `PicURL` | parent con immagini del primo colore; immagine dei child associata al colore. Reachability delle URL non verificata offline |
| `selling_price` | `*StartPrice` | prezzo variante |
| `stock` | `*Quantity` | quantità intera; zero escluso e segnalato |
| `manufacturing_country` | `C:Paese di origine` | paese di produzione del prodotto (nel workbook aggiornato `China` → `Cina`); resta distinto da `Manufacturer Country` e dal paese `IT` dell'importatore/responsabile |
| `gtin` | `P:EAN` (provvisorio) | checksum controllato localmente, ma campo non presente nei template originali: non considerarlo verificato finché non arriva il report eBay |
| Configurazione profilo | `*Location`, `*ConditionID`, `*DispatchTimeMax`, profili | valori confermati in tabella sopra; condizione nuova predefinita a 1000 |
| FOCUS INTERNATIONAL SRL | `Responsible Person 1 ...` | ragione sociale, indirizzo, CAP, città, provincia, paese, telefono ed email forniti/confermati |
| Fabbrica produttrice | `Manufacturer ...` | non disponibile per singolo articolo; lasciare vuoto e controllare il report |

## Mappatura categoria, Stile e Tipo

La categoria cliente e il genere determinano la proposta. Categoria, Stile e Tipo restano modificabili nel form e salvabili nel JSON.

| Cliente | Categoria eBay | ID | Stile proposto | Tipo proposto |
|---|---|---:|---|---|
| Sneakers, Donna | Donna - Scarpe da ginnastica | 95672 | Sneaker | Sneaker |
| Sneakers, Uomo | Uomo - Scarpe da ginnastica | 15709 | Sneaker | Sneaker |
| Stivaletti, Donna | Donna - Stivali | 53557 | Stivaletto | Stivale |
| Stivaletti, Uomo | Uomo - Stivali | 11498 | Stivaletto | Stivale |

Le prime due categorie riportano nei template `Tipo=Scarpa col tacco`, incongruo con “Scarpe da ginnastica”. Per questo si propone `Sneaker`; il valore è una proposta semantica, non una conferma di eBay. Tutti gli aspetti obbligatori e i suggerimenti per le altre categorie sono trascritti in [ebay_template.md](ebay_template.md).

## JSON portabile

La UI parte dai valori confermati e propone i dati FOCUS come persona responsabile. Il campo tipo usa il valore supportato `EUResponsiblePerson`; i profili JSON legacy con `Business` vengono normalizzati durante il caricamento. L'utente può modificare gli altri campi e scaricare il profilo aggiornato da riutilizzare caricandolo in una sessione successiva. I campi produttore partono vuoti. Struttura logica del profilo:

- `schema_version`: versione dello schema JSON.
- `impostazioni`: luogo, ID condizione, tempo e tre profili.
- `scelte_categoria`: ID categoria e valori Stile/Tipo per categoria cliente e genere.
- `anagrafiche.produttore` e `anagrafiche.responsabile`: campi eBay presenti nel template.

Il file può contenere dati personali e commerciali: conservarlo fuori da Git e non inserirlo nei template versionati.

## Prova e verifiche

1. Caricare il JSON e il file cliente ridotto `template/foglio cliente alleggerito.xlsx`.
2. Scegliere “Prova di un solo modello”: l'esportazione include il parent selezionato e tutte le sue varianti disponibili. Il CSV non include gli altri parent; le varianti con stock zero restano escluse.
3. Esaminare anteprima e CSV: SKU, quantità, prezzo, colori/taglie, `PicURL`, profili e colonna EAN.
4. Prima di importare, ricordare che `Add` può creare/pubblicare inserzioni e non si presume l'esistenza di una sandbox eBay. L'eventuale importazione è manuale e a rischio dell'utente.
5. Leggere il report eBay per confermare EAN, immagini di variante, categorie/aspetti e campi GPSR. Correggere il mapping prima del catalogo completo.

## Decisioni e limiti

- La mappa iniziale Stile/Tipo è proposta dall'app e modificabile; la validazione reale è il report dell'account eBay.
- I template non contengono `P:EAN`; solo il secondo contiene `C:Codice prodotto`. Non equiparare automaticamente i campi.
- FOCUS è l'importatore/persona responsabile; il produttore non è noto e non va inventato.
- Nessuna API, pubblicazione automatica, sincronizzazione stock o modifica al flusso Amazon.
