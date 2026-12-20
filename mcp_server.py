"""Servidor MCP (Model Context Protocol) para consultar datos abiertos de Argentina
con foco en infraestructuras críticas del norte del país.

Ejecutar:  python -m gdic.mcp_server
"""
from __future__ import annotations

import json

from mcp.server.fastmcp import FastMCP

from .analysis import buscar_por_sector, informe_calidad
from .catalog import PROVINCIAS_NORTE, SECTORES
from .ckan_client import CkanClient, CkanError

mcp = FastMCP("gdic-infraestructuras-criticas")
_cliente: CkanClient | None = None


def cliente() -> CkanClient:
    global _cliente
    if _cliente is None:
        _cliente = CkanClient()
    return _cliente


def _json(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2)


def _seguro(fn):
    try:
        return _json(fn())
    except (CkanError, ValueError) as e:
        return _json({"error": str(e)})


@mcp.tool()
def listar_sectores() -> str:
    """Lista los sectores de infraestructura crítica y las provincias del norte soportadas."""
    return _json({"sectores": {k: v["titulo"] for k, v in SECTORES.items()},
                  "provincias": PROVINCIAS_NORTE})


@mcp.tool()
def buscar_datasets(consulta: str, organismo: str | None = None, filas: int = 10) -> str:
    """Búsqueda libre en datos.gob.ar. Cada resultado incluye su estado de actualidad."""
    return _seguro(lambda: cliente().buscar(consulta, organismo, filas))


@mcp.tool()
def buscar_infraestructura_critica(sector: str, provincia: str | None = None) -> str:
    """Busca datasets de un sector crítico (ver listar_sectores), opcionalmente por provincia del norte."""
    return _seguro(lambda: buscar_por_sector(cliente(), sector, provincia))


@mcp.tool()
def obtener_dataset(id_dataset: str) -> str:
    """Metadatos completos y recursos descargables de un dataset."""
    return _seguro(lambda: cliente().dataset(id_dataset))


@mcp.tool()
def informe_actualidad_sector(sector: str, provincia: str | None = None) -> str:
    """Informe de confiabilidad: qué porcentaje de datos del sector está vigente."""
    def _run():
        r = buscar_por_sector(cliente(), sector, provincia)
        return {"sector": r["sector"], "provincia": provincia, **informe_calidad(r["datasets"])}
    return _seguro(_run)


@mcp.tool()
def vista_previa_recurso(url: str, filas: int = 5) -> str:
    """Primeras filas de un CSV. Solo https a dominios *.gob.ar, máx. 2 MB (anti-SSRF)."""
    return _seguro(lambda: cliente().vista_previa(url, filas))


@mcp.tool()
def listar_organismos() -> str:
    """Organismos publicadores del portal con su cantidad de datasets."""
    return _seguro(lambda: cliente().organismos())


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
