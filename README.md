# Proyecto Gestión de Datos en Infraestructuras Críticas · SO Distribuidos

**Gestión de Datos y Ciberseguridad en IA para Sistemas Operativos Distribuidos en infraestructuras críticas operativas en sobre el  norte de la Republica  Argentina.**

Servidor **MCP (Model Context Protocol)** y dashboard que permiten a un asistente de IA (o a una persona) consultar los **datos abiertos de Argentina** ([datos.gob.ar](https://datos.gob.ar)) orientados a infraestructuras críticas operativas, y que **mide qué tan actualizados y confiables son esos datos** antes de usarlos para decisiones de seguridad.

> **Autor:** Carlos Gallardo — Especialista en Inteligencia Criminal y Ciberseguridad en IA · Salta, Argentina
> **Transparencia sobre IA:** esta herramienta fue desarrollada y probada con asistencia de inteligencia artificial (Claude, de Anthropic). El diseño, la dirección técnica y la revisión son del autor.

## Imágenes del frontend (mockups ilustrativos, datos de ejemplo)

<img width="1125" height="596" alt="Captura de pantalla 2026-12-20 175827" src="https://github.com/user-attachments/assets/33ca88f8-b4a5-4a8d-b340-777b87bded1a" />

<img width="1113" height="584" alt="Captura de pantalla 2026-12-20 175856" src="https://github.com/user-attachments/assets/dea9fbbf-dfc4-45f8-af28-83550f7866ca" />

<img width="1116" height="599" alt="Captura de pantalla 2026-12-20 175916" src="https://github.com/user-attachments/assets/b40ec506-ec9f-4cd3-9bbb-6f2c500237d9" />


## ¿Qué problema resuelve?

El portal nacional reúne más de 1200 datasets de 45 organismos, pero **parte de la información no está al día**. En infraestructura crítica, un dato viejo usado sin saberlo es un riesgo. Este proyecto:

1. Busca datasets por **sector crítico** y **provincia del norte**.
2. Clasifica cada dataset como `vigente` (≤180 días), `desactualizado` (≤730) u `obsoleto`.
3. Emite un **informe de confiabilidad** por sector con una lectura en lenguaje claro.
4. Descarga vistas previas de CSV con **controles anti-SSRF** (solo `https` a `*.gob.ar`, sin IPs privadas, máx. 2 MB).

### Sectores y alcance

Minería y minerales críticos (litio, tierras raras) · Energía · Telecomunicaciones y centros de datos · Turismo y hotelería · Agua y saneamiento · Transporte y fronteras · Salud. Provincias: Salta, Jujuy, Catamarca, Tucumán, Formosa, Chaco, Misiones, Corrientes, Santiago del Estero, La Rioja (con foco en la **Triple Frontera Norte**).

**Alcance honesto:** el portal publica datos agregados de organismos públicos. No contiene inventarios de instalaciones privadas (por ejemplo, una cadena hotelera concreta o un centro de datos específico); para esos casos la herramienta devuelve datos sectoriales/estadísticos (alojamiento, conectividad, etc.) y señala cuándo la cobertura es insuficiente. **No realiza escaneos ni accede a sistemas de terceros: solo consulta datos abiertos.**

## Arquitectura

```
Cliente MCP (Claude Desktop, etc.)  ──►  gdic.mcp_server  ──►  CKAN API de datos.gob.ar
Dashboard Streamlit                 ──►  gdic.analysis / freshness / security
```

Herramientas MCP: `listar_sectores`, `buscar_datasets`, `buscar_infraestructura_critica`, `obtener_dataset`, `informe_actualidad_sector`, `vista_previa_recurso`, `listar_organismos`.

## Instalación

```bash
git clone https://github.com/CharlyGS/gdic-ia-so-criticos.git
cd gdic-ia-so-criticos
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
pytest -q
```

### Usar el servidor MCP

```bash
python -m gdic.mcp_server
```

Configuración de ejemplo para Claude Desktop (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "gdic": { "command": "/ruta/a/.venv/bin/python", "args": ["-m", "gdic.mcp_server"] }
  }
}
```

### Dashboard y CLI

```bash
streamlit run app/dashboard.py
python -m gdic.cli mineria --provincia Salta
```

## Estado y limitaciones

- Cliente basado en la API estándar CKAN v3 de datos.gob.ar. Los tests unitarios (actualidad, seguridad, resumen) pasan; **antes de publicar probá una consulta real contra el portal desde tu red** (`python -m gdic.cli energia --provincia Salta`), porque el portal puede cambiar campos o endpoints.
- Las imágenes de `docs/images` son mockups ilustrativos con datos de ejemplo (se regeneran con `python tools/make_mockups.py`); reemplazalas por capturas reales del dashboard cuando lo ejecutes.
- Los términos de búsqueda por sector (`src/gdic/catalog.py`) son un punto de partida editable.

## Datos, licencias y atribución

- Los datos provienen del Portal Nacional de Datos Abiertos (Secretaría de Innovación, Ciencia y Tecnología, Jefatura de Gabinete de Ministros). Respetá la licencia de cada dataset.
- Este código es original y se distribuye bajo **licencia MIT** (ver `LICENSE`). Está inspirado en la idea de usar MCP sobre datos abiertos argentinos; si incorporás código de otros proyectos, conservá su licencia y atribuí a su autor/a (ver `NOTICE.md`).

## Roadmap

- Capa de monitoreo de cambios (alertas cuando un dataset crítico se actualiza o queda obsoleto).
- Cruce con fuentes sectoriales (energía, minería) y datos geoespaciales.
- Evaluación de riesgo con modelos de IA (detección de anomalías en series operativas).
- Docker y CI (GitHub Actions).

## Cómo citar / contacto

Carlos Gallardo · [LinkedIn](https://www.linkedin.com/in/carlos-gallardo-746059194) · [GitHub](https://github.com/CharlyGS)
