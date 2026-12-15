#!/bin/zsh
# Doppio click: avvia l'app nel browser. Chiudere questa finestra per spegnerla.
cd "$(dirname "$0")"

if [[ ! -x .venv/bin/python ]]; then
  echo "Creo l'ambiente Python (solo la prima volta)…"
  python3 -m venv .venv || { echo "python3 non trovato"; read -k1; exit 1; }
fi
.venv/bin/python -c "import streamlit, openpyxl, yaml, pandas" 2>/dev/null || .venv/bin/pip install -q -r requirements.txt

exec .venv/bin/python -m streamlit run app.py --server.headless false --browser.gatherUsageStats false
