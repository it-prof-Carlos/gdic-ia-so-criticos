"""Cliente mínimo y tipado para el portal de datos abiertos (CKAN API v3).

Portal: https://datos.gob.ar  ·  Documentación CKAN: https://docs.ckan.org/en/latest/api/
"""
from __future__ import annotations

import csv
import io
import os
from typing import Any

import httpx

from .freshness import evaluar
from .security import MAX_BYTES, validar_url_recurso

BASE_URL = os.environ.get("GDIC_CKAN_URL", "https://datos.gob.ar").rstrip("/")
TIMEOUT = httpx.Timeout(20.0, connect=10.0)
UA = {"User-Agent": "gdic-ia-so-criticos/0.1 (datos abiertos; autor: Carlos Gallardo)"}


class CkanError(RuntimeError):
    pass


class CkanClient:
    def __init__(self, base_url: str = BASE_URL, client: httpx.Client | None = None):
        self.base_url = base_url
        self._client = client or httpx.Client(timeout=TIMEOUT, headers=UA, follow_redirects=False)

    def _action(self, accion: str, **params: Any) -> Any:
        try:
            r = self._client.get(f"{self.base_url}/api/3/action/{accion}", params=params)
            r.raise_for_status()
            data = r.json()
        except (httpx.HTTPError, ValueError) as e:
            raise CkanError(f"Error consultando {accion}: {e}") from e
        if not data.get("success"):
            raise CkanError(f"{accion} falló: {data.get('error')}")
        return data["result"]

    # ---- consultas -------------------------------------------------------
    def buscar(self, q: str, organismo: str | None = None, filas: int = 10, inicio: int = 0) -> dict:
        filas = max(1, min(int(filas), 50))
        params: dict[str, Any] = {"q": q, "rows": filas, "start": max(0, int(inicio)),
                                  "sort": "metadata_modified desc"}
        if organismo:
            params["fq"] = f'organization:"{organismo}"'
        res = self._action("package_search", **params)
        return {"total": res["count"], "datasets": [resumir(d) for d in res["results"]]}

    def dataset(self, id_: str) -> dict:
        d = self._action("package_show", id=id_)
        out = resumir(d)
        out["descripcion"] = d.get("notes")
        out["recursos"] = [
            {"id": r.get("id"), "nombre": r.get("name"), "formato": r.get("format"),
             "url": r.get("url"), "modificado": r.get("last_modified") or r.get("metadata_modified")}
            for r in d.get("resources", [])
        ]
        return out

    def organismos(self) -> list[dict]:
        orgs = self._action("organization_list", all_fields=True)
        return [{"id": o["name"], "titulo": o.get("title"), "datasets": o.get("package_count")} for o in orgs]

    def vista_previa(self, url: str, filas: int = 5) -> dict:
        """Descarga (con límite de tamaño) las primeras filas de un CSV."""
        validar_url_recurso(url)
        filas = max(1, min(int(filas), 20))
        buf = bytearray()
        try:
            with self._client.stream("GET", url) as r:
                r.raise_for_status()
                for chunk in r.iter_bytes():
                    buf.extend(chunk)
                    if len(buf) >= MAX_BYTES:
                        break
        except httpx.HTTPError as e:
            raise CkanError(f"No se pudo descargar el recurso: {e}") from e
        texto = buf.decode("utf-8", errors="replace")
        lector = csv.reader(io.StringIO(texto))
        encabezado = next(lector, [])
        muestra = [fila for _, fila in zip(range(filas), lector)]
        return {"columnas": encabezado, "filas": muestra, "truncado": len(buf) >= MAX_BYTES}


def resumir(d: dict) -> dict:
    org = (d.get("organization") or {})
    return {
        "id": d.get("name") or d.get("id"),
        "titulo": d.get("title"),
        "organismo": org.get("title"),
        "organismo_id": org.get("name"),
        "modificado": d.get("metadata_modified"),
        "actualidad": evaluar(d.get("metadata_modified")),
        "formatos": sorted({(r.get("format") or "").upper() for r in d.get("resources", []) if r.get("format")}),
        "etiquetas": [t.get("name") for t in d.get("tags", [])][:10],
        "url": f"{BASE_URL}/dataset/{d.get('name')}" if d.get("name") else None,
    }
