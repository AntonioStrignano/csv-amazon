# Handoff

- Il workbook aggiornato espone `manufacturing_country`; nel campione verificato tutte le 21 righe riportano `China`.
- Amazon: `manufacturing_country` sovrascrive il default `paese_origine` se valorizzato (`China` → `Cina`); se vuoto resta il default configurato.
- eBay: `manufacturing_country` popola `C:Paese di origine` sul parent; paese e ruolo della persona responsabile FOCUS restano distinti (`IT`). Un gruppo parent con paesi di produzione misti viene segnalato.
- Report eBay: `ResponsiblePerson.Types.Type` rifiutava `Business`; la documentazione Trading API ammette solo `EUResponsiblePerson`. Default, normalizzazione dei profili JSON legacy e selettore UI aggiornati localmente.
- Verifica workbook reale: entrambi i parent escono con tipo `EUResponsiblePerson`, paese responsabile `IT` e origine prodotto `Cina`. Suite completa: 15 test OK. Fix locale non committato/non pushato: il push è a carico dell'utente.