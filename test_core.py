from datetime import datetime, timezone

import pytest

from gdic.analysis import informe_calidad
from gdic.ckan_client import resumir
from gdic.freshness import evaluar
from gdic.security import UrlNoPermitida, validar_url_recurso

AHORA = datetime(2026, 12, 20, tzinfo=timezone.utc)


def test_estados():
    assert evaluar("2026-11-01T00:00:00", AHORA)["estado"] == "vigente"
    assert evaluar("2025-12-01T00:00:00", AHORA)["estado"] == "desactualizado"
    assert evaluar("2020-01-01T00:00:00", AHORA)["estado"] == "obsoleto"
    assert evaluar(None, AHORA)["estado"] == "sin_fecha"
    assert evaluar("basura", AHORA)["estado"] == "sin_fecha"


def test_informe():
    ds = [{"actualidad": {"estado": "obsoleto"}}] * 4
    inf = informe_calidad(ds)
    assert inf["porcentaje_vigente"] == 0 and "desactualizados" in inf["lectura"]


def test_resumir():
    d = {"name": "x", "title": "T", "metadata_modified": "2020-01-01T00:00:00",
         "organization": {"title": "Org", "name": "org"}, "resources": [{"format": "csv"}], "tags": [{"name": "a"}]}
    r = resumir(d)
    assert r["formatos"] == ["CSV"] and r["actualidad"]["estado"] == "obsoleto"


@pytest.mark.parametrize("url", [
    "http://datos.gob.ar/a.csv", "https://evil.com/a.csv", "https://datos.gob.ar.evil.com/a.csv",
    "https://localhost/a.csv", "file:///etc/passwd",
])
def test_url_bloqueada(url):
    with pytest.raises(UrlNoPermitida):
        validar_url_recurso(url)
