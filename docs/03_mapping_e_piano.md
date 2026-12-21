# Mapping cliente → Amazon e piano di lavoro

## 1. Strategia

1. **Parent per modello base** (`AMU2D1005`), tema `FORMATO/COLORE`; child = ogni riga cliente. *(alternativa: parent per modello-colore, tema `FORMATO` — vedi decisioni aperte)*
2. **Output = copia di `SHOES.xlsm`** con il foglio `Modello` riempito dalla riga 8 (riga 1 settings e validazioni preservate). In più, un `.txt` tab-delimitato dello stesso foglio e un report CSV di controllo (campi mancanti, valori non in lista).
3. Tutto ciò che non arriva dal cliente viene da un **file di default/lookup** modificabile senza toccare il codice (`config/mapping.yaml` o simile): default per categoria, tabelle di traduzione valori, testi template per bullet/descrizione.
4. Validazione prima di scrivere: ogni valore destinato a un campo con lista chiusa viene controllato contro `Valori validi`; scarti nel report, non nel file.

## 2. Mapping campo per campo

Legenda origine: **C** = colonna cliente · **D** = default/config · **G** = generato · **P/C** = valorizzato su Parent / Child / entrambi

### Identità e variazioni
| Col | Campo Amazon | Origine | Regola | P/C |
|---|---|---|---|---|
| A | `contribution_sku` | C `sku` / G | child: `sku`; parent: modello base (`AMU2D1005`) | P,C |
| B | `product_type` | D | `SHOES` | P,C |
| C | `::record_action` | D | vuoto (= Crea o sostituisci) | P,C |
| D | `parentage_level` | G | `Articolo parent` / `Bambino` | P,C |
| E | `child_parent_sku_relationship.parent_sku` | G | SKU del parent | C |
| F | `variation_theme` | D | `FORMATO/COLORE` | P,C |
| G | `item_name` | C `name` | parent: titolo senza colore finale (opzionale); child: `name` così com'è | P,C |
| I | `brand` | C `brand` | | P,C |
| J | `product_id_type` | D | `EAN` | C |
| K | `product_id_value` | C `gtin` | come testo (preservare zeri) | C |
| Q | `model_number` | G | modello base | P,C |
| R | `model_name` | G | modello base | P,C |
| S | `manufacturer` | C `brand` | | P,C |
| L | `recommended_browse_nodes#1` | D per categoria+genere | Sneakers U → `700704031`; Sneakers D → `700832031`; Stivaletti → vuoto | P,C |

### Immagini
| Col | Campo | Origine | P/C |
|---|---|---|---|
| T | `main_product_image_locator` | C `image_url_1` | P,C |
| U–X | `other_product_image_locator_1…4` | C `image_url_2…5` | P,C |
| AC | `swatch_product_image_locator` | C `image_url_1` (opzionale) | C |

### Dettagli prodotto
| Col | Campo | Origine | Regola | P/C |
|---|---|---|---|---|
| AJ | `product_description` | G | template: `{name}. Calzatura {categoria} {genere} Armata di Mare con tomaia in {composizione}, chiusura {chiusura}, punta {punta}. …` | P,C |
| AK–AO | `bullet_point#1…5` | G | 1 "Tomaia in Pelle Sintetica" · 2 "Chiusura {…}" · 3 "Punta rotonda" · 4 feature estratta dal titolo (es. "Soletta rimovibile in Memory Foam") · 5 "Taglia EU {size}" (solo child) | P,C |
| AP | `generic_keyword` | G | es. `sneakers uomo casual armata di mare` | P,C |
| AV | `lifestyle` | D | `Casual` | P,C |
| AW | `style` | D per categoria | Sneakers → `Sneaker`; Stivaletti → `Scarpa bassa`?? (**aperto**) | P,C |
| AX | `target_gender` | C `morphogender` | Uomo→`Maschio`, Donna→`Femmina` | P,C |
| AY | `age_range_description` | D | `Adulto` | P,C |
| BB | `number_of_items` | D | `1` | C |
| BF | `water_resistance_level` | D | `Non resistente all'acqua` | P,C |
| BI | `color.standardized_values` | C `color_normalized` | lookup: Cachi→`Verde` (**aperto**), resto invariato | C |
| BJ | `color.value` | C `color` | | C |
| BK | `footwear_size.size_system` | D | `Sistema Taglie Calzature EU` | C |
| BL | `footwear_size.age_group` | D | `Adulto` | C |
| BM | `footwear_size.gender` | C `morphogender` | `Uomo`/`Donna` | C |
| BN | `footwear_size.size_class` | D | `Numero` | C |
| BO | `footwear_size.width` | D | `Media` | C |
| BP | `footwear_size.size` | C `size` | come testo `40` | C |
| CJ | `shaft.height` | D per categoria | Sneakers → `Alla caviglia`; Stivaletti → `Alla caviglia` | P,C |
| CL | `sole_material` | D | `Gomma sintetica` (o `TPR` come precompilato) | P,C |
| CN | `toe_style` | C `shoe_tip_type` | `Punta rotonda` → invariato | P,C |
| CP | `leather_type` | C `composition` | `Pelle Sintetica` | P,C |
| CR | `height_map` | D per categoria | Sneakers → `A collo basso`; Stivaletti → `A collo alto` | P,C |
| EE | `seasons` | D | `Autunno`/`Inverno` (collezione AW26) | P,C |
| EL | `closure.type` | C `closure_type` | Con Lacci→`Stringata`, Con zip→`Cerniera`, Da infilare→`Pull on` | P,C |
| EN | `shoe_type` | D per categoria | Sneakers → `Scarpa da ginnastica`; Stivaletti → vuoto | P,C |
| FI | `outer.material#1` | C `composition` | Pelle Sintetica → `Pelle sintetica` | P,C |
| ID | `inner.material` | D | `Sintetico` (lista) o `Tessuto` (precompilato) | P,C |

