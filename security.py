"""Controles de seguridad para descargas de recursos (anti-SSRF, límites de tamaño)."""
from __future__ import annotations

import ipaddress
import socket
from urllib.parse import urlparse

DOMINIOS_PERMITIDOS_SUFIJOS = (".gob.ar",)
MAX_BYTES = 2 * 1024 * 1024  # 2 MB por vista previa


class UrlNoPermitida(ValueError):
    pass


def validar_url_recurso(url: str) -> str:
    """Solo https hacia dominios *.gob.ar que no resuelvan a IPs privadas/locales."""
    p = urlparse(url)
    if p.scheme != "https":
        raise UrlNoPermitida("Solo se permiten URLs https.")
    host = (p.hostname or "").lower()
    if not host or not any(host == s[1:] or host.endswith(s) for s in DOMINIOS_PERMITIDOS_SUFIJOS):
        raise UrlNoPermitida(f"Dominio no permitido: {host or '(vacío)'}")
    try:
        for info in socket.getaddrinfo(host, 443, proto=socket.IPPROTO_TCP):
            ip = ipaddress.ip_address(info[4][0])
            if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved:
                raise UrlNoPermitida("El host resuelve a una dirección no pública.")
    except socket.gaierror:
        raise UrlNoPermitida("No se pudo resolver el host.")
    return url
