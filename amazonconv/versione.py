import subprocess

from .config import ROOT


def versione_commit() -> str:
    try:
        risultato = subprocess.run(
            ["git", "log", "-1", "--format=%h%n%s%n%cI"],
            cwd=ROOT, capture_output=True, text=True, timeout=3, check=True,
        )
    except (OSError, subprocess.SubprocessError):
        return "non disponibile"

    dettagli = risultato.stdout.strip().splitlines()
    return " · ".join(dettagli) if len(dettagli) == 3 else "non disponibile"
