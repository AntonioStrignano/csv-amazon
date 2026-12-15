# Template Amazon — SHOES.xlsm

Cosa vuole Amazon per caricare calzature sul marketplace IT (`marketplace_id=APJ6JRA9NG5V4`).
Riferimento di dettaglio, colonna per colonna: [amazon_campi.md](amazon_campi.md).

## 1. Struttura del file

| Foglio | A cosa serve |
|---|---|
| `Modello` | **L'unico foglio da compilare.** 340 colonne. |
| `Definizioni dati` | Per ogni campo: etichetta, descrizione, esempio, obbligatorietà. |
| `Valori validi` | Liste chiuse per i campi a tendina (chiave = etichetta italiana). |
| `Esplora dati` | I 12 browse node (categorie Amazon) selezionabili. |
| `Istruzioni`, `Immagini`, `Modifiche al modello` | Testo informativo. |
| `Conditions List`, `Dropdown Lists`, `AttributePTDMAP` | Supporto interno alle macro/validazioni. Non toccare. |

### Layout del foglio `Modello`

| Riga | Contenuto |
|---|---|
| 1 | `settings=feedType=256&timestamp=…` + blob base64 → **identifica la versione del template, va preservata** |
| 2 | Avviso "Compila in ITALIANO" |
| 3 | Nome gruppo (Identità offerta, Variazioni, Identità prodotto, Immagini, Dettagli prodotto, Offerta, Offerta IT, Spedizione, Conformità e sicurezza) |
| 4 | Etichetta italiana |
| 5 | **Nome tecnico del campo** (es. `contribution_sku#1.value`) — è la chiave che Amazon legge |
| 6 | Esempio |
| 7 | Nota "Abbiamo precompilato gli attributi…" |
| **8+** | **Righe dati.** La riga 8 è già precompilata da Amazon con i valori dell'ultimo caricamento del venditore (vedi §5) |

### Formato di consegna
Due opzioni accettate da Seller Central → *Aggiungi prodotti tramite caricamento*:
1. Il workbook `.xlsm` stesso con `Modello` compilato (consigliato: conserva riga 1 e validazioni).
2. Solo il foglio `Modello` salvato come testo delimitato da tab `.txt`.

Vincoli di contenuto: testo in italiano, **niente HTML, niente caratteri "ASCII alti" (®, ©…)**, niente tutto maiuscolo in titolo/bullet. Amazon consiglia un primo invio di test con max 15 prodotti.

## 2. Variazioni parent/child

Amazon vuole una famiglia per ogni modello:

```
PARENT  (riga "contenitore", non vendibile)
 ├─ CHILD taglia 40
 ├─ CHILD taglia 41
 └─ …
```

| Campo | Parent | Child |
|---|---|---|
| `contribution_sku#1.value` (A) | SKU del parent (inventato, es. codice modello) | SKU variante |
| `parentage_level…` (D) | `Articolo parent` | `Bambino` |
| `child_parent_sku_relationship…parent_sku` (E) | vuoto | SKU del parent |
| `variation_theme#1.name` (F) | tema | stesso tema |
| EAN, prezzo, quantità, taglia, colore | **vuoti** | valorizzati |
| Titolo, brand, descrizione, bullet, immagini, attributi descrittivi | valorizzati | valorizzati |

Temi di variazione disponibili (lista chiusa, in italiano "maccheronico"):
`FORMATO` (= SIZE), `FORMATO/COLORE` (= SIZE/COLOR), `COLORE`, `COLORE/NUMERO_DI_ARTICOLI`, `DIMENSIONE/NUMERO_DI_ARTICOLI`, `COLOR/SIZE/NUMBER_OF_ITEMS`, `NUMERO_DI_PEZZI`, `SQUADRA_NOME`, `NOME_SQUADRA/DIMENSIONI`, `NOME_SQUADRA/DIMENSIONI/COLORE`, `TEAM_NAME/ATHLETE/SIZE`, `TEAM_NAME/ATHLETE/SIZE/COLOR`.

Per scarpe con più colori e taglie il tema naturale è **`FORMATO/COLORE`**. Gli attributi del tema (taglia e colore) devono essere compilati su tutti i child.

## 3. Campi obbligatori "secchi" (7)