### Offerta
| Col | Campo | Origine | Regola | P/C |
|---|---|---|---|---|
| FO | `condition_type` | D | `Nuovo` | C |
| FQ | `list_price.value_with_tax` | C `manufacturer_recommended_price` | | C |
| GP | `fulfillment_availability.quantity` | C `stock` | intero | C |
| GT | `purchasable_offer.our_price…value_with_tax` | C `selling_price` | | C |
| GO, HC | canale evasione, modello spedizione | D | vuoti (gestito dal venditore, modello predefinito) | C |

### Spedizione
| Col | Campo | Origine | Regola | P/C |
|---|---|---|---|---|
| HD/HE | lunghezza + unità | D | `33` / `Centimetri` (**da confermare**) | C |
| HF/HG | larghezza + unità | D | `22` / `Centimetri` | C |
| HH/HI | altezza + unità | D | `12` / `Centimetri` | C |
| HJ/HK | peso + unità | D | `1.2` / `Chilogrammi` | C |

### Conformità e sicurezza
| Col | Campo | Origine | Regola | P/C |
|---|---|---|---|---|
| HL | `country_of_origin` | C `manufacturing_country` / D | Paese di produzione del cliente (es. `China` → `Cina`); se assente usa il default `Cina` | P,C |
| HM | `batteries_required` | D | `No` | P,C |
| JN | `dsa_responsible_party_address` | C `manufacturer_information` | estrarre email con regex | P,C |
| KO | `gpsr_manufacturer_email` | C `manufacturer_information` | idem | P,C |
| KU | `compliance_upper_material` | D | `synthetic_faux_leather` | P,C |
| LC | `compliance_shoe_type` | D per categoria | Sneakers → `gym_shoe`; Stivaletti → `walking_shoe` (**aperto**) | P,C |
| LG | `compliance_sole_material` | D | `rubber` | P,C |
| LH | `compliance_toe_style` | D | `other` | P,C |
| LI | `compliance_age_range` | C `morphogender` | Uomo→`men`, Donna→`women` | P,C |
| LM | `compliance_shoes_securing_method` | C `closure_type` | Con Lacci→`Con lacci`, Con zip→`Cerniera`, Da infilare→`Slip-On` | P,C |
| LN | `compliance_insole_length` | C `size` | ≤ 37 → `Entro 24CM`, altrimenti `Oltre 24 CM` | C |

### Colonne cliente ignorate
`category` (usata solo per i default), `tax_rate_percentage`, `variation_type`, `is_variation`, `price_justification_category_list`, `reference_price_justification`, `shoe_size_it` (duplicato di `size`) e tutte le 89 colonne vuote.

## 3. Decisioni aperte (da chiudere col cliente)

| # | Domanda | Opzioni | Impatto |
|---|---|---|---|
| 1 | Parent per modello base o per modello-colore? | `FORMATO/COLORE` vs `FORMATO` | struttura famiglie, SKU parent |
| 2 | Paese di origine | Cina (precompilato) / altro | obbligatorio |
| 3 | Dimensioni e peso collo | default proposti / dati reali | condizionale ma richiesto |
| 4 | Testi: bullet e descrizione generati da template vanno bene? | sì / il cliente fornisce testi | qualità scheda |
| 5 | `style` per stivaletti | nessun valore adatto in lista → `Scarpa bassa`? `Low-Top`? vuoto? | condizionale |
| 6 | Mappa colore per Khaki/Cachi | `Verde` / `Beige` | filtri colore Amazon |
| 7 | Browse node stivaletti | vuoto / chiedere template con nodo corretto | visibilità categoria |
| 8 | Righe con stock 0 | includere (offerta non disponibile) / escludere | 15 righe |
| 9 | SKU parent | modello base nudo (`AMU2D1005`) o con suffisso (`AMU2D1005-PARENT`) | evitare collisioni con SKU esistenti |
| 10 | Prezzo: solo `our_price` = 54.99 con `list_price` = 94.99, oppure usare anche `discounted_price`? | | come appare lo sconto |

## 4. Piano di implementazione

1. **`config/`** — default e lookup in un file dati (YAML/JSON): default per categoria (sneakers/stivaletti), traduzioni valori, template testi, dimensioni collo.
2. **`convert.py`** — lettura cliente → normalizzazione righe → raggruppamento parent → costruzione dizionario `{campo_amazon: valore}` per ogni riga → scrittura.
3. **Writer xlsm** — apre `SHOES.xlsm` con `keep_vba=True`, individua le colonne tramite la riga 5 (nome tecnico, non la posizione), scrive dalla riga 8, salva in `output/`. Writer TSV come secondario.
4. **Validatore** — confronta ogni valore con `Valori validi`; segnala obbligatori vuoti; output `output/report.csv`.
5. **Test** — prima esecuzione su 2 modelli (1 sneaker uomo, 1 stivaletto donna) → file da 16 righe per il test consigliato da Amazon (≤ 15 prodotti).
6. Dopo il feedback del report di elaborazione Amazon, correggere config e rilanciare su tutto.
