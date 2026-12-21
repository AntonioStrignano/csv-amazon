# Template eBay — calzature IT

Fonte: i tre template eBay forniti in `template/ebay/`, scaricati il 18 dicembre 2026. Questa guida trascrive la struttura e gli aspetti obbligatori/consigliati presenti nei CSV, senza sostituire il report dell'account eBay.

## Struttura CSV

I file sono CSV delimitati da punto e virgola, codificati UTF-8 con BOM. La prima riga contiene metadati `Info;Version=1.0.0;Template=fx_category_template_EBAY_IT`; la seconda contiene le intestazioni. Seguono righe informative `Info` con gli ID categoria, gli aspetti richiesti e i valori consigliati.

| Template | Colonne | Categorie incluse |
|---|---:|---|
| `eBay-category-listing-template-dic-18-2026-12-6-50.csv` | 108 | 11632, 62107, 45333, 55793, 53548 |
| `eBay-category-listing-template-dic-18-2026-12-7-45.csv` | 113 | 95672, 53557, 15709, 11498, 24087 |
| `eBay-category-listing-template-dic-18-2026-12-8-17.csv` | 103 | 11505, 11504, 53120 |

La prima intestazione è `*Action(SiteID=Italy|Country=IT|Currency=EUR|Version=1193|CC=UTF-8)`. Il prefisso `*` contrassegna campi richiesti nel formato del template; `C:` identifica un aspetto specifico della categoria. Gli aspetti richiesti cambiano in base all'ID categoria.

I CSV originali sono locali ed esclusi da Git. In locale il convertitore li legge direttamente; sul deploy usa `config/ebay_templates.json`, uno schema compatto con le righe di intestazione e gli ID categoria necessari a generare i file. Lo schema non include le lunghe liste di valori consigliati riportate più avanti in questa guida.

## Aspetti richiesti per categoria

| ID | Categoria | Aspetti richiesti |
|---|---|---|
| 11632 | Donna - Pantofole | Colore; Marca; Materiale tomaia; Reparto; Stile; Tipo; Numero di scarpa EU |
| 62107 | Donna - Sandali | Marca; Numero di scarpa EU; Tipo; Reparto; Stile; Colore; Materiale tomaia |
| 45333 | Donna - Scarpe basse | Marca; Numero di scarpa EU; Stile; Reparto; Colore; Materiale tomaia; Tipo |
| 55793 | Donna - Scarpe col tacco | Marca; Tipo; Colore; Materiale tomaia; Numero di scarpa EU; Reparto; Stile |
| 53548 | Donna - Scarpe comfort | Colore; Marca; Materiale tomaia; Reparto; Stile; Tipo; Numero di scarpa EU |
| 95672 | Donna - Scarpe da ginnastica | Marca; Reparto; Numero di scarpa EU; Colore; Stile; Tipo |
| 53557 | Donna - Stivali | Marca; Numero di scarpa EU; Reparto; Stile; Colore; Materiale tomaia; Tipo |
| 15709 | Uomo - Scarpe da ginnastica | Marca; Numero di scarpa EU; Reparto; Colore; Tipo; Stile |
| 11498 | Uomo - Stivali | Marca; Numero di scarpa EU; Reparto; Tipo; Stile; Materiale tomaia; Colore |
| 24087 | Uomo - Scarpe casual | Marca; Numero di scarpa EU; Reparto; Stile; Colore; Materiale tomaia; Tipo |
| 11505 | Uomo - Pantofole | Colore; Marca; Materiale tomaia; Reparto; Stile; Tipo; Numero di scarpa EU |
| 11504 | Uomo - Sandali e scarpe da mare | Marca; Reparto; Stile; Numero di scarpa EU; Materiale tomaia; Colore; Tipo |
| 53120 | Uomo - Scarpe classiche | Marca; Numero di scarpa EU; Reparto; Colore; Stile; Materiale tomaia; Tipo |

## Valori Stile e Tipo consigliati

I valori seguenti sono quelli riportati dai rispettivi template. Le indicazioni eBay sono raccomandazioni: non garantiscono da sole l'accettazione dell'inserzione.

