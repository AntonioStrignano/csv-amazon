from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT / "config"
TEMPLATE_DIR = ROOT / "template"
TEMPLATE_SHOES = TEMPLATE_DIR / "SHOES.xlsm"

FILES = ("defaults", "categorie", "lookup", "testi")


def carica_config(config_dir: Path = CONFIG_DIR) -> dict:
    cfg = {}
    for name in FILES:
        with open(config_dir / f"{name}.yaml", encoding="utf-8") as f:
            cfg[name] = yaml.safe_load(f) or {}
    return cfg


def aggiungi_stub_categoria(nome: str, config_dir: Path = CONFIG_DIR) -> None:
    """Appende una voce vuota a categorie.yaml per una categoria scarpe mai vista."""
    path = config_dir / "categorie.yaml"
    testo = path.read_text(encoding="utf-8")
    if f"\n{nome}:" in testo or testo.startswith(f"{nome}:"):
        return
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"\n# TODO: profilo generato automaticamente, compilare (vedi _generico)\n{nome}: {{}}\n")
