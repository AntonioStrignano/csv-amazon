"""CLI: converte un file cliente nel template Amazon SHOES.

    .venv/bin/python convert.py "template/2026-11-25_caricamento nuovo prodotto ADM AW26 (1).xlsx" --limit 2
"""
import argparse
from datetime import datetime
from pathlib import Path

from amazonconv import TemplateAmazon, Mapper, leggi_cliente, scrivi_xlsm, scrivi_txt, carica_config
from amazonconv.config import TEMPLATE_SHOES, ROOT


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", help="xlsx/csv del cliente")
    ap.add_argument("--limit", type=int, help="solo i primi N modelli (test)")
    ap.add_argument("-o", "--out", default=str(ROOT / "output"))
    args = ap.parse_args()

    cfg = carica_config()
    t = TemplateAmazon(TEMPLATE_SHOES)
    fc = leggi_cliente(args.file)
    conv = Mapper(cfg, t).converti(fc, args.limit)

    print(f"righe cliente: {conv.n_righe_cliente}  escluse: {conv.n_escluse}")
    print(f"parent: {len(conv.parent)}  child: {len(conv.child)}")
    print("categorie:", {k: f"{v['righe']} ({v['profilo']})" for k, v in conv.categorie.items()})
    print("brand:", dict(conv.brand))
    for liv in ("errore", "avviso", "assunto"):
        for a in conv.avvisi:
            if a.livello == liv:
                extra = " ".join(x for x in (a.campo and f"[{a.campo}]", a.sku and f"({a.sku})") if x)
                print(f"  {liv.upper():8} {a.messaggio} {extra}")

    if not conv.righe:
        return
    out = Path(args.out)
    out.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M")
    (out / f"AMAZON_SHOES_{stamp}.xlsm").write_bytes(scrivi_xlsm(conv.righe, t))
    (out / f"AMAZON_SHOES_{stamp}.txt").write_bytes(scrivi_txt(conv.righe, t))
    print(f"scritto {out}/AMAZON_SHOES_{stamp}.xlsm / .txt")


if __name__ == "__main__":
    main()