| ID categoria | Stile consigliato | Tipo consigliato |
|---|---|---|
| 11632 | Calzino; Ciabatta; Ciabatta infradito; Fisherman; Loafer; Mocassino; Mule; Piatto; Platform; Sandalo infradito; Scarpa da ballo; Senza laccio; Stile montone; Stivaletto; Zoccolo | Pantofola |
| 62107 | A strappo; Bassa; Ciabatta; Ciabatta infradito; Con cinturino posteriore; D'Orsay; Espadrilles; Fisherman; Gladiatore; Perizoma; Senza laccio | Sandalo |
| 45333 | Bassa; Ciabatta; Con cinturino posteriore; Loafer; Mary Jane; Mocassino; Scarpa da ballo; Scarpa da barca; Senza laccio; Stivaletto | Piatto |
| 55793 | A strappo; Ballerina; Con cinturino posteriore; D'Orsay; Espadrilles; Gladiatore; Mule; Platform; Sandalo infradito | Scarpa col tacco |
| 53548 | A strappo; Calzino; Ciabatta; Ciabatta infradito; Combat; Con cinturino posteriore; Doposci; Espadrilles; Fisherman; Loafer; Mary Jane; Mocassino; Motociclista; Mule; Oxford; Perizoma; Piatto; Scarpa da ballo; Scarpa da barca; Senza laccio; Sneaker; Stile montone; Stivale da pioggia; Stivaletto; Western; Zoccolo | Casual; Pantofola; Piatto; Sandalo; Stivale |
| 95672 | Sneaker | Scarpa col tacco |
| 53557 | Calzino; Chelsea; Chukka; Combat; Desert; Doposci; Motociclista; Platform; Senza laccio; Stile montone; Stivale da pioggia; Stivaletto; Western | Stivale |
| 15709 | Sneaker | Scarpa col tacco |
| 11498 | Chelsea; Chukka; Combat; Desert; Doposci; Motociclista; Senza laccio; Stile montone; Stivale da pioggia; Stivaletto; Western | Stivale |
| 24087 | Calzino; Ciabatta; Ciabatta infradito; Espadrilles; Fisherman; Loafer; Mocassino; Mule; Oxford; Scarpa da barca; Senza laccio; Sneaker; Zoccolo | Casual |
| 11505 | Ciabatta; Fisherman; Loafer; Mocassino; Mule; Piatto; Platform; Senza laccio; Stile montone; Stivaletto; Zoccolo | Pantofola |
| 11504 | Ciabatta; Ciabatta infradito; Perizoma; Senza laccio | Sandalo |
| 53120 | Brogue; Con fibbia; Derby; Oxford | Elegante |

**Anomalia da verificare:** per le due categorie chiamate “Scarpe da ginnastica”, il template raccomanda `Tipo=Scarpa col tacco`. Il programma propone invece `Tipo=Sneaker`, coerente con la categoria; il valore resta modificabile e va verificato nel report eBay prima del catalogo completo.

## Campi d'inserzione e variazioni

Le intestazioni comuni includono `CustomLabel`, `*Category`, `*Title`, `Relationship`, `RelationshipDetails`, `*ConditionID`, aspetti `*C:...`, `PicURL`, `*Description`, `*Format`, `*Duration`, `*StartPrice`, `*Quantity`, `*Location` e `*DispatchTimeMax`.

I campi profilo sono `ShippingProfileName`, `ReturnProfileName` e `PaymentProfileName`. Il template contiene anche campi di spedizione e reso alternativi, oltre a campi di compliance/GPSR; il convertitore usa i nomi dei profili configurati, non compila automaticamente gli altri campi di spedizione.

Il convertitore crea un parent e righe figlie `Relationship=Variation` quando ci sono più varianti. `RelationshipDetails` combina colore e numero EU. Quantità zero è esclusa dal CSV e riportata a parte. `PicURL` del parent usa le immagini del primo colore; ogni child porta le immagini associate al proprio colore.

## EAN e conformità: limiti del template

Nessuno dei tre CSV ha l'intestazione `P:EAN`. Il secondo template contiene `C:Codice prodotto`, ma i primi e il terzo non hanno un campo con EAN nel nome. Il convertitore attuale aggiunge `P:EAN` autonomamente: la sintassi e l'associazione corretta al parent/variante sono **da confermare con il report dell'account eBay**. Non dedurre che `C:Codice prodotto` e `P:EAN` siano intercambiabili.

Tutti e tre i template includono campi `Manufacturer ...` e `Responsible Person 1 ...`, oltre a `ProductCompliancePolicyID`, politiche regionali e dati di sicurezza. Nel file cliente sono presenti i dati di FOCUS INTERNATIONAL SRL, confermata come importatore/persona responsabile; i produttori variano per fabbrica e non sono identificati. Il convertitore non deve quindi compilare un produttore inventato. L'obbligatorietà effettiva di questi campi va verificata per categoria e account.

La documentazione ufficiale eBay per `Responsible Person 1 Type` ammette attualmente un solo valore: `EUResponsiblePerson`; `Business` non è valido per questo campo GPSR. Il campo `Responsible Person 1 Country` richiede un codice paese ISO a due lettere, per esempio `IT`.

Il file usa `Add`: l'importazione manuale del CSV può creare o pubblicare inserzioni. L'app non effettua upload, non sincronizza le giacenze e non può confermare offline l'accettazione di EAN, immagini, profili o dati di conformità.
