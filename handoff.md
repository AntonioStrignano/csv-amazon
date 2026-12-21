# Handoff

- eBay: i tre campi per incollare i nomi delle regole di spedizione, restituzione e pagamento sono evidenziati nella UI. Il default richiesto è `amazingshoes`, ma i nomi effettivi vanno copiati dal gestore delle regole eBay e verificati con un caricamento di prova; i JSON salvati conservano i valori espliciti. Test aggiunti per conservazione nel JSON e scrittura dei tre nomi nel CSV.
- Il workbook aggiornato espone `manufacturing_country`; nel campione verificato tutte le 21 righe riportano `China`.
- Amazon: `manufacturing_country` sovrascrive il default `paese_origine` se valorizzato (`China` → `Cina`); se vuoto resta il default configurato.
- eBay: `manufacturing_country` popola `C:Paese di origine` sul parent; paese e ruolo della persona responsabile FOCUS restano distinti (`IT`). Un gruppo parent con paesi di produzione misti viene segnalato.
- Report eBay: `ResponsiblePerson.Types.Type` rifiutava `Business`; la documentazione Trading API ammette solo `EUResponsiblePerson`. Default, normalizzazione dei profili JSON legacy e selettore UI aggiornati localmente.
- Verifica workbook reale: entrambi i parent escono con tipo `EUResponsiblePerson`, paese responsabile `IT` e origine prodotto `Cina`. Suite completa: 15 test OK. Fix locale non committato/non pushato: il push è a carico dell'utente.