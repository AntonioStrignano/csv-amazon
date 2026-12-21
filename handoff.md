# Handoff

- Il workbook aggiornato espone `manufacturing_country`; nel campione verificato tutte le 21 righe riportano `China`.
- Amazon: `manufacturing_country` sovrascrive il default `paese_origine` se valorizzato (`China` → `Cina`); se vuoto resta il default configurato.
- eBay: `manufacturing_country` popola `C:Paese di origine` sul parent; paese e ruolo della persona responsabile FOCUS restano distinti (`IT`). Un gruppo parent con paesi di produzione misti viene segnalato.
- I test devono coprire `China` → `Cina` per entrambi i marketplace e la normalizzazione JSON del paese della persona responsabile.
- Ultimo errore noto: il test `test_profilo_json_predefinito_round_trip` confrontava un input legacy `Italy` con il risultato normalizzato `IT`; il confronto è stato corretto.