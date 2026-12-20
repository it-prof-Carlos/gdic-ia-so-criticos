"""Taxonomía de sectores de infraestructura crítica y provincias del norte argentino.

Los términos de búsqueda se usan para consultar el portal de datos abiertos
(CKAN) de forma dirigida. Son editables: ajustá `SECTORES` a tu caso de uso.
"""

SECTORES: dict[str, dict] = {
    "mineria": {
        "titulo": "Minería y minerales críticos (litio, tierras raras)",
        "terminos": ["minería", "litio", "salares", "minerales", "proyectos mineros", "yacimientos"],
    },
    "energia": {
        "titulo": "Energía eléctrica, gas e hidrocarburos",
        "terminos": ["energía eléctrica", "generación", "transporte de energía", "gas", "petróleo", "renovables"],
    },
    "telecom_datacenters": {
        "titulo": "Telecomunicaciones, conectividad y centros de datos",
        "terminos": ["telecomunicaciones", "conectividad", "internet", "fibra óptica", "antenas", "centros de datos"],
    },
    "turismo_hoteleria": {
        "titulo": "Turismo y hotelería (cadenas con infraestructura especial)",
        "terminos": ["alojamiento", "hoteles", "turismo", "establecimientos hoteleros", "ocupación hotelera"],
    },
    "agua_saneamiento": {
        "titulo": "Agua y saneamiento",
        "terminos": ["agua potable", "saneamiento", "cloacas", "recursos hídricos", "embalses"],
    },
    "transporte_fronteras": {
        "titulo": "Transporte, pasos y controles de frontera",
        "terminos": ["pasos fronterizos", "aduana", "migraciones", "rutas", "ferrocarril", "aeropuertos"],
    },
    "salud": {
        "titulo": "Salud (establecimientos críticos)",
        "terminos": ["establecimientos de salud", "hospitales", "REFES"],
    },
}

PROVINCIAS_NORTE: list[str] = [
    "Salta", "Jujuy", "Catamarca", "Tucumán", "Formosa", "Chaco",
    "Misiones", "Corrientes", "Santiago del Estero", "La Rioja",
]

# Provincias que lindan con la Triple Frontera Norte (Argentina-Bolivia-Paraguay)
TRIPLE_FRONTERA_NORTE: list[str] = ["Salta", "Formosa", "Jujuy"]
