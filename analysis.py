"""Búsquedas orientadas a infraestructura crítica y reporte de calidad/riesgo de datos."""
from __future__ import annotations

from .catalog import PROVINCIAS_NORTE, SECTORES
from .ckan_client import CkanClient


def buscar_por_sector(cliente: CkanClient, sector: str, provincia: str | None = None,
                      filas_por_termino: int = 5) -> dict:
    if sector not in SECTORES:
        raise ValueError(f"Sector desconocido. Opciones: {', '.join(SECTORES)}")
    if provincia and provincia not in PROVINCIAS_NORTE:
        raise ValueError(f"Provincia fuera del alcance. Opciones: {', '.join(PROVINCIAS_NORTE)}")
    vistos: dict[str, dict] = {}
    for termino in SECTORES[sector]["terminos"]:
        q = f"{termino} {provincia}" if provincia else termino
        for d in cliente.buscar(q, filas=filas_por_termino)["datasets"]:
            vistos.setdefault(d["id"], d)
    datasets = sorted(vistos.values(), key=lambda d: d["modificado"] or "", reverse=True)
    return {"sector": SECTORES[sector]["titulo"], "provincia": provincia,
            "cantidad": len(datasets), "datasets": datasets}


def informe_calidad(datasets: list[dict]) -> dict:
    """Resumen de actualidad: cuántos datos son confiables para uso operativo."""
    conteo = {"vigente": 0, "desactualizado": 0, "obsoleto": 0, "sin_fecha": 0}
    for d in datasets:
        conteo[d["actualidad"]["estado"]] += 1
    total = len(datasets) or 1
    pct_vigente = round(100 * conteo["vigente"] / total, 1)
    if pct_vigente >= 60:
        lectura = "Cobertura razonable; verificar igualmente la fuente primaria."
    elif pct_vigente >= 25:
        lectura = "Cobertura parcial: complementar con fuentes sectoriales y relevamiento propio."
    else:
        lectura = ("Datos mayormente desactualizados: no usar como única fuente para decisiones "
                   "operativas de seguridad.")
    return {"total": len(datasets), "conteo": conteo, "porcentaje_vigente": pct_vigente, "lectura": lectura}
