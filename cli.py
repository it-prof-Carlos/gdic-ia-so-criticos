"""CLI simple: python -m gdic.cli mineria --provincia Salta"""
from __future__ import annotations

import argparse
import json

from .analysis import buscar_por_sector, informe_calidad
from .ckan_client import CkanClient


def main() -> None:
    ap = argparse.ArgumentParser(description="Consulta de datos abiertos para infraestructura crítica")
    ap.add_argument("sector")
    ap.add_argument("--provincia")
    a = ap.parse_args()
    r = buscar_por_sector(CkanClient(), a.sector, a.provincia)
    print(json.dumps({"informe": informe_calidad(r["datasets"]), **r}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
