import csv
import io
import tempfile
import unittest
from pathlib import Path

from amazonconv.reader_cliente import FileCliente
from ebayconv import (
    CATEGORIE, CHIAVI_RICHIESTE, DATI_PRODUTTORE, DATI_RESPONSABILE, MODELLI,
    Impostazioni, SceltaCategoria, carica_profilo_ebay, converti_ebay,
    modelli_cliente, profilo_ebay_predefinito, serializza_profilo_ebay,
)


HEADERS = [
    "*Action(SiteID=Italy|Country=IT|Currency=EUR|Version=1193|CC=UTF-8)",
    "CustomLabel", "*Category", "*Title", "Relationship", "RelationshipDetails",
    "*ConditionID", "*C:Marca", "*C:Reparto", "*C:Materiale tomaia", "*C:Stile",
    "*C:Tipo", "*C:Colore", "*C:Numero di scarpa EU", "C:Modello", "PicURL",
    "C:Paese di origine",
    "*Description", "*Format", "*Duration", "*StartPrice", "*Quantity", "*Location",
    "*DispatchTimeMax", "ShippingProfileName", "ReturnProfileName", "PaymentProfileName",
] + list(DATI_PRODUTTORE) + list(DATI_RESPONSABILE)


def prodotto(sku="MODEL-BLACK-40", model="MODEL-BLACK", color="Nero", size="40", stock="2"):
    return {
        "sku": sku, "gtin": "0123456789012", "model": model, "name": "Nome prodotto",
        "category": "SCARPE > SNEAKERS [1]", "morphogender": "Uomo", "size": size,
        "color": color, "brand": "Marca", "composition": "Sintetico",
        "manufacturing_country": "China",
        "stock": stock, "selling_price": "54.99", "image_url_1": f"https://example.org/{color}.jpg",
    }


class EbayConversionTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.directory = Path(self.tmp.name)
        for numero, nome in MODELLI.items():
            with (self.directory / nome).open("w", encoding="utf-8", newline="") as f:
                w = csv.writer(f, delimiter=";")
                w.writerow(["Info", "Version=1.0.0"])
                w.writerow(HEADERS)
                for categoria, _, modello in CATEGORIE:
                    if modello == numero:
                        w.writerow(["Info", f">>> For categoryId: {categoria}"])
        self.impostazioni = Impostazioni("Roma", "1000", "2", "Spedizione", "Resi", "Pagamento")
        self.scelte = {("SNEAKERS", "Uomo"): SceltaCategoria("15709", "Sneaker", "Sneaker")}

    def converti(self, righe, scelte=None, impostazioni=None):
        cliente = FileCliente(righe, list(CHIAVI_RICHIESTE), {})
        return converti_ebay(cliente, impostazioni or self.impostazioni,
                             self.scelte if scelte is None else scelte, self.directory)

    def leggi(self, dati):
        return list(csv.reader(io.StringIO(dati.decode("utf-8-sig")), delimiter=";"))

    def test_varianti_colori_ean_e_quantita_zero(self):
        righe = [prodotto(), prodotto("MODEL-RED-41", "MODEL-RED", "Rosso", "41"),
                 prodotto("MODEL-BLACK-42", size="42", stock="0")]
        risultato = self.converti(righe)
        self.assertEqual(risultato.errori, [])
        self.assertEqual([x["SKU"] for x in risultato.esclusi], ["MODEL-BLACK-42"])
        self.assertEqual(set(risultato.file), {2})
        rows = self.leggi(risultato.file[2])
        self.assertEqual(rows[0], ["Info", "Version=1.0.0"])
        header = rows[1]
        data = [dict(zip(header, row)) for row in rows[2:]]
        self.assertEqual(len(data), 3)
        self.assertEqual(data[0]["RelationshipDetails"],
                         "Colore=Nero;Rosso|Numero di scarpa EU=40;41")
        self.assertEqual(data[0]["*Category"], "15709")
        self.assertEqual(data[0]["ShippingProfileName"], "Spedizione")
        self.assertEqual(data[0]["ReturnProfileName"], "Resi")
        self.assertEqual(data[0]["PaymentProfileName"], "Pagamento")
        self.assertEqual([r["Relationship"] for r in data[1:]], ["Variation", "Variation"])
        self.assertEqual([r["P:EAN"] for r in data[1:]], ["0123456789012"] * 2)
        self.assertEqual(data[1]["PicURL"], "Nero=https://example.org/Nero.jpg")
        self.assertTrue(all(int(r["*Quantity"]) > 0 for r in data[1:]))
        self.assertLessEqual(len(data[0]["*Title"]), 80)

    def test_singola_variante_e_formato(self):
        risultato = self.converti([prodotto()])
        rows = self.leggi(risultato.file[2])
        data = dict(zip(rows[1], rows[2]))
        self.assertEqual(len(rows), 3)
        self.assertEqual(data["CustomLabel"], "MODEL-BLACK-40")
        self.assertEqual(data["P:EAN"], "0123456789012")
        self.assertEqual(data["*C:Numero di scarpa EU"], "40")
        self.assertEqual(data["*Quantity"], "2")
        self.assertEqual(data["Relationship"], "")

    def test_paese_produzione_in_specifica_ebay_senza_sostituire_responsabile(self):
        profilo = profilo_ebay_predefinito()
        anagrafica = {("Marca", ""): {
            **profilo["anagrafiche"]["produttore"],
            **profilo["anagrafiche"]["responsabile"],
        }}
        risultato = converti_ebay(FileCliente([prodotto()], list(CHIAVI_RICHIESTE), {}),
                                 self.impostazioni, self.scelte, self.directory, anagrafica)
        rows = self.leggi(risultato.file[2])
        parent = dict(zip(rows[1], rows[2]))
        self.assertEqual(parent["C:Paese di origine"], "Cina")
        self.assertEqual(parent["Responsible Person 1 Country"], "IT")
        self.assertEqual(parent["Responsible Person 1 Type"], "EUResponsiblePerson")

    def test_esclude_gruppi_con_errori_senza_perdere_altri(self):
        duplicate = [prodotto(), prodotto("MODEL-RED-40", "MODEL-RED", "Nero", "40")]
        altro = prodotto("OTHER-RED-41", "OTHER-RED", "Rosso", "41")
        risultato = self.converti(duplicate + [altro])
        self.assertTrue(any("duplicata" in e for e in risultato.errori))
        self.assertEqual([r["Modello"] for r in risultato.anteprima], ["OTHER"])

    def test_impostazioni_mancanti_bloccano_output(self):
        risultato = self.converti([prodotto()], impostazioni=Impostazioni())
        self.assertFalse(risultato.file)
        self.assertTrue(any("Profilo spedizione" in e for e in risultato.errori))

    def test_categoria_incompatibile_e_campi_assenti_bloccano(self):
        scelta = {("SNEAKERS", "Uomo"): SceltaCategoria("95672", "", "")}
        risultato = self.converti([prodotto()], scelte=scelta)
        self.assertFalse(risultato.file)
        self.assertTrue(any("incompatibile" in e and "Stile e Tipo" in e for e in risultato.errori))

    def test_distingue_i_tre_modelli(self):
        righe = []
        scelte = {}
        for i, (categoria, genere, id_ebay) in enumerate((
            ("PANTOFOLE", "Donna", "11632"),
            ("SNEAKERS", "Uomo", "15709"),
            ("PANTOFOLE", "Uomo", "11505"),
        )):
            r = prodotto(f"M{i}-BLACK-40", f"M{i}-BLACK")
            r.update(category=f"SCARPE > {categoria} [1]", morphogender=genere)
            righe.append(r)
            scelte[(categoria, genere)] = SceltaCategoria(id_ebay, "Stile", "Tipo")
        risultato = self.converti(righe, scelte=scelte)
        self.assertEqual(set(risultato.file), {1, 2, 3})
        self.assertEqual(risultato.errori, [])

    def test_schema_compatto_funzione_senza_template_raw(self):
        righe = []
        scelte = {}
        for i, (categoria, genere, id_ebay) in enumerate((
            ("PANTOFOLE", "Donna", "11632"),
            ("SNEAKERS", "Uomo", "15709"),
            ("PANTOFOLE", "Uomo", "11505"),
        )):
            riga = prodotto(f"F{i}-NERO-40", f"F{i}-NERO")
            riga.update(category=f"SCARPE > {categoria} [1]", morphogender=genere)
            righe.append(riga)
            scelte[(categoria, genere)] = SceltaCategoria(id_ebay, "Stile", "Tipo")

        directory_vuota = self.directory / "senza-template"
        directory_vuota.mkdir()
        cliente = FileCliente(righe, list(CHIAVI_RICHIESTE), {})
        risultato = converti_ebay(cliente, self.impostazioni, scelte, directory_vuota)
        self.assertEqual(risultato.errori, [])
        self.assertEqual(set(risultato.file), {1, 2, 3})

    def test_tutte_le_varianti_esaurite_non_generano_file(self):
        risultato = self.converti([prodotto(stock="0")])
        self.assertFalse(risultato.file)
        self.assertEqual(len(risultato.esclusi), 1)
        self.assertTrue(any("nessuna variante" in e for e in risultato.errori))

    def test_ean_e_prezzo_non_validi_bloccano_il_modello(self):
        r = prodotto()
        r.update(gtin="0123456789013", selling_price="1e3")
        risultato = self.converti([r])
        self.assertFalse(risultato.file)
        self.assertTrue(any("EAN non valido" in e and "prezzo non valido" in e
                            for e in risultato.errori))

    def test_immagini_multiple_per_colore(self):
        r1 = prodotto()
        r1["image_url_2"] = "https://example.org/seconda.jpg"
        r2 = prodotto("MODEL-RED-41", "MODEL-RED", "Rosso", "41")
        risultato = self.converti([r1, r2])
        rows = self.leggi(risultato.file[2])
        data = [dict(zip(rows[1], row)) for row in rows[2:]]
        self.assertEqual(data[0]["PicURL"], "https://example.org/Nero.jpg|https://example.org/seconda.jpg")
        self.assertEqual(data[1]["PicURL"], "Nero=https://example.org/Nero.jpg|https://example.org/seconda.jpg")

    def test_anagrafica_parziale_blocca_e_completa_viene_esportata(self):
        cliente = FileCliente([prodotto()], list(CHIAVI_RICHIESTE), {})
        chiave = ("Marca", "")
        parziale = {chiave: {"Manufacturer Name": "Produttore"}}
        risultato = converti_ebay(cliente, self.impostazioni, self.scelte,
                                 self.directory, parziale)
        self.assertFalse(risultato.file)
        self.assertTrue(any("Produttore: completare" in e for e in risultato.errori))
        completa = {chiave: {campo: "IT" if campo.endswith("Country") else "valore"
                             for campo in DATI_PRODUTTORE}}
        risultato = converti_ebay(cliente, self.impostazioni, self.scelte,
                                 self.directory, completa)
        rows = self.leggi(risultato.file[2])
        parent = dict(zip(rows[1], rows[2]))
        self.assertEqual(parent["Manufacturer Name"], "valore")
        self.assertEqual(parent["Manufacturer Country"], "IT")
        self.assertEqual(parent["Responsible Person 1"], "")

    def test_profilo_json_predefinito_round_trip(self):
        profilo = profilo_ebay_predefinito()
        profilo["anagrafiche"]["responsabile"]["Responsible Person 1 Country"] = "Italy"
        profilo["anagrafiche"]["responsabile"]["Responsible Person 1 Type"] = "Business"
        ricaricato = carica_profilo_ebay(serializza_profilo_ebay(profilo))
        self.assertEqual(ricaricato["anagrafiche"]["responsabile"]["Responsible Person 1 Country"], "IT")
        self.assertEqual(ricaricato["anagrafiche"]["responsabile"]["Responsible Person 1 Type"],
                 "EUResponsiblePerson")
        self.assertEqual(carica_profilo_ebay(serializza_profilo_ebay(ricaricato)), ricaricato)
        self.assertEqual(ricaricato["impostazioni"]["luogo"], "Barletta")
        self.assertEqual(ricaricato["impostazioni"]["profilo_spedizione"],
                         "Tariffa fissa:Altro corriere(EUR 5,00)/Tariff")
        self.assertEqual(ricaricato["impostazioni"]["profilo_reso"],
                         "Restituzione accettata,Acquirente,14 giorni")
        self.assertEqual(ricaricato["impostazioni"]["profilo_pagamento"],
                         "eBay Payments:Immediate pay")
        self.assertEqual(ricaricato["anagrafiche"]["responsabile"]["Responsible Person 1"],
                         "FOCUS INTERNATIONAL SRL")
        self.assertEqual(ricaricato["anagrafiche"]["produttore"]["Manufacturer Name"], "")

    def test_profilo_json_conserva_nomi_regole_personalizzati(self):
        profilo = profilo_ebay_predefinito()
        nomi = {"profilo_spedizione": "amazingshoes", "profilo_reso": "Resi 14 giorni",
                "profilo_pagamento": "eBay Payments:Immediate pay"}
        profilo["impostazioni"].update(nomi)
        ricaricato = carica_profilo_ebay(serializza_profilo_ebay(profilo))
        for campo, valore in nomi.items():
            self.assertEqual(ricaricato["impostazioni"][campo], valore)

    def test_regole_predefinite_nel_csv(self):
        impostazioni = Impostazioni(**profilo_ebay_predefinito()["impostazioni"])
        risultato = self.converti([prodotto(), prodotto("MODEL-RED-41", "MODEL-RED", "Rosso", "41")],
                                  impostazioni=impostazioni)
        self.assertEqual(risultato.errori, [])
        rows = self.leggi(risultato.file[2])
        parent = dict(zip(rows[1], rows[2]))
        self.assertEqual(parent["ShippingProfileName"], "Tariffa fissa:Altro corriere(EUR 5,00)/Tariff")
        self.assertEqual(parent["ReturnProfileName"], "Restituzione accettata,Acquirente,14 giorni")
        self.assertEqual(parent["PaymentProfileName"], "eBay Payments:Immediate pay")

    def test_profilo_json_rifiuta_versione_non_supportata(self):
        with self.assertRaisesRegex(ValueError, "Versione profilo"):
            carica_profilo_ebay('{"schema_version": 2}')

    def test_esportazione_seleziona_parent_con_tutte_le_varianti(self):
        righe = [prodotto(), prodotto("MODEL-RED-41", "MODEL-RED", "Rosso", "41"),
                 prodotto("OTHER-BLACK-40", "OTHER-BLACK", "Nero", "40")]
        cliente = FileCliente(righe, list(CHIAVI_RICHIESTE), {})
        self.assertEqual(modelli_cliente(cliente), ["MODEL", "OTHER"])
        risultato = converti_ebay(cliente, self.impostazioni, self.scelte, self.directory,
                                  modelli_selezionati={"MODEL"})
        self.assertEqual(risultato.errori, [])
        self.assertEqual([r["Modello"] for r in risultato.anteprima], ["MODEL"])
        rows = self.leggi(risultato.file[2])
        data = [dict(zip(rows[1], row)) for row in rows[2:]]
        self.assertEqual(len(data), 3)
        self.assertEqual([r["CustomLabel"] for r in data[1:]],
                         ["MODEL-BLACK-40", "MODEL-RED-41"])


if __name__ == "__main__":
    unittest.main()
