"""Evaluación de actualidad de los datasets.

El portal publica datos que, como se advierte, no siempre están al día.
Para decisiones de seguridad en infraestructura crítica, saber *qué tan viejo*
es un dato es tan importante como el dato mismo.
"""
from __future__ import annotations

from datetime import datetime, timezone

VIGENTE_DIAS = 180
DESACTUALIZADO_DIAS = 730


def parse_fecha(valor: str | None) -> datetime | None:
    if not valor:
        return None
    try:
        dt = datetime.fromisoformat(valor.replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def evaluar(valor: str | None, ahora: datetime | None = None) -> dict:
    """Devuelve edad en días y semáforo: vigente / desactualizado / obsoleto / sin_fecha."""
    ahora = ahora or datetime.now(timezone.utc)
    dt = parse_fecha(valor)
    if dt is None:
        return {"dias": None, "estado": "sin_fecha", "riesgo": "alto",
                "nota": "Sin fecha de modificación: no se puede confiar en su vigencia."}
    dias = max((ahora - dt).days, 0)
    if dias <= VIGENTE_DIAS:
        estado, riesgo = "vigente", "bajo"
    elif dias <= DESACTUALIZADO_DIAS:
        estado, riesgo = "desactualizado", "medio"
    else:
        estado, riesgo = "obsoleto", "alto"
    return {"dias": dias, "estado": estado, "riesgo": riesgo,
            "nota": f"Última modificación hace {dias} días."}
