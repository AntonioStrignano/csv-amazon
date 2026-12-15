# Campi Amazon — SHOES.xlsm (foglio Modello)

- colonne totali: 340
- obbligatori (da Definizioni dati): 85
- campi con Definizioni dati non presenti nel Modello: 0

Colonne: Col = lettera nel foglio Modello; Precompilato = riga 8 (valori già inseriti da Amazon/cliente).

| Col | Gruppo | Etichetta | Campo | Obbl. | Esempio | Precompilato | Valori validi |
|---|---|---|---|---|---|---|---|
| A | Identità dell'offerta | SKU | `contribution_sku#1.value` | Obbligatorio | ABC123 |  |  |
| B | Identità dell'offerta | Tipo di prodotto | `product_type#1.value` | Obbligatorio | ACCESSORIO | SHOES | (1) SHOES |
| C | Identità dell'offerta | Azione sull’offerta | `::record_action` | Facoltativo | (Impostazione predefinita) Crea o sosti… |  | (3) Crea o sostituisci (aggiornamento completo); Modifica (aggiornamento parziale); Elimina |
| D | Variazioni | Livello di parentela | `parentage_level[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Articolo parent |  | (2) Articolo parent; Bambino |
| E | Variazioni | SKU (codice identificativo magazzino) articolo Parent (principale) | `child_parent_sku_relationship[marketplace_id=APJ6JRA9NG5V4]#1.parent_sku` | Obbligatorio a determinate condizioni | ABC123 |  |  |
| F | Variazioni | Variazone del Tema del Nome | `variation_theme#1.name` | Obbligatorio a determinate condizioni | TAGLIA_NOME/COLORE_NOME |  | (12) COLOR/SIZE/NUMBER_OF_ITEMS; COLORE; COLORE/NUMERO_DI_ARTICOLI; DIMENSIONE/NUMERO_DI_ARTICOLI; FORMATO; FORMATO/COLORE; NOME_SQUADRA/DIMENSIONI; NOME_SQUAD… |
| G | Identità prodotto | Nome dell’articolo | `item_name[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio | Vitigno toscano tela dipinta a mano |  |  |
| H | Identità prodotto | Caratteristiche principali articolo | `title_differentiation[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Materiale traspirante |  |  |
| I | Identità prodotto | Nome del marchio | `brand[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Sony | Armata di Mare | (2) Armata di Mare; MARINA GALANTI |
| J | Identità prodotto | Tipo ID di prodotto | `amzn1.volt.ca.product_id_type` | Obbligatorio | UPC |  | (6) EAN; GTIN; MINSAN; UPC; ASIN; Esenzione GTIN |
| K | Identità prodotto | ID prodotto | `amzn1.volt.ca.product_id_value` | Obbligatorio a determinate condizioni | 714532191586 |  |  |
| L | Identità prodotto | Nodi di navigazione consigliati | `recommended_browse_nodes[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Sport e tempo libero |  | (12) Moda > Bambini e ragazzi > Scarpe > Sneaker e scarpe sportive > Scarpe sportive (700583031); Moda > Uomo > Scarpe > Scarpe da barca (700750031); Moda > Do… |
| M | Identità prodotto | Nodi di navigazione consigliati | `recommended_browse_nodes[marketplace_id=APJ6JRA9NG5V4]#2.value` |  | Sport e tempo libero |  | (12) Moda > Bambini e ragazzi > Scarpe > Sneaker e scarpe sportive > Scarpe sportive (700583031); Moda > Uomo > Scarpe > Scarpe da barca (700750031); Moda > Do… |
| N | Identità prodotto | Nodi di navigazione consigliati | `recommended_browse_nodes[marketplace_id=APJ6JRA9NG5V4]#3.value` |  | Sport e tempo libero |  | (12) Moda > Bambini e ragazzi > Scarpe > Sneaker e scarpe sportive > Scarpe sportive (700583031); Moda > Uomo > Scarpe > Scarpe da barca (700750031); Moda > Do… |
| O | Identità prodotto | Nodi di navigazione consigliati | `recommended_browse_nodes[marketplace_id=APJ6JRA9NG5V4]#4.value` |  | Sport e tempo libero |  | (12) Moda > Bambini e ragazzi > Scarpe > Sneaker e scarpe sportive > Scarpe sportive (700583031); Moda > Uomo > Scarpe > Scarpe da barca (700750031); Moda > Do… |
| P | Identità prodotto | Nodi di navigazione consigliati | `recommended_browse_nodes[marketplace_id=APJ6JRA9NG5V4]#5.value` |  | Sport e tempo libero |  | (12) Moda > Bambini e ragazzi > Scarpe > Sneaker e scarpe sportive > Scarpe sportive (700583031); Moda > Uomo > Scarpe > Scarpe da barca (700750031); Moda > Do… |
| Q | Identità prodotto | Numero di modello | `model_number[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | RXZER23 | AMU W24M601 |  |
| R | Identità prodotto | Nome del modello | `model_name[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | MacBook Pro | AMU W24M601 |  |
| S | Identità prodotto | Produttore | `manufacturer[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Nike, Procter & Gamble | Armata di Mare |  |
| T | Immagini | URL immagine principale | `main_product_image_locator[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| U | Immagini | URL altra immagine | `other_product_image_locator_1[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| V | Immagini | URL altra immagine | `other_product_image_locator_2[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| W | Immagini | URL altra immagine | `other_product_image_locator_3[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| X | Immagini | URL altra immagine | `other_product_image_locator_4[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| Y | Immagini | URL altra immagine | `other_product_image_locator_5[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| Z | Immagini | URL altra immagine | `other_product_image_locator_6[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| AA | Immagini | URL altra immagine | `other_product_image_locator_7[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| AB | Immagini | URL altra immagine | `other_product_image_locator_8[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| AC | Immagini | URL immagine campione | `swatch_product_image_locator[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| AD | Immagini | Posizione dell'immagine di sicurezza del prodotto | `image_locator_ps01[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| AE | Immagini | Posizione dell'immagine di sicurezza del prodotto | `image_locator_ps02[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| AF | Immagini | Posizione dell'immagine di sicurezza del prodotto | `image_locator_ps03[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| AG | Immagini | Posizione dell'immagine di sicurezza del prodotto | `image_locator_ps04[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| AH | Immagini | Posizione dell'immagine di sicurezza del prodotto | `image_locator_ps05[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| AI | Immagini | Posizione dell'immagine di sicurezza del prodotto | `image_locator_ps06[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| AJ | Dettagli prodotto | Descrizione del prodotto | `product_description[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio | Questo splendido pezzo di decorazione d… |  |  |
| AK | Dettagli prodotto | Punto elenco | `bullet_point[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio | Disegno floreale con motivi floreali |  |  |
| AL | Dettagli prodotto | Punto elenco | `bullet_point[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#2.value` |  | Disegno floreale con motivi floreali |  |  |
| AM | Dettagli prodotto | Punto elenco | `bullet_point[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#3.value` |  | Disegno floreale con motivi floreali |  |  |
| AN | Dettagli prodotto | Punto elenco | `bullet_point[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#4.value` |  | Disegno floreale con motivi floreali |  |  |
| AO | Dettagli prodotto | Punto elenco | `bullet_point[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#5.value` |  | Disegno floreale con motivi floreali |  |  |
| AP | Dettagli prodotto | Chiavi di ricerca | `generic_keyword[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Calzature per sport acquatici; Derek Ro… |  |  |
| AQ | Dettagli prodotto | Funzioni speciali | `special_feature[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Consigliato | Lavabile in lavastoviglie |  | (52) Aderenza in tutte le condizioni meteorologiche; Antimicrobico; Asciugatura rapida; Aumento Altezza Nascosto; Con ruote; Cristallo; Dissipativo statico; El… |
| AR | Dettagli prodotto | Funzioni speciali | `special_feature[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#2.value` |  | Lavabile in lavastoviglie |  | (52) Aderenza in tutte le condizioni meteorologiche; Antimicrobico; Asciugatura rapida; Aumento Altezza Nascosto; Con ruote; Cristallo; Dissipativo statico; El… |
| AS | Dettagli prodotto | Funzioni speciali | `special_feature[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#3.value` |  | Lavabile in lavastoviglie |  | (52) Aderenza in tutte le condizioni meteorologiche; Antimicrobico; Asciugatura rapida; Aumento Altezza Nascosto; Con ruote; Cristallo; Dissipativo statico; El… |
| AT | Dettagli prodotto | Funzioni speciali | `special_feature[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#4.value` |  | Lavabile in lavastoviglie |  | (52) Aderenza in tutte le condizioni meteorologiche; Antimicrobico; Asciugatura rapida; Aumento Altezza Nascosto; Con ruote; Cristallo; Dissipativo statico; El… |
| AU | Dettagli prodotto | Funzioni speciali | `special_feature[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#5.value` |  | Lavabile in lavastoviglie |  | (52) Aderenza in tutte le condizioni meteorologiche; Antimicrobico; Asciugatura rapida; Aumento Altezza Nascosto; Con ruote; Cristallo; Dissipativo statico; El… |
| AV | Dettagli prodotto | Lifestyle | `lifestyle[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Atletico, business, business casual, ut… | Casual | (6) Casual; Casual da ufficio; Club; Comfort; Formale; Sera |
| AW | Dettagli prodotto | Stile | `style[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Balletto, Zoccoli | Scarpa bassa | (29) Brogue; Ciabatta; Derby; Espadrillas; High-Top; Low-Top; Mary Jane; Mid-Top; … |
| AX | Dettagli prodotto | Sesso a cui è destinato | `target_gender[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Femmina | Maschio | (3) Femmina; Maschio; Unisex |
| AY | Dettagli prodotto | Descrizione della fascia di età | `age_range_description[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Adulto | Adulto | (3) Adulto; Bebè; Ragazzo |
| AZ | Dettagli prodotto | Materiale | `material[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Pelle di vitello, Pelle verniciata, Tela |  | (29) Biancheria; Camoscio; Canapa; Cavo avvolto; cloruro di polivinile; cotone; ecopelle; EVA; … |
| BA | Dettagli prodotto | Imbottitura | `lining_description[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Consigliato | Tessuto, pelle, lana |  | (16) Cachemire; Cotone; Finta pelle; Finta pelle scamosciata; Gomma naturale; Gomma sintetica; Lana; Nylon; … |
| BB | Dettagli prodotto | Numero di articoli | `number_of_items[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | 5 |  |  |
| BC | Dettagli prodotto | Tipo di spalline | `strap_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Cinturino alla caviglia | Alla caviglia | (5) A T; Alla caviglia; Infradito; Slingback; Sulle punte |
| BD | Dettagli prodotto | Tipo di spalline | `strap_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#2.value` |  | Cinturino alla caviglia |  | (5) A T; Alla caviglia; Infradito; Slingback; Sulle punte |
| BE | Dettagli prodotto | Tipo di spalline | `strap_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#3.value` |  | Cinturino alla caviglia |  | (5) A T; Alla caviglia; Infradito; Slingback; Sulle punte |
| BF | Dettagli prodotto | Livello di resistenza all'acqua | `water_resistance_level[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Impermeabile, Non resistente all'acqua | Non resistente all'acqua | (5) Idrorepellente; Impermeabile; Non resistente all'acqua; Resistente all'acqua; Resistente all'umidità |
| BG | Dettagli prodotto | Personaggio soggetto | `subject_character[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Consigliato | Batman |  |  |
| BH | Dettagli prodotto | Taglie speciali | `special_size_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Petite |  | (4) Bambino grande; Bambino piccolo; Bimbo; Prima infanzia |
| BI | Dettagli prodotto | Mappa dei colori | `color[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.standardized_values#1` | Obbligatorio a determinate condizioni | Rosso |  | (21) Arancione; Argento; Beige; Bianco; Bianco sporco; Blu; Bronzo; Chiaro; … |
| BJ | Dettagli prodotto | Colore | `color[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Rosso |  |  |
| BK | Dettagli prodotto | Sistema delle misure delle calzature | `footwear_size[marketplace_id=APJ6JRA9NG5V4]#1.size_system` | Obbligatorio a determinate condizioni | Sistema Taglie Calzature EU |  | (1) Sistema Taglie Calzature EU |
| BL | Dettagli prodotto | Fascia di età delle calzature | `footwear_size[marketplace_id=APJ6JRA9NG5V4]#1.age_group` | Obbligatorio a determinate condizioni | Adulto, Neonato |  | (5) Adolescente; Adulto; Bambino Piccolo (2-5 anni); Bimbo (0-5 anni); Neonato |
| BM | Dettagli prodotto | Genere della calzatura | `footwear_size[marketplace_id=APJ6JRA9NG5V4]#1.gender` | Obbligatorio a determinate condizioni | Uomo, Donna |  | (2) Donna; Uomo |
| BN | Dettagli prodotto | Classe di misura della calzatura | `footwear_size[marketplace_id=APJ6JRA9NG5V4]#1.size_class` | Obbligatorio a determinate condizioni | Numero |  | (8) Età; Età (range); Misurazione; Misurazione (range); Numero; Numero (range); Testo; Testo (range) |
| BO | Dettagli prodotto | Larghezza calzatura | `footwear_size[marketplace_id=APJ6JRA9NG5V4]#1.width` | Obbligatorio a determinate condizioni | Normale, Stretta, Larga |  | (9) 3X-Stretta; XX-Stretta; X-Stretta; Stretta; Media; Larga; X-Larga; XX-Larga; … |
| BP | Dettagli prodotto | Misura calzatura | `footwear_size[marketplace_id=APJ6JRA9NG5V4]#1.size` | Obbligatorio a determinate condizioni | 37, 38.5, 43, Medium, 9 mesi |  | (373) 0; 0 mesi; 0.5; 1; 1.5; 2; 2 anni; 2.5; … |
| BQ | Dettagli prodotto | Misura della calzatura fino a misura | `footwear_size[marketplace_id=APJ6JRA9NG5V4]#1.to_size` | Obbligatorio a determinate condizioni | 37, 38.5, 43, Medium, 9 mesi |  | (373) 0; 0 mesi; 0.5; 1; 1.5; 2; 2 anni; 2.5; … |
| BR | Dettagli prodotto | Sistema delle misure delle calzature | `footwear_size[marketplace_id=APJ6JRA9NG5V4]#2.size_system` |  | Sistema Taglie Calzature EU |  | (1) Sistema Taglie Calzature EU |
| BS | Dettagli prodotto | Fascia di età delle calzature | `footwear_size[marketplace_id=APJ6JRA9NG5V4]#2.age_group` |  | Adulto, Neonato |  | (5) Adolescente; Adulto; Bambino Piccolo (2-5 anni); Bimbo (0-5 anni); Neonato |
| BT | Dettagli prodotto | Genere della calzatura | `footwear_size[marketplace_id=APJ6JRA9NG5V4]#2.gender` |  | Uomo, Donna |  | (2) Donna; Uomo |
| BU | Dettagli prodotto | Classe di misura della calzatura | `footwear_size[marketplace_id=APJ6JRA9NG5V4]#2.size_class` |  | Numero |  | (8) Età; Età (range); Misurazione; Misurazione (range); Numero; Numero (range); Testo; Testo (range) |
| BV | Dettagli prodotto | Larghezza calzatura | `footwear_size[marketplace_id=APJ6JRA9NG5V4]#2.width` |  | Normale, Stretta, Larga |  | (9) 3X-Stretta; XX-Stretta; X-Stretta; Stretta; Media; Larga; X-Larga; XX-Larga; … |
| BW | Dettagli prodotto | Misura calzatura | `footwear_size[marketplace_id=APJ6JRA9NG5V4]#2.size` |  | 37, 38.5, 43, Medium, 9 mesi |  | (373) 0; 0 mesi; 0.5; 1; 1.5; 2; 2 anni; 2.5; … |
| BX | Dettagli prodotto | Misura della calzatura fino a misura | `footwear_size[marketplace_id=APJ6JRA9NG5V4]#2.to_size` |  | 37, 38.5, 43, Medium, 9 mesi |  | (373) 0; 0 mesi; 0.5; 1; 1.5; 2; 2 anni; 2.5; … |
| BY | Dettagli prodotto | Occasione | `occasion_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Consigliato | Anniversario, compleanno, matrimonio, p… |  | (19) Anniversario; Baby Shower; Ballo studentesco e rimpatriata scolastica; Capodanno; Compleanno; Festa del papà; Festa della mamma; Fidanzamento; … |
| BZ | Dettagli prodotto | Occasione | `occasion_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#2.value` |  | Anniversario, compleanno, matrimonio, p… |  | (19) Anniversario; Baby Shower; Ballo studentesco e rimpatriata scolastica; Capodanno; Compleanno; Festa del papà; Festa della mamma; Fidanzamento; … |
| CA | Dettagli prodotto | Occasione | `occasion_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#3.value` |  | Anniversario, compleanno, matrimonio, p… |  | (19) Anniversario; Baby Shower; Ballo studentesco e rimpatriata scolastica; Capodanno; Compleanno; Festa del papà; Festa della mamma; Fidanzamento; … |
| CB | Dettagli prodotto | Occasione | `occasion_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#4.value` |  | Anniversario, compleanno, matrimonio, p… |  | (19) Anniversario; Baby Shower; Ballo studentesco e rimpatriata scolastica; Capodanno; Compleanno; Festa del papà; Festa della mamma; Fidanzamento; … |
| CC | Dettagli prodotto | Occasione | `occasion_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#5.value` |  | Anniversario, compleanno, matrimonio, p… |  | (19) Anniversario; Baby Shower; Ballo studentesco e rimpatriata scolastica; Capodanno; Compleanno; Festa del papà; Festa della mamma; Fidanzamento; … |
| CD | Dettagli prodotto | Numero Di Parte | `part_number[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | RIV001 |  |  |
| CE | Dettagli prodotto | Tema | `theme[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Consigliato | Sportivo |  | (34) Amore; Anatomia umana; Animale; Anime; Arcobaleno; Botanico; Campeggio; Cibo; … |
| CF | Dettagli prodotto | Tema | `theme[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#2.value` |  | Sportivo |  | (34) Amore; Anatomia umana; Animale; Anime; Arcobaleno; Botanico; Campeggio; Cibo; … |
| CG | Dettagli prodotto | Tema | `theme[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#3.value` |  | Sportivo |  | (34) Amore; Anatomia umana; Animale; Anime; Arcobaleno; Botanico; Campeggio; Cibo; … |
| CH | Dettagli prodotto | Tema | `theme[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#4.value` |  | Sportivo |  | (34) Amore; Anatomia umana; Animale; Anime; Arcobaleno; Botanico; Campeggio; Cibo; … |
| CI | Dettagli prodotto | Tema | `theme[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#5.value` |  | Sportivo |  | (34) Amore; Anatomia umana; Animale; Anime; Arcobaleno; Botanico; Campeggio; Cibo; … |
| CJ | Dettagli prodotto | Altezza asta | `shaft[marketplace_id=APJ6JRA9NG5V4]#1.height[language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | 3, 10,75 | Alla caviglia | (4) Al ginocchio; Alla caviglia; Altezza polpaccio; Sopra il ginocchio |
| CK | Dettagli prodotto | Unità di misura altezza albero | `shaft[marketplace_id=APJ6JRA9NG5V4]#1.height[language_tag=it_IT]#1.unit` | Facoltativo | pollici, centimetri |  | (2) Centimetri; Pollici |
| CL | Dettagli prodotto | Materiale della suola | `sole_material[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Pelle e gomma | TPR | (12) EVA; Gomma; Gomma sintetica; Legno; Luta; Nylon; Pelle; Poliuretano; … |
| CM | Dettagli prodotto | Correzione della pronazione | `pronation_correction[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Neutro |  | (3) Iperpronazione; Pronazione Neutra; Supinazione |
| CN | Dettagli prodotto | Stile della punta | `toe_style[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | A punta, in acciaio, in gomma |  | (17) A coda di rondine; A punta; Aperte in punta; Plain toe; Punta a mandorla; Punta aperta; Punta bombata; Punta chiusa; … |
| CO | Dettagli prodotto | Raccomandazione di superficie | `surface_recommendation[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | In casa |  | (10) In casa; Multi Terreno; Pedana mobile; Pista; Strada; Tappeto erboso; Terreno duro; Terreno morbido; … |
| CP | Dettagli prodotto | Tipo di pelle | `leather_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Nabuk, pelle verniciata, pelle scamosci… | Pelle Sintetica |  |
| CQ | Dettagli prodotto | Tipo di arco | `arch_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Arco plantare alto, Arco plantare basso |  | (3) Arco plantare alto; Arco plantare basso; Arco plantare medio |
| CR | Dettagli prodotto | Altezza collo | `height_map[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Sopra la caviglia, sotto la caviglia, a… | A collo basso | (3) A collo alto; A collo basso; A collo medio |
| CS | Dettagli prodotto | Motivo | `pattern[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Floreale, geometrico, a pois |  | (16) A pois; A righe; A scacchi; Animalier; Floreale; Geometrico; Mimetico; Moiré; … |
| CT | Dettagli prodotto | Conteggio di unità | `unit_count[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | 5 |  |  |
| CU | Dettagli prodotto | Tipo di conteggio unità | `unit_count[marketplace_id=APJ6JRA9NG5V4]#1.type[language_tag=it_IT].value` | Facoltativo | Ciascuno |  |  |
| CV | Dettagli prodotto | Data di lancio del sito del prodotto | `product_site_launch_date[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | 2017-07-20 |  |  |
| CW | Dettagli prodotto | Usi specifici per il prodotto | `specific_uses_for_product[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Consigliato | Levigazione a secco, Personale, Busines… |  | (13) Arrampicata; Campeggio; Danza; Escursionismo; Giardinaggio; Industriale; Maternità; Medico; … |
| CX | Dettagli prodotto | Usi specifici per il prodotto | `specific_uses_for_product[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#2.value` |  | Levigazione a secco, Personale, Busines… |  | (13) Arrampicata; Campeggio; Danza; Escursionismo; Giardinaggio; Industriale; Maternità; Medico; … |
| CY | Dettagli prodotto | Usi specifici per il prodotto | `specific_uses_for_product[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#3.value` |  | Levigazione a secco, Personale, Busines… |  | (13) Arrampicata; Campeggio; Danza; Escursionismo; Giardinaggio; Industriale; Maternità; Medico; … |
| CZ | Dettagli prodotto | Usi specifici per il prodotto | `specific_uses_for_product[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#4.value` |  | Levigazione a secco, Personale, Busines… |  | (13) Arrampicata; Campeggio; Danza; Escursionismo; Giardinaggio; Industriale; Maternità; Medico; … |
| DA | Dettagli prodotto | Usi specifici per il prodotto | `specific_uses_for_product[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#5.value` |  | Levigazione a secco, Personale, Busines… |  | (13) Arrampicata; Campeggio; Danza; Escursionismo; Giardinaggio; Industriale; Maternità; Medico; … |
| DB | Dettagli prodotto | Tipo di sport | `sport_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Consigliato | Snowboard, pallacanestro |  | (55) Allenamento incrociato; Alpinismo; Arti marziali; Arti marziali miste; Automobilismo; Badminton; Baseball; Bowling; … |
| DC | Dettagli prodotto | Tipo di sport | `sport_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#2.value` |  | Snowboard, pallacanestro |  | (55) Allenamento incrociato; Alpinismo; Arti marziali; Arti marziali miste; Automobilismo; Badminton; Baseball; Bowling; … |
| DD | Dettagli prodotto | Tipo di sport | `sport_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#3.value` |  | Snowboard, pallacanestro |  | (55) Allenamento incrociato; Alpinismo; Arti marziali; Arti marziali miste; Automobilismo; Badminton; Baseball; Bowling; … |
| DE | Dettagli prodotto | Nome Lega | `league_name[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | NBA |  | (48) Altre squadre di calcio; Calcio francese; Calcio inglese; Calcio italiano; Calcio spagnolo; Calcio tedesco; Campionato di baseball giapponese; Campionato … |
| DF | Dettagli prodotto | Nome Lega | `league_name[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#2.value` |  | NBA |  | (48) Altre squadre di calcio; Calcio francese; Calcio inglese; Calcio italiano; Calcio spagnolo; Calcio tedesco; Campionato di baseball giapponese; Campionato … |
| DG | Dettagli prodotto | Nome Lega | `league_name[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#3.value` |  | NBA |  | (48) Altre squadre di calcio; Calcio francese; Calcio inglese; Calcio italiano; Calcio spagnolo; Calcio tedesco; Campionato di baseball giapponese; Campionato … |
| DH | Dettagli prodotto | Nome Lega | `league_name[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#4.value` |  | NBA |  | (48) Altre squadre di calcio; Calcio francese; Calcio inglese; Calcio italiano; Calcio spagnolo; Calcio tedesco; Campionato di baseball giapponese; Campionato … |
| DI | Dettagli prodotto | Nome Lega | `league_name[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#5.value` |  | NBA |  | (48) Altre squadre di calcio; Calcio francese; Calcio inglese; Calcio italiano; Calcio spagnolo; Calcio tedesco; Campionato di baseball giapponese; Campionato … |
| DJ | Dettagli prodotto | Nome squadra | `team_name[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Seattle Seahawks, Wisconsin Badgers |  | (1) Tennis |
| DK | Dettagli prodotto | Atleta | `athlete[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Michael Jordan, Larry Bird |  |  |
| DL | Dettagli prodotto | Materiale tacchetti | `cleat[marketplace_id=APJ6JRA9NG5V4]#1.material[language_tag=it_IT]#1.value` | Facoltativo | Tacchetti in ferro, tacchetti in gomma |  |  |
| DM | Dettagli prodotto | Caratteristica dell'ornamento | `embellishment_feature[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Consigliato | Charm, Maglia, Piume |  | (11) Arco; Con specchietti; Frangia; Glitter; Lustrino; Nappa; Perline; Piuma; … |
| DN | Dettagli prodotto | Caratteristica dell'ornamento | `embellishment_feature[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#2.value` |  | Charm, Maglia, Piume |  | (11) Arco; Con specchietti; Frangia; Glitter; Lustrino; Nappa; Perline; Piuma; … |
| DO | Dettagli prodotto | Caratteristica dell'ornamento | `embellishment_feature[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#3.value` |  | Charm, Maglia, Piume |  | (11) Arco; Con specchietti; Frangia; Glitter; Lustrino; Nappa; Perline; Piuma; … |
| DP | Dettagli prodotto | Caratteristica dell'ornamento | `embellishment_feature[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#4.value` |  | Charm, Maglia, Piume |  | (11) Arco; Con specchietti; Frangia; Glitter; Lustrino; Nappa; Perline; Piuma; … |
| DQ | Dettagli prodotto | Caratteristica dell'ornamento | `embellishment_feature[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#5.value` |  | Charm, Maglia, Piume |  | (11) Arco; Con specchietti; Frangia; Glitter; Lustrino; Nappa; Perline; Piuma; … |
| DR | Dettagli prodotto | Altezza del tacco, valore decimale | `heel[marketplace_id=APJ6JRA9NG5V4]#1.height#1.decimal_value` | Consigliato | 2 pollici, 10,5 cm |  |  |
| DS | Dettagli prodotto | Unità dell'altezza del tacco | `heel[marketplace_id=APJ6JRA9NG5V4]#1.height#1.unit` | Consigliato | Pollici, centimetri |  | (2) Centimetri; Pollici |
| DT | Dettagli prodotto | Tipo di tacco | `heel[marketplace_id=APJ6JRA9NG5V4]#1.type[language_tag=it_IT]#1.value` | Consigliato | Tacco a blocco, Tacco grosso | Senza tacco | (12) Piatto; Plateau; Senza tacco; Tacco a blocco; Tacco a cono; Tacco a virgola; Tacco alla francese; Tacco cubano; … |
| DU | Dettagli prodotto | Tipo di tacco | `heel[marketplace_id=APJ6JRA9NG5V4]#1.type[language_tag=it_IT]#2.value` |  | Tacco a blocco, Tacco grosso |  | (12) Piatto; Plateau; Senza tacco; Tacco a blocco; Tacco a cono; Tacco a virgola; Tacco alla francese; Tacco cubano; … |
| DV | Dettagli prodotto | Tipo di tacco | `heel[marketplace_id=APJ6JRA9NG5V4]#1.type[language_tag=it_IT]#3.value` |  | Tacco a blocco, Tacco grosso |  | (12) Piatto; Plateau; Senza tacco; Tacco a blocco; Tacco a cono; Tacco a virgola; Tacco alla francese; Tacco cubano; … |
| DW | Dettagli prodotto | Tipo di tacco | `heel[marketplace_id=APJ6JRA9NG5V4]#1.type[language_tag=it_IT]#4.value` |  | Tacco a blocco, Tacco grosso |  | (12) Piatto; Plateau; Senza tacco; Tacco a blocco; Tacco a cono; Tacco a virgola; Tacco alla francese; Tacco cubano; … |
| DX | Dettagli prodotto | Tacco | `heel_drop[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | 3 |  |  |
| DY | Dettagli prodotto | Unità tacco | `heel_drop[marketplace_id=APJ6JRA9NG5V4]#1.unit` | Facoltativo | Millimetri |  | (15) Picometro; Angstrom; Nanometro; Micron; Millimetri; Centimetri; Decimetri; Metri; … |
| DZ | Dettagli prodotto | Materiale soletta | `insole[marketplace_id=APJ6JRA9NG5V4]#1.material[language_tag=it_IT]#1.value` | Consigliato | Gomma |  | (14) Cotone; Etilene vinil acetato (EVA); Gomma; Lana; Nylon; Pelle; Pelle scamosciata; Pelle sintetica; … |
| EA | Dettagli prodotto | Materiale soletta | `insole[marketplace_id=APJ6JRA9NG5V4]#1.material[language_tag=it_IT]#2.value` |  | Gomma |  | (14) Cotone; Etilene vinil acetato (EVA); Gomma; Lana; Nylon; Pelle; Pelle scamosciata; Pelle sintetica; … |
| EB | Dettagli prodotto | Materiale soletta | `insole[marketplace_id=APJ6JRA9NG5V4]#1.material[language_tag=it_IT]#3.value` |  | Gomma |  | (14) Cotone; Etilene vinil acetato (EVA); Gomma; Lana; Nylon; Pelle; Pelle scamosciata; Pelle sintetica; … |
| EC | Dettagli prodotto | Materiale soletta | `insole[marketplace_id=APJ6JRA9NG5V4]#1.material[language_tag=it_IT]#4.value` |  | Gomma |  | (14) Cotone; Etilene vinil acetato (EVA); Gomma; Lana; Nylon; Pelle; Pelle scamosciata; Pelle sintetica; … |
| ED | Dettagli prodotto | Materiale soletta | `insole[marketplace_id=APJ6JRA9NG5V4]#1.material[language_tag=it_IT]#5.value` |  | Gomma |  | (14) Cotone; Etilene vinil acetato (EVA); Gomma; Lana; Nylon; Pelle; Pelle scamosciata; Pelle sintetica; … |
| EE | Dettagli prodotto | Stagioni | `seasons[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Consigliato | Autunno, Primavera |  | (5) Autunno; Estate; Inverno; Primavera; Tutte |
| EF | Dettagli prodotto | Stagioni | `seasons[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#2.value` |  | Autunno, Primavera |  | (5) Autunno; Estate; Inverno; Primavera; Tutte |
| EG | Dettagli prodotto | Stagioni | `seasons[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#3.value` |  | Autunno, Primavera |  | (5) Autunno; Estate; Inverno; Primavera; Tutte |
| EH | Dettagli prodotto | Stagioni | `seasons[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#4.value` |  | Autunno, Primavera |  | (5) Autunno; Estate; Inverno; Primavera; Tutte |
| EI | Dettagli prodotto | Stagioni | `seasons[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#5.value` |  | Autunno, Primavera |  | (5) Autunno; Estate; Inverno; Primavera; Tutte |
| EJ | Dettagli prodotto | Larghezza della scarpa | `shoe_width[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | N, M, W, XW |  | (8) 0X; L; M; N; XN; XW; XXN; XXW |
| EK | Dettagli prodotto | Unità di larghezza della scarpa | `shoe_width[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.unit` | Facoltativo | pollici, centimetri |  | (19) Uomini US; Donne US; Adulto US; Bambini US; Bambine US; Neonato Stati Uniti; Bambino Stati Uniti; Ragazzini US; … |
| EL | Dettagli prodotto | Tipo di chiusura | `closure[marketplace_id=APJ6JRA9NG5V4]#1.type[language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Fibbia | Stringata | (9) A doppio anello; A scatto; A strappo; Bottone; Bungee; Cerniera; Fibbia; Pull on; … |
| EM | Dettagli prodotto | Tipo di chiusura | `closure[marketplace_id=APJ6JRA9NG5V4]#1.type[language_tag=it_IT]#2.value` |  | Fibbia |  | (9) A doppio anello; A scatto; A strappo; Bottone; Bungee; Cerniera; Fibbia; Pull on; … |
| EN | Dettagli prodotto | Tipo di scarpa | `shoe_type[marketplace_id=APJ6JRA9NG5V4]#1.value` | Consigliato | Scarpa da ginnastica |  | (12) Ballerine; Ciabatte; Décolleté; Espadrillas; Mocassino (boat_shoe); Mocassino (loafer); Mocassino (moccasin); Oxford; … |
| EO | Dettagli prodotto | Livello di ammortizzazione | `cushioning_level[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Moderato, massimo |  | (3) Massimo; Minimo; Moderato |
| EP | Dettagli prodotto | Ammortizzazione della soletta | `insole_cushioning[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Schiuma, gel |  | (10) Ad aria; Feltro; In gel; Lattice; Montone; Neoprene; Poliuretano; Schiuma; … |
| EQ | Dettagli prodotto | Estremità lacci | `lace_ends[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Punte in plastica, annodate |  | (5) Aghetti; Annodate; Appiattite; Punte in plastica; Rimboccate |
| ER | Dettagli prodotto | Chiusura con lacci | `lace_closure[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Occhielli, ganci |  | (4) Anelli a D; Ganci; Lacci rapidi; Occhielli |
| ES | Dettagli prodotto | Tipo di cucitura | `stitching_style[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Impuntura, punto a frusta |  | (10) Cucitura alla francese; Cucitura princess; Cucitura ribattuta; Cucitura ribattuta piatta; Imbastitura; Impuntura; Punto a frusta; Punto a spina di pesce; … |
| ET | Dettagli prodotto | Numero di confezioni | `number_of_packs[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | 2 |  |  |
| EU | Dettagli prodotto | Con possibilità di regolare la scarpa | `has_shoe_adjustability[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Sì, No |  | (2) Sì; No |
| EV | Dettagli prodotto | Opinioni sulla vestibilità rispetto alla taglia | `fit_to_size_sentiment[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Veste piccolo |  | (5) Corrisponde perfettamente alla taglia; Vestibilità aderente; Vestibilità larga; Vestibilità leggermente larga; Vestibilità leggermente piccola |
| EW | Dettagli prodotto | Altezza del plateau | `footwear_platform_height[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | 3 |  |  |
| EX | Dettagli prodotto | Unità di misura dell'altezza del plateau | `footwear_platform_height[marketplace_id=APJ6JRA9NG5V4]#1.unit` | Facoltativo | Pollici |  | (15) Picometro; Angstrom; Nanometro; Micron; Millimetri; Centimetri; Decimetri; Metri; … |
| EY | Dettagli prodotto | Tipo di festività | `holiday_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Natale |  | (14) Capodanno; Diwali; Festa del papà; Festa della mamma; Festa di San Patrizio; Giorno del Ringraziamento; Giorno dell'Indipendenza; Halloween; … |
| EZ | Dettagli prodotto | Tipo di festività | `holiday_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#2.value` |  | Natale |  | (14) Capodanno; Diwali; Festa del papà; Festa della mamma; Festa di San Patrizio; Giorno del Ringraziamento; Giorno dell'Indipendenza; Halloween; … |
| FA | Dettagli prodotto | Tipo di festività | `holiday_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#3.value` |  | Natale |  | (14) Capodanno; Diwali; Festa del papà; Festa della mamma; Festa di San Patrizio; Giorno del Ringraziamento; Giorno dell'Indipendenza; Halloween; … |
| FB | Dettagli prodotto | Evento della vita | `life_event[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Anniversario |  | (21) Addio al celibato; Addio al nubilato; Anniversario; Baby Shower; Ballo di fine anno; Bar Mitzvah; Bat Mitzvah; Battesimo; … |
| FC | Dettagli prodotto | Evento della vita | `life_event[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#2.value` |  | Anniversario |  | (21) Addio al celibato; Addio al nubilato; Anniversario; Baby Shower; Ballo di fine anno; Bar Mitzvah; Bat Mitzvah; Battesimo; … |
| FD | Dettagli prodotto | Evento della vita | `life_event[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#3.value` |  | Anniversario |  | (21) Addio al celibato; Addio al nubilato; Anniversario; Baby Shower; Ballo di fine anno; Bar Mitzvah; Bat Mitzvah; Battesimo; … |
| FE | Dettagli prodotto | Livello di formalità | `formality_level[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Casual |  | (5) Business casual; Business formale; Casual; Formale; Semi formale |
| FF | Dettagli prodotto | Livello di formalità | `formality_level[marketplace_id=APJ6JRA9NG5V4]#2.value` |  | Casual |  | (5) Business casual; Business formale; Casual; Formale; Semi formale |
| FG | Dettagli prodotto | Peso dell’articolo | `item_weight[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | 30, 1.5 |  |  |
| FH | Dettagli prodotto | Unità di peso dell’articolo | `item_weight[marketplace_id=APJ6JRA9NG5V4]#1.unit` | Facoltativo | Chilogrammi, Libbre |  | (7) Chilogrammi; Milligrammi; Grammi; Once; Centesimi libbre; Libbre; Tonnellate |
| FI | Dettagli prodotto | Materiale esterno | `outer[marketplace_id=APJ6JRA9NG5V4]#1.material[language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Cotone, incudine, microfibra, pelle | Poliuretano (PU) | (30) Acrilico; Canapa; Carta; Denim; Etilene vinil acetato (EVA); Gomma; Lana; Lino; … |
| FJ | Dettagli prodotto | Materiale esterno | `outer[marketplace_id=APJ6JRA9NG5V4]#1.material[language_tag=it_IT]#2.value` |  | Cotone, incudine, microfibra, pelle |  | (30) Acrilico; Canapa; Carta; Denim; Etilene vinil acetato (EVA); Gomma; Lana; Lino; … |
| FK | Dettagli prodotto | Materiale esterno | `outer[marketplace_id=APJ6JRA9NG5V4]#1.material[language_tag=it_IT]#3.value` |  | Cotone, incudine, microfibra, pelle |  | (30) Acrilico; Canapa; Carta; Denim; Etilene vinil acetato (EVA); Gomma; Lana; Lino; … |
| FL | Dettagli prodotto | Materiale esterno | `outer[marketplace_id=APJ6JRA9NG5V4]#1.material[language_tag=it_IT]#4.value` |  | Cotone, incudine, microfibra, pelle |  | (30) Acrilico; Canapa; Carta; Denim; Etilene vinil acetato (EVA); Gomma; Lana; Lino; … |
| FM | Dettagli prodotto | Materiale esterno | `outer[marketplace_id=APJ6JRA9NG5V4]#1.material[language_tag=it_IT]#5.value` |  | Cotone, incudine, microfibra, pelle |  | (30) Acrilico; Canapa; Carta; Denim; Etilene vinil acetato (EVA); Gomma; Lana; Lino; … |
| FN | Offerta | Ignora l'offerta | `skip_offer[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Sì |  | (2) Sì; No |
| FO | Offerta | Condizione dell'articolo | `condition_type[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Nuovo |  | (5) Nuovo; Usato - Come Nuovo; Usato - Molto buono; Usato - Buono; Usato - Accettabile |
| FP | Offerta | Nota sulle condizioni dell'offerta | `condition_note[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Piccola ammaccatura nel pannello latera… |  |  |
| FQ | Offerta | Prezzo al pubblico consigliato (IVA inclusa) | `list_price[marketplace_id=APJ6JRA9NG5V4]#1.value_with_tax` | Obbligatorio a determinate condizioni | 69 |  |  |
| FR | Offerta | Codice fiscale del prodotto | `product_tax_code#1.value` | Facoltativo | A_GEN_NOTAX |  | (77) A_BABY_BIBCLOTH; A_BABY_CARSEAT; A_BABY_NAPPIES; A_BOOKS_GEN; A_BOOK_ADULT; A_BOOK_ATLAS; A_BOOK_AUDIOBOOK; A_BOOK_GLOBE; … |
| FS | Offerta | Data di uscita | `merchant_release_date[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | 2017-07-20 |  |  |
| FT | Offerta | Quantitativo massimo dell'ordine | `max_order_quantity[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | 3 |  |  |
| FU | Offerta | L'offerta può essere inviata tramite messaggio regalo | `gift_options[marketplace_id=APJ6JRA9NG5V4]#1.can_be_messaged` | Facoltativo | Sì |  | (2) Sì; No |
| FV | Offerta | È disponibile in confezione regalo | `gift_options[marketplace_id=APJ6JRA9NG5V4]#1.can_be_wrapped` | Facoltativo | Sì |  | (2) Sì; No |
| FW | Offerta | Posizione dell'immagine principale | `main_offer_image_locator[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| FX | Offerta | Altra posizione dell'immagine | `other_offer_image_locator_1[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| FY | Offerta | Altra posizione dell'immagine | `other_offer_image_locator_2[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| FZ | Offerta | Altra posizione dell'immagine | `other_offer_image_locator_3[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| GA | Offerta | Altra posizione dell'immagine | `other_offer_image_locator_4[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| GB | Offerta | Altra posizione dell'immagine | `other_offer_image_locator_5[marketplace_id=APJ6JRA9NG5V4]#1.media_location` | Facoltativo | http://www.companyname.com/images/1250.… |  |  |
| GC | Offerta | Designazione di importazione | `import_designation[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value` | Facoltativo | Made in USA, Made in USA o importati |  | (9) Importato direttamente; Zona di libero scambio; Importato; Realizzato negli Stati Uniti; Realizzato negli Stati Uniti e importato; Realizzato negli Stati U… |
| GD | Offerta | Accessori | `supplemental_condition_information[marketplace_id=APJ6JRA9NG5V4]#1.accessories` | Facoltativo | Generico |  | (4) Generico; Non applicabile; Non incluso; OEM |
| GE | Offerta | Percentuale della durata della batteria | `supplemental_condition_information[marketplace_id=APJ6JRA9NG5V4]#1.battery_life_percentage` | Facoltativo | >90% |  | (6) =<60%; >60%; >70%; >80%; >90%; Senza batteria |
| GF | Offerta | Estetica | `supplemental_condition_information[marketplace_id=APJ6JRA9NG5V4]#1.cosmetic` | Facoltativo | Nessun segno di usura |  | (6) Quasi nessun segno di utilizzo; Segni di utilizzo ben visibili; Segni leggeri di utilizzo; Segni di utilizzo moderati; Nessun segno di utilizzo; Sconosciuto |
| GG | Offerta | Caratteristiche | `supplemental_condition_information[marketplace_id=APJ6JRA9NG5V4]#1.features#1` | Facoltativo | Ristrutturazione Verde |  | (4) Con etichette; Parti ispezionate; Parti sostituite; Ricondizionamento ecologico |
| GH | Offerta | Caratteristiche | `supplemental_condition_information[marketplace_id=APJ6JRA9NG5V4]#1.features#2` |  | Ristrutturazione Verde |  | (4) Con etichette; Parti ispezionate; Parti sostituite; Ricondizionamento ecologico |
| GI | Offerta | Caratteristiche | `supplemental_condition_information[marketplace_id=APJ6JRA9NG5V4]#1.features#3` |  | Ristrutturazione Verde |  | (4) Con etichette; Parti ispezionate; Parti sostituite; Ricondizionamento ecologico |
| GJ | Offerta | Caratteristiche | `supplemental_condition_information[marketplace_id=APJ6JRA9NG5V4]#1.features#4` |  | Ristrutturazione Verde |  | (4) Con etichette; Parti ispezionate; Parti sostituite; Ricondizionamento ecologico |
| GK | Offerta | Caratteristiche | `supplemental_condition_information[marketplace_id=APJ6JRA9NG5V4]#1.features#5` |  | Ristrutturazione Verde |  | (4) Con etichette; Parti ispezionate; Parti sostituite; Ricondizionamento ecologico |
| GL | Offerta | Condizione funzionale | `supplemental_condition_information[marketplace_id=APJ6JRA9NG5V4]#1.functional_condition` | Facoltativo | Pienamente funzionante |  | (3) Completamente funzionante; Parzialmente funzionante; Sconosciuto |
| GM | Offerta | Confezionamento | `supplemental_condition_information[marketplace_id=APJ6JRA9NG5V4]#1.packaging` | Facoltativo | OEM Originale |  | (5) Amazon; Generico; Non applicabile; OEM di seconda mano; OEM originale |
| GN | Offerta | Tipo di origine | `supplemental_condition_information[marketplace_id=APJ6JRA9NG5V4]#1.source_type` | Facoltativo | Mai usato, restituito |  | (8) Così com'è; CPO; Nessun dato; Ricondizionato da Amazon; OEM ricondizionato; Ricondizionato da terzi; Restituito mai usato; Reso usato |
| GO | Offerta (IT) - (Vendita su Amazon) | Codice canale di evasione (IT) | `fulfillment_availability#1.fulfillment_channel_code` | Obbligatorio a determinate condizioni | AMAZON_NA |  | (4) 47df85c6-ab66-4e2a-807c-79e8b08178be; AMAZON_EU_VCS; Gestito dal venditore (default); Logistica di Amazon (UE) |
| GP | Offerta (IT) - (Vendita su Amazon) | Quantità (IT) | `fulfillment_availability#1.quantity` | Obbligatorio a determinate condizioni | 152 |  |  |
| GQ | Offerta (IT) - (Vendita su Amazon) | Tempo di gestione (IT) | `fulfillment_availability#1.lead_time_to_ship_max_days` | Facoltativo | 5 |  |  |
| GR | Offerta (IT) - (Vendita su Amazon) | Data di rifornimento (IT) | `fulfillment_availability#1.restock_date` | Facoltativo | 2020-05-05 |  |  |
| GS | Offerta (IT) - (Vendita su Amazon) | Inventario sempre disponibile (IT) | `fulfillment_availability#1.is_inventory_available` | Obbligatorio a determinate condizioni | Disabilitato |  | (2) Abilitato; Disabilitato |
| GT | Offerta (IT) - (Vendita su Amazon) | Prezzo EUR (Vendita su Amazon, IT) | `purchasable_offer[marketplace_id=APJ6JRA9NG5V4][audience=ALL]#1.our_price#1.schedule#1.value_with_tax` | Facoltativo | 50.00 |  | (1) Elimina offerta (Vendita su Amazon) |
| GU | Offerta (IT) - (Vendita su Amazon) | Regola di assegnazione automatica del prezzo (Vendita su Amazon, IT) | `purchasable_offer[marketplace_id=APJ6JRA9NG5V4][audience=ALL]#1.automated_pricing_merchandising_rule_plan#1.merchandising_rule.rule_id` | Facoltativo | Regola di assegnazione automatica del p… |  | (1) Competitive Price Rule by Amazon |
| GV | Offerta (IT) - (Vendita su Amazon) | Prezzo minimo consentito al venditore (Vendita su Amazon, IT) | `purchasable_offer[marketplace_id=APJ6JRA9NG5V4][audience=ALL]#1.minimum_seller_allowed_price#1.schedule#1.value_with_tax` | Facoltativo | 259.99 |  | (1) Elimina Prezzo minimo consentito al venditore (Vendita su Amazon, IT) |
| GW | Offerta (IT) - (Vendita su Amazon) | Prezzo massimo consentito al venditore (Vendita su Amazon, IT) | `purchasable_offer[marketplace_id=APJ6JRA9NG5V4][audience=ALL]#1.maximum_seller_allowed_price#1.schedule#1.value_with_tax` | Facoltativo | 259.99 |  | (1) Elimina Prezzo massimo consentito al venditore (Vendita su Amazon, IT) |
| GX | Offerta (IT) - (Vendita su Amazon) | Data di fine vendita (Vendita su Amazon, IT) | `purchasable_offer[marketplace_id=APJ6JRA9NG5V4][audience=ALL]#1.discounted_price#1.schedule#1.end_at` | Facoltativo | 2017-07-01 |  |  |
| GY | Offerta (IT) - (Vendita su Amazon) | Data di inizio della vendita (Vendita su Amazon, IT) | `purchasable_offer[marketplace_id=APJ6JRA9NG5V4][audience=ALL]#1.discounted_price#1.schedule#1.start_at` | Facoltativo | 2017-06-30 |  |  |
| GZ | Offerta (IT) - (Vendita su Amazon) | Prezzo di vendita EUR (Vendita su Amazon, IT) | `purchasable_offer[marketplace_id=APJ6JRA9NG5V4][audience=ALL]#1.discounted_price#1.schedule#1.value_with_tax` | Facoltativo | 219.99 |  |  |
| HA | Offerta (IT) - (Vendita su Amazon) | Data di inizio dell'offerta (Vendita su Amazon, IT) | `purchasable_offer[marketplace_id=APJ6JRA9NG5V4][audience=ALL]#1.start_at.value` | Facoltativo | 2017-06-30 |  |  |
| HB | Offerta (IT) - (Vendita su Amazon) | Data interruzione della vendita (Vendita su Amazon, IT) | `purchasable_offer[marketplace_id=APJ6JRA9NG5V4][audience=ALL]#1.end_at.value` | Facoltativo | 2017-07-01 |  |  |
| HC | Offerta (IT) - (Vendita su Amazon) | Modello di spedizione (IT) | `merchant_shipping_group[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Prodotti ingombranti pesanti, consegna … |  | (2) Modello Amazon predefinito; Vacanze |
| HD | Spedizione | Lunghezza della confezione dell'articolo | `item_package_dimensions[marketplace_id=APJ6JRA9NG5V4]#1.length.value` | Obbligatorio a determinate condizioni | 60.00 |  |  |
| HE | Spedizione | Unità di misura della lunghezza del package | `item_package_dimensions[marketplace_id=APJ6JRA9NG5V4]#1.length.unit` | Obbligatorio a determinate condizioni | Centimetri |  | (7) Centimetri; Centesimi pollici; Decimetri; Metri; Millimetri; Piedi; Pollici |
| HF | Spedizione | Larghezza della confezione dell'articolo | `item_package_dimensions[marketplace_id=APJ6JRA9NG5V4]#1.width.value` | Obbligatorio a determinate condizioni | 50.00 |  |  |
| HG | Spedizione | Unità di misura della larghezza della confezione | `item_package_dimensions[marketplace_id=APJ6JRA9NG5V4]#1.width.unit` | Obbligatorio a determinate condizioni | Centimetri |  | (7) Centimetri; Centesimi pollici; Decimetri; Metri; Millimetri; Piedi; Pollici |
| HH | Spedizione | Altezza della confezione dell'articolo | `item_package_dimensions[marketplace_id=APJ6JRA9NG5V4]#1.height.value` | Obbligatorio a determinate condizioni | 75.50 |  |  |
| HI | Spedizione | Unità di misura dell'altezza della confezione | `item_package_dimensions[marketplace_id=APJ6JRA9NG5V4]#1.height.unit` | Obbligatorio a determinate condizioni | Centimetri |  | (7) Centimetri; Centesimi pollici; Decimetri; Metri; Millimetri; Piedi; Pollici |
| HJ | Spedizione | Peso del collo | `item_package_weight[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | 24 |  |  |
| HK | Spedizione | Unità di misura del peso della confezione | `item_package_weight[marketplace_id=APJ6JRA9NG5V4]#1.unit` | Obbligatorio a determinate condizioni | Libbre |  | (7) Chilogrammi; Milligrammi; Grammi; Once; Centesimi libbre; Libbre; Tonnellate |
| HL | Conformità e sicurezza | Paese di origine | `country_of_origin[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio | Spagna, Regno Unito, Stati Uniti | Cina | (268) Italia; Afghanistan; Albania; Algeria; Andorra; Angola; Anguilla; Antartide; … |
| HM | Conformità e sicurezza | Le batterie sono necessarie? | `batteries_required[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Sì, No |  | (2) Sì; No |
| HN | Conformità e sicurezza | Le batterie sono incluse? | `batteries_included[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Sì, No |  | (2) Sì; No |
| HO | Conformità e sicurezza | Composizione della cella della batteria | `battery[marketplace_id=APJ6JRA9NG5V4]#1.cell_composition#1.value` | Obbligatorio a determinate condizioni | NiMH, Ioni di litio |  | (10) Alcalino; Acido di piombo; Ioni di litio; Metallo al litio; Polimero di litio; NiCAD; NiMH; Diversa da quelle elencate; … |
| HP | Conformità e sicurezza | Composizione della batteria diversa da quelle elencate | `battery[marketplace_id=APJ6JRA9NG5V4]#1.cell_composition_other_than_listed[language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Ossido d'argento (Ag2O) |  |  |
| HQ | Conformità e sicurezza | Codice IEC della batteria | `battery[marketplace_id=APJ6JRA9NG5V4]#1.iec_code#1.value` | Facoltativo | CR2320 |  | (96) 2cr5; 2cr11108_2cr1_3n; 2r10; 3lr12; 3lr50; 3r8; 3r12; 3r20; … |
| HR | Conformità e sicurezza | Peso della batteria | `battery[marketplace_id=APJ6JRA9NG5V4]#1.weight#1.value` | Obbligatorio a determinate condizioni | 2.5 |  |  |
| HS | Conformità e sicurezza | Unità di peso della batteria | `battery[marketplace_id=APJ6JRA9NG5V4]#1.weight#1.unit` | Obbligatorio a determinate condizioni | Grammi |  | (5) Chilogrammi; Grammi; Libbre; Milligrammi; Once |
| HT | Conformità e sicurezza | Numero di batterie | `num_batteries[marketplace_id=APJ6JRA9NG5V4]#1.quantity` | Obbligatorio a determinate condizioni | 1, 4 |  |  |
| HU | Conformità e sicurezza | Tipo di batteria | `num_batteries[marketplace_id=APJ6JRA9NG5V4]#1.type` | Obbligatorio a determinate condizioni | 12V |  | (9) 9V; 12V; A; AA; AAA; AAAA; Batteria non standard; C; … |
| HV | Conformità e sicurezza | Numero di celle al metallo al litio | `number_of_lithium_metal_cells[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | 1, 3 |  |  |
| HW | Conformità e sicurezza | Numero di celle agli ioni di litio | `number_of_lithium_ion_cells[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | 1, 3 |  |  |
| HX | Conformità e sicurezza | Contenuto energetico batteria al litio | `lithium_battery[marketplace_id=APJ6JRA9NG5V4]#1.energy_content#1.value` | Obbligatorio a determinate condizioni | 4.2 |  |  |
| HY | Conformità e sicurezza | Unità di contenuto energia batteria al litio | `lithium_battery[marketplace_id=APJ6JRA9NG5V4]#1.energy_content#1.unit` | Obbligatorio a determinate condizioni | Wattora |  | (6) Kilowattora; Metri cubi; Milliampere secondi (mAs); Milliamperora (mAh); Piedi cubi; Wattora |
| HZ | Conformità e sicurezza | Confezione batteria al litio | `lithium_battery[marketplace_id=APJ6JRA9NG5V4]#1.packaging#1.value` | Obbligatorio a determinate condizioni | Batterie contenute nell'apparecchiatura… |  | (3) Batterie contenute nell'apparecchiatura; Batterie imballate con l'apparecchiatura; Solo batterie |
| IA | Conformità e sicurezza | Peso batteria al litio | `lithium_battery[marketplace_id=APJ6JRA9NG5V4]#1.weight#1.value` | Obbligatorio a determinate condizioni | 0,5, 0,03 |  |  |
| IB | Conformità e sicurezza | Unità di peso della batteria al litio | `lithium_battery[marketplace_id=APJ6JRA9NG5V4]#1.weight#1.unit` | Obbligatorio a determinate condizioni | Grammi |  | (5) Chilogrammi; Grammi; Libbre; Milligrammi; Once |
| IC | Conformità e sicurezza | Questo prodotto è soggetto a restrizioni di età per l'acquirente? | `is_this_product_subject_to_buyer_age_restrictions[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Sì |  | (2) Sì; No |
| ID | Conformità e sicurezza | Materiale interno | `inner[marketplace_id=APJ6JRA9NG5V4]#1.material[language_tag=it_IT]#1.value` | Obbligatorio a determinate condizioni | Nylon, poliestere, acrilico | Tessuto | (5) Feltro; Lana; Pelle; Sintetico; Tela |
| IE | Conformità e sicurezza | Descrizione della pelliccia | `fur[marketplace_id=APJ6JRA9NG5V4]#1.description[language_tag=it_IT]#1.value` | Facoltativo | Agnello Shearling tinto, coyote natural… |  |  |
| IF | Conformità e sicurezza | Materiale principale per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.main_material` | Facoltativo | Carta |  | (7) Carta; Ceramica; Legno; Metallo; Plastica; Tessile; Vetro |
| IG | Conformità e sicurezza | Materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#1.granular_material` | Facoltativo | Cartone |  | (5) chipboard; composite_wood_with_nonwood_part; cork; plywood; raw_wood |
| IH | Conformità e sicurezza | Valore del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#1.weight.value` | Facoltativo | 100 |  |  |
| II | Conformità e sicurezza | Unità di misura del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#1.weight.unit` | Facoltativo | Grammi |  | (7) Milligrammi; Grammi; Chilogrammi; Once; Centesimi libbre; Libbre; Tonnellate |
| IJ | Conformità e sicurezza | Percentuale di contenuto riciclato del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#1.recycled_content_percentage` | Facoltativo | 50 |  |  |
| IK | Conformità e sicurezza | Materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#2.granular_material` |  | Cartone |  | (5) chipboard; composite_wood_with_nonwood_part; cork; plywood; raw_wood |
| IL | Conformità e sicurezza | Valore del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#2.weight.value` |  | 100 |  |  |
| IM | Conformità e sicurezza | Unità di misura del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#2.weight.unit` |  | Grammi |  | (7) Milligrammi; Grammi; Chilogrammi; Once; Centesimi libbre; Libbre; Tonnellate |
| IN | Conformità e sicurezza | Percentuale di contenuto riciclato del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#2.recycled_content_percentage` |  | 50 |  |  |
| IO | Conformità e sicurezza | Materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#3.granular_material` |  | Cartone |  | (5) chipboard; composite_wood_with_nonwood_part; cork; plywood; raw_wood |
| IP | Conformità e sicurezza | Valore del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#3.weight.value` |  | 100 |  |  |
| IQ | Conformità e sicurezza | Unità di misura del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#3.weight.unit` |  | Grammi |  | (7) Milligrammi; Grammi; Chilogrammi; Once; Centesimi libbre; Libbre; Tonnellate |
| IR | Conformità e sicurezza | Percentuale di contenuto riciclato del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#3.recycled_content_percentage` |  | 50 |  |  |
| IS | Conformità e sicurezza | Materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#4.granular_material` |  | Cartone |  | (5) chipboard; composite_wood_with_nonwood_part; cork; plywood; raw_wood |
| IT | Conformità e sicurezza | Valore del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#4.weight.value` |  | 100 |  |  |
| IU | Conformità e sicurezza | Unità di misura del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#4.weight.unit` |  | Grammi |  | (7) Milligrammi; Grammi; Chilogrammi; Once; Centesimi libbre; Libbre; Tonnellate |
| IV | Conformità e sicurezza | Percentuale di contenuto riciclato del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#1.granular_materials#4.recycled_content_percentage` |  | 50 |  |  |
| IW | Conformità e sicurezza | Materiale principale per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.main_material` |  | Carta |  | (7) Carta; Ceramica; Legno; Metallo; Plastica; Tessile; Vetro |
| IX | Conformità e sicurezza | Materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#1.granular_material` |  | Cartone |  | (5) chipboard; composite_wood_with_nonwood_part; cork; plywood; raw_wood |
| IY | Conformità e sicurezza | Valore del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#1.weight.value` |  | 100 |  |  |
| IZ | Conformità e sicurezza | Unità di misura del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#1.weight.unit` |  | Grammi |  | (7) Milligrammi; Grammi; Chilogrammi; Once; Centesimi libbre; Libbre; Tonnellate |
| JA | Conformità e sicurezza | Percentuale di contenuto riciclato del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#1.recycled_content_percentage` |  | 50 |  |  |
| JB | Conformità e sicurezza | Materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#2.granular_material` |  | Cartone |  | (5) chipboard; composite_wood_with_nonwood_part; cork; plywood; raw_wood |
| JC | Conformità e sicurezza | Valore del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#2.weight.value` |  | 100 |  |  |
| JD | Conformità e sicurezza | Unità di misura del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#2.weight.unit` |  | Grammi |  | (7) Milligrammi; Grammi; Chilogrammi; Once; Centesimi libbre; Libbre; Tonnellate |
| JE | Conformità e sicurezza | Percentuale di contenuto riciclato del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#2.recycled_content_percentage` |  | 50 |  |  |
| JF | Conformità e sicurezza | Materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#3.granular_material` |  | Cartone |  | (5) chipboard; composite_wood_with_nonwood_part; cork; plywood; raw_wood |
| JG | Conformità e sicurezza | Valore del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#3.weight.value` |  | 100 |  |  |
| JH | Conformità e sicurezza | Unità di misura del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#3.weight.unit` |  | Grammi |  | (7) Milligrammi; Grammi; Chilogrammi; Once; Centesimi libbre; Libbre; Tonnellate |
| JI | Conformità e sicurezza | Percentuale di contenuto riciclato del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#3.recycled_content_percentage` |  | 50 |  |  |
| JJ | Conformità e sicurezza | Materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#4.granular_material` |  | Cartone |  | (5) chipboard; composite_wood_with_nonwood_part; cork; plywood; raw_wood |
| JK | Conformità e sicurezza | Valore del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#4.weight.value` |  | 100 |  |  |
| JL | Conformità e sicurezza | Unità di misura del peso del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#4.weight.unit` |  | Grammi |  | (7) Milligrammi; Grammi; Chilogrammi; Once; Centesimi libbre; Libbre; Tonnellate |
| JM | Conformità e sicurezza | Percentuale di contenuto riciclato del materiale granulare per l'imballaggio del prodotto EPR | `epr_product_packaging[marketplace_id=APJ6JRA9NG5V4]#2.granular_materials#4.recycled_content_percentage` |  | 50 |  |  |
| JN | Conformità e sicurezza | E-mail o indirizzo elettronico della persona responsabile | `dsa_responsible_party_address[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | rsp-email@esempio.com |  |  |
| JO | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Guida all'applicazione) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=application_guide]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| JP | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, ECGT - Dichiarazioni Bio-based e Biodegradabili - Documento di comprovazione) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=biobased_biodegradable_substantiation]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| JQ | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Certificato di analisi) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=certificate_of_analysis]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| JR | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Certificato di conformità) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=certificate_of_compliance]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| JS | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Guida alla compatibilità) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=compatibility_guide]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| JT | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Dichiarazione sulla trasparenza Data Act) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=data_transparency_declaration]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| JU | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Autorizzazione all'uso per i casi di emergenza) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=emergency_use_authorization]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| JV | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Modifica dell'autorizzazione all'uso per i casi di emergenza) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=emergency_use_authorization_amendment]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| JW | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, ECGT - Dichiarazioni di efficienza energetica - Documento di comprovazione) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=energy_efficiency_claim_substantiation]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| JX | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Manuale per l’installazione) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=installation_manual]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| JY | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Istruzioni per l'uso) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=instructions_for_use]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| JZ | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Scheda informativa per il paziente) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=patient_fact_sheet]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| KA | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, ECGT - Dichiarazioni PFAS-Free - Documento di comprovazione) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=pfas_free_claim_substantiation]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| KB | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Certificato di conformità del prodotto) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=product_certificate_of_conformity]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| KC | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Scheda informativa del fornitore) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=provider_fact_sheet]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| KD | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, ECGT - Dichiarazioni di riciclabilità - Documento di comprovazione) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=recyclability_claim_substantiation]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| KE | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, ECGT - Dichiarazioni di durabilità e riparabilità - Documento di comprovazione) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=repairability_claim_substantiation]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| KF | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Scheda di Calcolo dell'Indice di Riparabilità) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=repairability_index_calculation_sheet]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| KG | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Scheda di dati di sicurezza) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=safety_data_sheet]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| KH | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Informazioni sulla sicurezza) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=safety_information]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| KI | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Scheda delle specifiche) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=specification_sheet]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| KJ | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Guida alla risoluzione dei problemi) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=troubleshooting_guide]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| KK | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Guida per l'utente) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=user_guide]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| KL | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Manuale dell'utente) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=user_manual]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| KM | Conformità e sicurezza | Percorso di origine dei supporti per la conformità (it_IT, Garanzia) | `compliance_media[marketplace_id=APJ6JRA9NG5V4][content_language=it_IT][content_type=warranty]#1.source_location` | Facoltativo | http://example.eg/sds_1.pdf |  |  |
| KN | Conformità e sicurezza | Attestazione di sicurezza | `gpsr_safety_attestation[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Sì |  | (2) Sì; No |
| KO | Conformità e sicurezza | E-mail o indirizzo elettronico del produttore | `gpsr_manufacturer_reference[marketplace_id=APJ6JRA9NG5V4]#1.gpsr_manufacturer_email_address` | Facoltativo | abc@example.com |  |  |
| KP | Conformità e sicurezza | Con più componenti alimentati a batteria | `has_multiple_battery_powered_components[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Sì |  | (2) Sì; No |
| KQ | Conformità e sicurezza | Contiene batteria o batteria a bottone | `contains_battery_or_cell[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Batteria |  | (2) battery; cell |
| KR | Conformità e sicurezza | Spedizione a livello globale | `ships_globally[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Sì |  | (2) Sì; No |
| KS | Conformità e sicurezza | Conformità - Altezza tomaia | `compliance_upper_height[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Altezza superiore a 15 cm |  | (2) height_below_15_cm; height_over_15_cm |
| KT | Conformità e sicurezza | Conformità - Processo produttivo superiore | `compliance_upper_manufacturing_process[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Assemblato mediante cucitura |  | (7) assembled_by_nailing; assembled_by_plugging; assembled_by_riveting; assembled_by_screwing; assembled_by_stitching; fixed_to_sole; other |
| KU | Conformità e sicurezza | Conformità - Materiale superiore | `compliance_upper_material[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Pelle animale, Gomma |  | (8) animal_leather; other; other_plastic; polyurethane; polyvinyl_chloride; rubber; synthetic_faux_leather; textile |
| KV | Conformità e sicurezza | Conformità - Materiale tessile della tomaia | `compliance_upper_textile_material[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Avere Pelliccia |  | (4) having_furskin; having_furskin_and_leather; having_leather; other |
| KW | Conformità e sicurezza | Conformità - Design tessitura della parte superiore | `compliance_upper_weave_design[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Tessitura piana |  | (4) basket_weave; other; other_woven; plain_weave |
| KX | Conformità e sicurezza | Conformità - Tipo di calzatura impermeabile | `compliance_waterproof_footwear_type[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Impermeabile con fondo stampato |  | (2) other; waterproof_with_molded_bottom |
| KY | Conformità e sicurezza | Conformità - Materiale di rivestimento della calzatura | `compliance_footwear_coating_material[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Gomma o Plastica Oltre il 90% |  | (3) other; pvc_over_90_percent; rubber_or_plastic_over_90_percent |
| KZ | Conformità e sicurezza | Conformità - Mappa altezze | `compliance_height_map[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Copre la caviglia ma non il polpaccio |  | (5) covers_ankle_and_calf; covers_ankle_but_not_calf; exceeding_15_centimeters; not_covering_the_ankle; not_exceeding_15_centimeters |
| LA | Conformità e sicurezza | Conformità - Materiale della suola interna | `compliance_inner_sole_material[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Senza soletta interna |  | (3) no_inner_sole; other; wool_felt |
| LB | Conformità e sicurezza | Conformità - Caratteristica speciale della scarpa | `compliance_shoe_special_feature[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Avere tacchetti o simili |  | (2) having_cleats_or_the_like; other |
| LC | Conformità e sicurezza | Conformità - Tipo di scarpa | `compliance_shoe_type[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Stivali da snowboard |  | (24) baseball_shoe; basketball_shoe; bowling_shoe; fitted_with_spikes_or_cleats; football_shoe; footwear_worn_over_shoe_for_protection; for_defective_or_abnorm… |
| LD | Conformità e sicurezza | Conformità - Monouso | `compliance_is_disposable[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Sì |  | (2) Sì; No |
| LE | Conformità e sicurezza | Conformità - Realizzato a mano | `compliance_is_handmade[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Sì |  | (2) Sì; No |
| LF | Conformità e sicurezza | Tipo di struttura della suola | `compliance_sole_construction_type[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Tomaio Incollato Superiore per Adesivo |  | (2) other; sole_affix_upper_by_adhesive |
| LG | Conformità e sicurezza | Conformità - Materiale della suola | `compliance_sole_material[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Gomma, Plastica, Pelle, Sughero |  | (9) cork; leather_or_composition_leather; other; other_textile; plastic; rubber; wood; wool_felt; … |
| LH | Conformità e sicurezza | Conformità - Stile punta | `compliance_toe_style[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Con Punta Protettiva in Metallo |  | (3) other; Punta aperta; with_protective_metal_toe_cap |
| LI | Conformità e sicurezza | Conformità - Fascia d'età | `compliance_age_range[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Donne |  | (5) baby_or_infant; boy; girl; men; women |
| LJ | Conformità e sicurezza | Conformità - Applicazione della fascia | `compliance_band_application[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Banda incollata o stampata sulla suola,… |  | (4) band_glued_or_molded_to_sole; no_band; other_type_of_band_application; united_by_vulcanize_process |
| LK | Conformità e sicurezza | Conformità - Copertura tessile superiore | `compliance_upper_textile_coverage[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Meno del 99% |  | (2) 99_percent_or_more; less_than_99_percent |
| LL | Conformità e sicurezza | Conformità - Grammatura tessile superiore | `compliance_upper_textile_grammage[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Fino a 200 |  | (2) at_or_over_200; up_to_200 |
| LM | Conformità e sicurezza | Conformità - Metodo di fissaggio delle scarpe | `compliance_shoes_securing_method[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Con lacci |  | (5) Cerniera; Con lacci; Fibbia; Gancio e asola; Slip-On |
| LN | Conformità e sicurezza | Conformità - Lunghezza soletta | `compliance_insole_length[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Entro 24CM |  | (2) Entro 24CM; Oltre 24 CM |
| LO | Conformità e sicurezza | La batteria contiene liquido non assorbito libero | `battery_contains_free_unabsorbed_liquid[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Sì |  | (2) Sì; No |
| LP | Conformità e sicurezza | Batteria a tenuta ermetica | `is_battery_non_spillable[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Sì |  | (2) Sì; No |
| LQ | Conformità e sicurezza | Imballaggio batteria non al litio | `non_lithium_battery_packaging[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Solo Batterie |  | (3) Batterie contenute nell'apparecchiatura; Batterie imballate con l'apparecchiatura; Solo batterie |
| LR | Conformità e sicurezza | Con batteria sostituibile | `has_replaceable_battery[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Sì |  | (2) Sì; No |
| LS | Conformità e sicurezza | Contenuto energetico batteria non al litio | `non_lithium_battery_energy_content[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | 2,6 |  |  |
| LT | Conformità e sicurezza | Unità energetica batteria non al litio | `non_lithium_battery_energy_content[marketplace_id=APJ6JRA9NG5V4]#1.unit` | Facoltativo | Wattora |  | (6) Kilowattora; Metri cubi; Milliampere secondi (mAs); Milliamperora (mAh); Piedi cubi; Wattora |
| LU | Conformità e sicurezza | Con meno del 30 percento di carica | `has_less_than_30_percent_state_of_charge[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Sì |  | (2) Sì; No |
| LV | Conformità e sicurezza | Tipo di dispositivo di installazione della batteria | `battery_installation_device_type[marketplace_id=APJ6JRA9NG5V4]#1.value` | Obbligatorio a determinate condizioni | Installato nel dispositivo |  | (4) installed_in_equipment; installed_in_vehicle; installed_in_vessel; not_installed |
| LW | Conformità e sicurezza | Prodotto OEM originale | `is_oem_sourced_product[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | Sì |  | (2) Sì; No |
| LX | Conformità e sicurezza | Codice H del sistema GHS per le sostanze chimiche | `ghs_chemical_h_code[marketplace_id=APJ6JRA9NG5V4]#1.value` | Facoltativo | H200 |  | (100) EUH014; EUH018; EUH019; EUH029; EUH031; EUH032; EUH044; EUH066; … |
| LY | Conformità e sicurezza | Codice H del sistema GHS per le sostanze chimiche | `ghs_chemical_h_code[marketplace_id=APJ6JRA9NG5V4]#2.value` |  | H200 |  | (100) EUH014; EUH018; EUH019; EUH029; EUH031; EUH032; EUH044; EUH066; … |
| LZ | Conformità e sicurezza | Codice H del sistema GHS per le sostanze chimiche | `ghs_chemical_h_code[marketplace_id=APJ6JRA9NG5V4]#3.value` |  | H200 |  | (100) EUH014; EUH018; EUH019; EUH029; EUH031; EUH032; EUH044; EUH066; … |
| MA | Conformità e sicurezza | Codice H del sistema GHS per le sostanze chimiche | `ghs_chemical_h_code[marketplace_id=APJ6JRA9NG5V4]#4.value` |  | H200 |  | (100) EUH014; EUH018; EUH019; EUH029; EUH031; EUH032; EUH044; EUH066; … |
| MB | Conformità e sicurezza | Codice H del sistema GHS per le sostanze chimiche | `ghs_chemical_h_code[marketplace_id=APJ6JRA9NG5V4]#5.value` |  | H200 |  | (100) EUH014; EUH018; EUH019; EUH029; EUH031; EUH032; EUH044; EUH066; … |

## Descrizioni (Definizioni dati) dei soli campi obbligatori

### A — SKU (`contribution_sku#1.value`)
Questo attributo indica il numero SKU assegnato dal collaboratore

### B — Tipo di prodotto (`product_type#1.value`)
Selezionare il tipo di prodotto che meglio si adatta all’articolo

### E — SKU (codice identificativo magazzino) articolo Parent (principale) (`child_parent_sku_relationship[marketplace_id=APJ6JRA9NG5V4]#1.parent_sku`)
Il codice SKU dell'articolo parent

### F — Variazone del Tema del Nome (`variation_theme#1.name`)
Specificare la variazione del tema che il prodotto utilizzerà. Gli attributi del tema devono essere compilati per tutti gli articoli nel raggruppamento.

### G — Nome dell’articolo (`item_name[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Fornire il nome del prodotto

### I — Nome del marchio (`brand[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Fornire il nome del marchio del prodotto

### J — Tipo ID di prodotto (`amzn1.volt.ca.product_id_type`)
Seleziona il tipo di ID esterno (codice a barre) o ASIN utilizzato per identificare questo prodotto. Se il prodotto è esente da un ID esterno, seleziona esenzione GTIN.

### K — ID prodotto (`amzn1.volt.ca.product_id_value`)
Fornisci il valore identificativo del prodotto corrispondente in base al tipo selezionato

### Q — Numero di modello (`model_number[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Fornire il numero di modello del produttore dell'articolo

### R — Nome del modello (`model_name[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Specificare il nome del modello dell’articolo

### S — Produttore (`manufacturer[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Specificare il Produttore del prodotto

### AJ — Descrizione del prodotto (`product_description[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Fornire una descrizione in formato testuale del prodotto. Queste informazioni verranno visualizzate sotto forma di paragrafo sulla pagina dei dettagli del prodotto. Includere le funzioni uniche del prodotto, i dettagli della linea del prodotto e le caratteristiche del prodotto. Non utilizzare tutte lettere maiuscole.

### AK — Punto elenco (`bullet_point[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Breve testo descrittivo, richiamato da un elenco puntato, riguardante un aspetto specifico del prodotto. Questi saranno visualizzati direttamente sotto o accanto alla foto del prodotto; è utile inserire informazioni interessanti in questi campi. NON utilizzare tutte lettere maiuscole o abbreviazioni. NON utilizzare per le indicazioni sul tessuto, istruzioni di lavaggio o paese, in quanto questi vengono messi in campi diversi.

### AV — Lifestyle (`lifestyle[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Indica lo stile di vita per cui l’articolo è progettato. Lo stile di vita varia in base al livello di formalità.

### AW — Stile (`style[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Indica lo stile del prodotto. Lo stile si riferisce alle scelte estetiche di una persona o di un gruppo di persone. Descrive la rappresentazione visiva caratteristica di un prodotto

### AX — Sesso a cui è destinato (`target_gender[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Fornire il sesso a cui il prodotto è destinato

### AY — Descrizione della fascia di età (`age_range_description[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Specificare una fascia di età appropriata per la descrizione dell’articolo.Separare ogni parola chiave con ";"

### BB — Numero di articoli (`number_of_items[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica il numero di articoli identici contenuti nell’unità di vendita (confezione da 5 camicie identiche = 5). Per un kit o un set di articoli diversi, inserisci 1.

### BC — Tipo di spalline (`strap_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Specifica il tipo di spalline dell’articolo

### BF — Livello di resistenza all'acqua (`water_resistance_level[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica il livello di resistenza all’acqua dell’articolo

### BH — Taglie speciali (`special_size_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Specificare il tipo di misura speciale dell’articolo

### BI — Mappa dei colori (`color[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.standardized_values#1`)
Selezionare il colore dominante del prodotto.

### BJ — Colore (`color[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Fornire il colore del prodotto

### BK — Sistema delle misure delle calzature (`footwear_size[marketplace_id=APJ6JRA9NG5V4]#1.size_system`)
Indicare il sistema di misurazione utilizzato per definire la misura della scarpa

### BL — Fascia di età delle calzature (`footwear_size[marketplace_id=APJ6JRA9NG5V4]#1.age_group`)
Indicare la fascia di età del pubblico di destinazione della scarpa

### BM — Genere della calzatura (`footwear_size[marketplace_id=APJ6JRA9NG5V4]#1.gender`)
Indicare il tipo di genere corrispondente alla misura della scarpa fornita

### BN — Classe di misura della calzatura (`footwear_size[marketplace_id=APJ6JRA9NG5V4]#1.size_class`)
Indicare la classe di misurazione della calzatura

### BO — Larghezza calzatura (`footwear_size[marketplace_id=APJ6JRA9NG5V4]#1.width`)
Indicare la descrizione della larghezza della scarpa

### BP — Misura calzatura (`footwear_size[marketplace_id=APJ6JRA9NG5V4]#1.size`)
Indicare le informazioni sulla misura della scarpa

### BQ — Misura della calzatura fino a misura (`footwear_size[marketplace_id=APJ6JRA9NG5V4]#1.to_size`)
Se la scarpa è misurata come gamma, fornire il valore "su misura" in base al valore fornito nel campo "Misura calzature".  Il risultato dei due campi combinati presenterà la misura della scarpa come gamma sul sito.

### CJ — Altezza asta (`shaft[marketplace_id=APJ6JRA9NG5V4]#1.height[language_tag=it_IT]#1.value`)
Fornire l'altezza dell'asta

### CL — Materiale della suola (`sole_material[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Fornire il materiale della suola della scarpa

### CN — Stile della punta (`toe_style[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Fornire lo stile della punta della scarpa

### CP — Tipo di pelle (`leather_type[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Fornire il tipo di pelle del prodotto

### CR — Altezza collo (`height_map[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Specificare l'altezza del prodotto con una breve descrizione

### DJ — Nome squadra (`team_name[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Inserisci il nome del team di questo prodotto

### DK — Atleta (`athlete[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Nome dell'atleta che partecipa all'evento

### EJ — Larghezza della scarpa (`shoe_width[marketplace_id=APJ6JRA9NG5V4][language_tag=it_IT]#1.value`)
Specificare la larghezza della scarpa come numero

### EL — Tipo di chiusura (`closure[marketplace_id=APJ6JRA9NG5V4]#1.type[language_tag=it_IT]#1.value`)
Indica il tipo di meccanismo di chiusura utilizzato dall&#39;articolo. Il tipo di chiusura consente all'utente di indossare, sigillare o chiudere completamente l'articolo.

### FI — Materiale esterno (`outer[marketplace_id=APJ6JRA9NG5V4]#1.material[language_tag=it_IT]#1.value`)
Specificare l'opzione migliore per il materiale esterno dell'articolo

### FO — Condizione dell'articolo (`condition_type[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Fornire il tipo di condizione effettiva del prodotto

### FQ — Prezzo al pubblico consigliato (IVA inclusa) (`list_price[marketplace_id=APJ6JRA9NG5V4]#1.value_with_tax`)
Indica il prezzo di listino del prodotto tasse incluse. Il prezzo di listino viene spesso definito prezzo al dettaglio suggerito dal produttore (MSRP) o prezzo al dettaglio consigliato (RRP) stabilito e fornito da un produttore, fornitore o venditore. Questo non è il prezzo di offerta o di costo. Questo non è il prezzo di offerta o di costo. Se non riesci a fornire un valore, inserisci 0.

### GO — Codice canale di evasione (IT) (`fulfillment_availability#1.fulfillment_channel_code`)
Per i venditori che usano i servizi di gestione Amazon, questo dato indica quale rete di gestione sarà utilizzata. Specificando un valore diverso da DEFAULT, l'offerta gestita dal venditore verrà annullata. I prodotti gestiti dai venditori non dovrebbero occupare questo campo.

### GP — Quantità (IT) (`fulfillment_availability#1.quantity`)
Inserisci la quantità del prodotto che desideri mettere in vendita. Questa è la quantità di articoli che sei sicuro di poter gestire (come numero intero)

### GS — Inventario sempre disponibile (IT) (`fulfillment_availability#1.is_inventory_available`)
L'inventario sempre disponibile è un'alternativa alla quantità e fa sì che l'inventario non sia mai esaurito. L'attivazione o la disattivazione attiverà/disattiverà questa funzione. Da notare che una quantità non può essere specificata quando viene fornita.

### HC — Modello di spedizione (IT) (`merchant_shipping_group[marketplace_id=APJ6JRA9NG5V4]#1.value`)
I modelli di spedizione definiscono le tue regioni e tariffe di spedizione. Amazon assegna un modello predefinito, che puoi modificare o configurare modelli aggiuntivi nelle tue Impostazioni di spedizione.

### HD — Lunghezza della confezione dell'articolo (`item_package_dimensions[marketplace_id=APJ6JRA9NG5V4]#1.length.value`)
Indica il valore del lato più lungo della confezione esterna per la spedizione. Dimensioni corrette garantiscono un placement adeguato nella gestione logistica, evitando costi di spedizione più elevati e ritardi nella consegna.

### HE — Unità di misura della lunghezza del package (`item_package_dimensions[marketplace_id=APJ6JRA9NG5V4]#1.length.unit`)
Indica l’unità corrispondente usata per designare il valore della lunghezza della confezione dell’articolo. Quando si inserisce un valore di lunghezza, è necessario indicare anche un’unità. Usa la stessa unità per tutti i campi relativi alle dimensioni (lunghezza, larghezza, altezza) per evitare errori.

### HF — Larghezza della confezione dell'articolo (`item_package_dimensions[marketplace_id=APJ6JRA9NG5V4]#1.width.value`)
Indica il valore del secondo lato più lungo della confezione esterna per la spedizione. Dimensioni corrette garantiscono il giusto placement nell’evasione dell’ordine, evitando costi di spedizione più elevati e ritardi nella consegna.

### HG — Unità di misura della larghezza della confezione (`item_package_dimensions[marketplace_id=APJ6JRA9NG5V4]#1.width.unit`)
Indica l’unità corrispondente usata per designare il valore della larghezza della confezione dell’articolo. Usa la stessa unità in tutti i campi delle dimensioni (lunghezza, larghezza, altezza) per evitare errori.

### HH — Altezza della confezione dell'articolo (`item_package_dimensions[marketplace_id=APJ6JRA9NG5V4]#1.height.value`)
Indica il valore del lato più corto della confezione esterna per la spedizione. Dimensioni corrette garantiscono il giusto placement nella fase di evasione, evitando costi di spedizione più elevati e ritardi nella consegna.

### HI — Unità di misura dell'altezza della confezione (`item_package_dimensions[marketplace_id=APJ6JRA9NG5V4]#1.height.unit`)
Indica l’unità corrispondente usata per definire il valore dell’altezza della confezione dell’articolo. Usa la stessa unità in tutti i campi relativi alle dimensioni (lunghezza, larghezza, altezza) per evitare errori.

### HJ — Peso del collo (`item_package_weight[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica il peso totale del prodotto insieme al suo imballaggio di spedizione. Per le spedizioni con più colli, inserisci il peso del collo più pesante. Questo valore influisce direttamente sul calcolo dei costi di spedizione e sull’assegnazione al centro di distribuzione.

### HK — Unità di misura del peso della confezione (`item_package_weight[marketplace_id=APJ6JRA9NG5V4]#1.unit`)
Indica l’unità corrispondente usata per definire il valore del peso della confezione dell’articolo. Quando si inserisce un valore di peso, è necessario indicare anche un’unità.

### HL — Paese di origine (`country_of_origin[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Selezionare il paese di origine del prodotto

### HM — Le batterie sono necessarie? (`batteries_required[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Selezionare "Sì" se sono necessarie le batterie per alimentare l'articolo (o se l’articolo è una batteria) o "no" se non sono necessarie. Si prega di notare che una batteria ricaricabile interna viene considerata come una batteria

### HN — Le batterie sono incluse? (`batteries_included[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Selezionare "Sì" se le batterie sono contenute nel prodotto (ad esempio le batterie all'interno di un paio di cuffie Bluetooth) e/o incluse con il prodotto (ad esempio batterie imballate separatamente con una macchina fotografica), o selezionare "no"

### HO — Composizione della cella della batteria (`battery[marketplace_id=APJ6JRA9NG5V4]#1.cell_composition#1.value`)
Selezionare la composizione chimica della cella della batteria

### HP — Composizione della batteria diversa da quelle elencate (`battery[marketplace_id=APJ6JRA9NG5V4]#1.cell_composition_other_than_listed[language_tag=it_IT]#1.value`)
Indica i componenti della batteria dell'articolo che non sono già elencati nella composizione della batteria.

### HR — Peso della batteria (`battery[marketplace_id=APJ6JRA9NG5V4]#1.weight#1.value`)
Fornire il peso netto totale (valore numerico) delle batterie incluse. Questo è unicamente il peso delle batterie non contando la confezione o il dispositivo in cui possono venire usate.

### HS — Unità di peso della batteria (`battery[marketplace_id=APJ6JRA9NG5V4]#1.weight#1.unit`)
Selezionare la corrispondente unità

### HT — Numero di batterie (`num_batteries[marketplace_id=APJ6JRA9NG5V4]#1.quantity`)
Specificare il numero di batterie necessarie per alimentare l'articolo.  Se le batterie sono incluse con l’articolo occorre tenere conto delle batterie di ricambio fornite

### HU — Tipo di batteria (`num_batteries[marketplace_id=APJ6JRA9NG5V4]#1.type`)
Indica il tipo di batteria necessario per alimentare l'articolo, compresi i ricambi se inclusi. Alcune opzioni possono essere spostate sotto altri attributi, ad es. Codice IEC

### HV — Numero di celle al metallo al litio (`number_of_lithium_metal_cells[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Consente di specificare il numero totale di celle al metallo di litio nel prodotto in cui la cella non è contenuta nella batteria stessa (ad esempio celle a bottone)

### HW — Numero di celle agli ioni di litio (`number_of_lithium_ion_cells[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Specifica il numero totale di celle agli ioni di litio nel prodotto in cui la cella non è contenuta nella batteria stessa. Per esempio, una batteria AA è considerata una cella

### HX — Contenuto energetico batteria al litio (`lithium_battery[marketplace_id=APJ6JRA9NG5V4]#1.energy_content#1.value`)
Fornire il contenuto energetico della batteria al litio (valore numerico)

### HY — Unità di contenuto energia batteria al litio (`lithium_battery[marketplace_id=APJ6JRA9NG5V4]#1.energy_content#1.unit`)
Selezionare la corrispondente unità

### HZ — Confezione batteria al litio (`lithium_battery[marketplace_id=APJ6JRA9NG5V4]#1.packaging#1.value`)
Selezionare "installate" se le batterie sono nell’articolo. Selezionare "incluse" se sono imballate separatamente. Selezionare "solo batterie" se il prodotto sono delle batterie vendute separatamente o con articoli che non devono alimentare.

### IA — Peso batteria al litio (`lithium_battery[marketplace_id=APJ6JRA9NG5V4]#1.weight#1.value`)
Fornisci il peso del litio contenuto nella cella o batteria con un valore numerico

### IB — Unità di peso della batteria al litio (`lithium_battery[marketplace_id=APJ6JRA9NG5V4]#1.weight#1.unit`)
Selezionare la corrispondente unità di peso

### ID — Materiale interno (`inner[marketplace_id=APJ6JRA9NG5V4]#1.material[language_tag=it_IT]#1.value`)
Specificare il materiale interno del prodotto

### KP — Con più componenti alimentati a batteria (`has_multiple_battery_powered_components[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica se l'articolo è composto da più di un componente alimentato a batteria.

### KQ — Contiene batteria o batteria a bottone (`contains_battery_or_cell[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica se l'articolo utilizza batterie standard o batterie a cella.

### KU — Conformità - Materiale superiore (`compliance_upper_material[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica il materiale che ricopre la maggiore superficie esterna della parte superiore dell'articolo, ai fini della conformità.

### LC — Conformità - Tipo di scarpa (`compliance_shoe_type[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica lo stile o l'utilizzo dell'articolo, ai fini della conformità.

### LG — Conformità - Materiale della suola (`compliance_sole_material[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica la composizione del materiale della suola dell'articolo, ai fini della conformità.

### LH — Conformità - Stile punta (`compliance_toe_style[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica il tipo di rivestimento dell'area della punta dell'articolo, ai fini della conformità.

### LI — Conformità - Fascia d'età (`compliance_age_range[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica la fascia d'età a cui è destinato l'articolo, per scopi di conformità. Baby/Infant è definito come altezza del corpo non superiore a 86 cm.

### LM — Conformità - Metodo di fissaggio delle scarpe (`compliance_shoes_securing_method[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica il metodo di fissaggio delle scarpe ai fini della conformità.

### LN — Conformità - Lunghezza soletta (`compliance_insole_length[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica la lunghezza della soletta per scopi di conformità.

### LO — La batteria contiene liquido non assorbito libero (`battery_contains_free_unabsorbed_liquid[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica se la batteria è certificata per soddisfare i regolamenti di trasporto relativi ai liquidi che scorrono liberamente: nessun liquido non assorbito a 55°C e nessuna perdita.

### LP — Batteria a tenuta ermetica (`is_battery_non_spillable[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica se la batteria è certificata come non versabile, ovvero se supera i test di vibrazione e pressione previsti dalle normative di trasporto.

### LQ — Imballaggio batteria non al litio (`non_lithium_battery_packaging[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica "in equipment" per le batterie installate nei dispositivi, "with equipment" per quelle confezionate separatamente con il dispositivo e "only" per le batterie autonome.

### LU — Con meno del 30 percento di carica (`has_less_than_30_percent_state_of_charge[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica se la batteria dell'articolo contiene meno del 30 percento di carica durante la spedizione.

### LV — Tipo di dispositivo di installazione della batteria (`battery_installation_device_type[marketplace_id=APJ6JRA9NG5V4]#1.value`)
Indica il tipo di installazione della batteria dell'articolo. Specifica se la batteria è installata in un veicolo, in una imbarcazione o non è installata in nessun dispositivo.