| Col | Campo | Note |
|---|---|---|
| A | `contribution_sku#1.value` | SKU |
| B | `product_type#1.value` | sempre `SHOES` |
| G | `item_name…` | titolo |
| J | `amzn1.volt.ca.product_id_type` | `EAN` / `GTIN` / `UPC` / `ASIN` / `Esenzione GTIN` |
| AJ | `product_description…` | descrizione in paragrafo |
| AK | `bullet_point…#1` | almeno 1 punto elenco (fino a 5: AK–AO) |
| HL | `country_of_origin…` | lista chiusa 268 paesi (es. `Cina`, `Italia`) |

## 4. Campi "obbligatori a determinate condizioni" rilevanti per scarpe

Diventano obbligatori in base al tipo prodotto / ad altri valori (il foglio li colora di arancione). Per SHOES nella pratica vanno considerati dovuti:

**Identità / variazioni**
- E `parent_sku`, F `variation_theme` — se si usano varianti
- I `brand`, K `product_id_value` (l'EAN), Q `model_number`, R `model_name`, S `manufacturer`

**Dettagli prodotto (liste chiuse, valori ammessi tra parentesi)**
- AV `lifestyle` (Casual, Casual da ufficio, Club, Comfort, Formale, Sera)
- AW `style` (29 valori: Sneaker, Scarpa bassa, Derby, Oxford, Mocassino, High-Top, Low-Top, Mid-Top, Stiletto, Zeppa… — **nessun valore "stivaletto"**)
- AX `target_gender` (Femmina, Maschio, Unisex)
- AY `age_range_description` (Adulto, Bebè, Ragazzo)
- BB `number_of_items` (numero)
- BC `strap_type` (A T, Alla caviglia, Infradito, Slingback, Sulle punte)
- BF `water_resistance_level` (Idrorepellente, Impermeabile, Non resistente all'acqua, Resistente all'acqua, Resistente all'umidità)
- BI `color…standardized_values` = **mappa colori** (21 valori: Beige, Bianco, Bianco sporco, Blu, Grigio, Marrone, Nero, Rosa, Rosso, Verde, Multicolore…) — **manca "Cachi"**
- BJ `color…value` = colore libero
- BK–BQ blocco `footwear_size#1`: `size_system` (solo `Sistema Taglie Calzature EU`), `age_group` (Adulto, Adolescente, Bambino Piccolo, Bimbo, Neonato), `gender` (Uomo, Donna), `size_class` (Numero, Testo, Misurazione, …), `width` (Media, Stretta, Larga, …), `size` (373 valori, include 35–46), `to_size`
- BR–BX blocco `footwear_size#2`: identico, facoltativo (secondo sistema taglie)
- CJ `shaft height` (Al ginocchio, Alla caviglia, Altezza polpaccio, Sopra il ginocchio)
- CL `sole_material` (EVA, Gomma, Gomma sintetica, Legno, Nylon, Pelle, Poliuretano, PVC, Sughero, TPE, TPU) — ma riga 8 ha `TPR`, quindi accetta anche testo libero
- CN `toe_style` (17: Punta rotonda, Punta quadrata, Punta aperta, Punta a mandorla, …)
- CP `leather_type` (testo libero)
- CR `height_map` (A collo alto, A collo basso, A collo medio)
- EJ `shoe_width` (N, M, W, XN, XW, …)
- EL `closure type` (A doppio anello, A scatto, A strappo, Bottone, Bungee, Cerniera, Fibbia, Pull on, Stringata)
- FI–FM `outer material` 1–5 (30 valori: Pelle, Pelle sintetica, Poliuretano (PU), Tela, Nubuk, Pelle scamosciata, …)
- ID `inner material` (Feltro, Lana, Pelle, Sintetico, Tela) — riga 8 ha `Tessuto`, quindi testo libero tollerato

**Offerta**
- FO `condition_type` (Nuovo, Usato - …)
- FQ `list_price…value_with_tax` = prezzo di listino IVA inclusa
- GO `fulfillment_channel_code` — lasciare vuoto per gestito dal venditore
- GP `fulfillment_availability#1.quantity` = quantità
- GT `purchasable_offer…our_price…value_with_tax` = **prezzo di vendita** (facoltativo in definizione ma necessario per avere un'offerta)
- GZ `discounted_price` = eventuale prezzo scontato con GY/GX date inizio/fine
- HC `merchant_shipping_group` (Modello Amazon predefinito, Vacanze)

**Spedizione** (HD–HK): lunghezza/larghezza/altezza confezione + unità, peso collo + unità. Condizionali ma nella pratica Amazon li chiede quasi sempre per le offerte nuove.

**Conformità e sicurezza**
- HM `batteries_required` → `No` chiude tutto il blocco batterie (HN–IB, KP–KQ, LO–LV)
- KU `compliance_upper_material` (animal_leather, synthetic_faux_leather, polyurethane, polyvinyl_chloride, rubber, textile, other_plastic, other)
- LC `compliance_shoe_type` (24 codici doganali: gym_shoe, training_shoe_includes_running, walking_shoe, tennis_shoe, other_sports_shoe, …)
- LG `compliance_sole_material` (rubber, plastic, leather_or_composition_leather, cork, wood, wool_felt, woven_fabric, other_textile, other)
- LH `compliance_toe_style` (other, Punta aperta, with_protective_metal_toe_cap)
- LI `compliance_age_range` (men, women, boy, girl, baby_or_infant)
- LM `compliance_shoes_securing_method` (Con lacci, Cerniera, Fibbia, Gancio e asola, Slip-On)
- LN `compliance_insole_length` (Entro 24CM, Oltre 24 CM)
- JN `dsa_responsible_party_address` e KO `gpsr_manufacturer_email` — facoltativi ma importanti per GPSR (persona responsabile UE)

## 5. Cosa Amazon ha già precompilato (riga 8)

Derivato dai caricamenti precedenti del venditore; è la "base" per i nostri default:

| Campo | Valore |
|---|---|
| Tipo prodotto | SHOES |
| Marchio / Produttore | Armata di Mare |
| Numero / Nome modello | AMU W24M601 |
| Lifestyle | Casual |
| Stile | Scarpa bassa |
| Sesso | Maschio |
| Fascia d'età | Adulto |
| Tipo di spalline | Alla caviglia |
| Resistenza acqua | Non resistente all'acqua |
| Altezza asta | Alla caviglia |
| Materiale suola | TPR |
| Tipo di pelle | Pelle Sintetica |
| Altezza collo | A collo basso |
| Tipo di tacco | Senza tacco |
| Tipo di chiusura | Stringata |
| Materiale esterno | Poliuretano (PU) |
| Paese di origine | Cina |
| Materiale interno | Tessuto |

I marchi ammessi dal template (dropdown "Nome del marchio") sono solo `Armata di Mare` e `MARINA GALANTI`.

## 6. Browse node disponibili (`recommended_browse_nodes`, L–P, facoltativo)

| Node | Percorso |
|---|---|
| 700704031 | Moda > Uomo > Scarpe > Sneaker e scarpe sportive > Scarpe sportive |
| 700750031 | Moda > Uomo > Scarpe > Scarpe da barca |
| 9685465031 | Moda > Uomo > Scarpe > Scarpe da lavoro > Industria e Edilizia |
| 700832031 | Moda > Donna > Scarpe > Sneaker e scarpe sportive > Sneaker casual |
| 700767031 | Moda > Donna > Scarpe > Sneaker e scarpe sportive > Scarpe sportive |
| 700826031 | Moda > Donna > Scarpe > Scarpe col tacco |
| 700813031 | Moda > Donna > Scarpe > Scarpe basse > Ballerine |
| 700822031 | Moda > Donna > Scarpe > Scarpe basse > Loafer e mocassini |
| 17303033031 | Moda > Donna > Scarpe > Zoccoli e sabot > Zoccoli |
| 700583031 | Moda > Bambini e ragazzi > Scarpe > Sneaker e scarpe sportive > Scarpe sportive |
| 17512654031 | Moda > Bambine e ragazze > Scarpe > Sneaker e scarpe sportive |
| 9685455031 | Moda > Donna > Scarpe > Scarpe da lavoro > Industria e Edilizia |

**Nessun nodo "Stivali/Stivaletti"** né uomo né donna: per gli stivaletti o si lascia vuoto o si chiede un template con il nodo giusto.

## 7. Immagini
URL pubblici http/https. Principale (T) + fino a 8 altre (U–AB) + campione colore/swatch (AC). Requisiti standard Amazon: sfondo bianco per la principale, lato lungo ≥ 1000 px consigliato.
