from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
TEMPLATE_DIR = ROOT / "template"
TEMPLATE_SHOES = TEMPLATE_DIR / "SHOES.xlsm"

FILES = ("defaults", "categorie", "lookup", "testi", "valori_amazon", "correzioni")


def carica_config(config_dir: Path = CONFIG_DIR) -> dict:
    cfg = {}
    for name in FILES:
        p = config_dir / f"{name}.yaml"
        with open(p, encoding="utf-8") as f:
            cfg[name] = yaml.safe_load(f) or {}
    return cfg


def salva_correzioni(correzioni: dict, config_dir: Path = CONFIG_DIR) -> None:
    """correzioni: {campo_short: {vecchio: nuovo}}. Unisce con quelle già salvate."""
    path = config_dir / "correzioni.yaml"
    attuali = yaml.safe_load(path.read_text(encoding="utf-8")) or {} if path.exists() else {}
    for campo, mappa in correzioni.items():
        attuali.setdefault(campo, {}).update(mappa)
    testa = ("# Sostituzioni di valore applicate dopo la conversione, su tutte le righe.\n"
             "#   campo_tecnico:\n#     \"valore attuale\": \"valore nuovo\"\n")
    path.write_text(testa + yaml.safe_dump(attuali, allow_unicode=True, sort_keys=True), encoding="utf-8")


def aggiungi_stub_categoria(nome: str, config_dir: Path = CONFIG_DIR) -> None:
    """Appende una voce vuota a categorie.yaml per una categoria scarpe mai vista."""
    path = config_dir / "categorie.yaml"
    testo = path.read_text(encoding="utf-8")
    if f"\n{nome}:" in testo or testo.startswith(f"{nome}:"):
        return
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"\n# TODO: profilo generato automaticamente, compilare (vedi _generico)\n{nome}: {{}}\n")
