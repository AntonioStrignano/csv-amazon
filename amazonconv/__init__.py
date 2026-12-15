import warnings

# il template Amazon usa estensioni Excel che openpyxl scarta: innocuo
warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")

from .template import TemplateAmazon
from .reader_cliente import leggi_cliente, FileCliente
from .mapper import Mapper, Conversione, Avviso
from .writer import scrivi_xlsm, scrivi_txt
from .config import carica_config

__all__ = [
    "TemplateAmazon", "leggi_cliente", "FileCliente", "Mapper", "Conversione",
    "Avviso", "scrivi_xlsm", "scrivi_txt", "carica_config",
]
