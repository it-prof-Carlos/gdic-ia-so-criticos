"""Genera las 3 imágenes ilustrativas del frontend (datos de EJEMPLO, no reales)."""
import cairosvg
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "docs" / "images"
BG, PANEL, TXT, MUT, ACC = "#0f172a", "#1e293b", "#e2e8f0", "#94a3b8", "#38bdf8"
COL = {"vigente": "#22c55e", "desactualizado": "#f59e0b", "obsoleto": "#ef4444"}
F = "font-family='DejaVu Sans, Arial, sans-serif'"


def head(sub):
    return (f"<rect width='1280' height='720' fill='{BG}'/>"
            f"<rect width='1280' height='64' fill='{PANEL}'/>"
            f"<text x='28' y='40' fill='{TXT}' font-size='22' font-weight='bold' {F}>GDIC · Infraestructuras Críticas · SO Distribuidos</text>"
            f"<text x='1252' y='40' fill='{MUT}' font-size='14' text-anchor='end' {F}>{sub}</text>"
            f"<text x='28' y='704' fill='{MUT}' font-size='12' {F}>Mockup ilustrativo con datos de ejemplo · Autor: Carlos Gallardo · Desarrollado y probado con asistencia de IA</text>")


def svg(body):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='1280' height='720' viewBox='0 0 1280 720'>{body}</svg>"


def card(x, y, w, h, title, value, color=ACC):
    return (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='12' fill='{PANEL}'/>"
            f"<text x='{x+18}' y='{y+30}' fill='{MUT}' font-size='14' {F}>{title}</text>"
            f"<text x='{x+18}' y='{y+75}' fill='{color}' font-size='40' font-weight='bold' {F}>{value}</text>")


# 1) Consulta por sector
rows = [("Proyectos mineros en operación", "Min. Economía", "obsoleto", "1.320 d"),
        ("Salares y concesiones de litio", "Sec. de Minería", "desactualizado", "410 d"),
        ("Generación eléctrica por central", "Sec. de Energía", "vigente", "35 d"),
        ("Accesos y conectividad por localidad", "ENACOM", "vigente", "92 d"),
        ("Pasos fronterizos habilitados", "Min. Seguridad", "desactualizado", "602 d")]
b = head("Consulta por sector")
b += f"<rect x='28' y='88' width='300' height='590' rx='12' fill='{PANEL}'/>"
for i, (l, v) in enumerate([("Sector", "Minería y minerales críticos"), ("Provincia", "Salta"), ("Alcance", "Triple Frontera Norte")]):
    y = 120 + i * 90
    b += f"<text x='48' y='{y}' fill='{MUT}' font-size='13' {F}>{l}</text><rect x='48' y='{y+10}' width='260' height='40' rx='8' fill='{BG}' stroke='#334155'/><text x='60' y='{y+36}' fill='{TXT}' font-size='14' {F}>{v}</text>"
b += f"<rect x='48' y='410' width='260' height='44' rx='8' fill='{ACC}'/><text x='178' y='438' fill='{BG}' font-size='16' font-weight='bold' text-anchor='middle' {F}>Consultar</text>"
b += card(350, 88, 220, 100, "Datasets", "5") + card(586, 88, 220, 100, "Vigentes", "2", COL["vigente"]) + card(822, 88, 220, 100, "Desactualizados", "2", COL["desactualizado"]) + card(1058, 88, 194, 100, "Obsoletos", "1", COL["obsoleto"])
b += f"<rect x='350' y='204' width='902' height='46' rx='10' fill='#422006'/><text x='368' y='233' fill='#fbbf24' font-size='15' {F}>Cobertura parcial: complementar con fuentes sectoriales y relevamiento propio.</text>"
b += f"<rect x='350' y='266' width='902' height='412' rx='12' fill='{PANEL}'/>"
for x, t in [(370, "Título"), (730, "Organismo"), (930, "Estado"), (1120, "Edad")]:
    b += f"<text x='{x}' y='298' fill='{MUT}' font-size='13' font-weight='bold' {F}>{t}</text>"
for i, (t, o, e, d) in enumerate(rows):
    y = 340 + i * 60
    b += f"<line x1='370' y1='{y-28}' x2='1232' y2='{y-28}' stroke='#334155'/><text x='370' y='{y}' fill='{TXT}' font-size='15' {F}>{t}</text><text x='730' y='{y}' fill='{MUT}' font-size='14' {F}>{o}</text><circle cx='938' cy='{y-5}' r='7' fill='{COL[e]}'/><text x='954' y='{y}' fill='{TXT}' font-size='14' {F}>{e}</text><text x='1120' y='{y}' fill='{MUT}' font-size='14' {F}>{d}</text>"
(OUT / "01_consulta_por_sector.png").write_bytes(cairosvg.svg2png(bytestring=svg(b).encode()))

# 2) Informe de actualidad
b = head("Informe de actualidad por sector")
b += f"<text x='28' y='110' fill='{TXT}' font-size='20' font-weight='bold' {F}>Porcentaje de datos vigentes por sector (Salta, ejemplo)</text>"
data = [("Minería", 12), ("Energía", 64), ("Telecom / Centros de datos", 41), ("Turismo / Hotelería", 28), ("Agua y saneamiento", 18), ("Transporte y fronteras", 9), ("Salud", 55)]
for i, (n, p) in enumerate(data):
    y = 150 + i * 70
    c = COL["vigente"] if p >= 60 else COL["desactualizado"] if p >= 25 else COL["obsoleto"]
    b += f"<text x='28' y='{y+28}' fill='{TXT}' font-size='15' {F}>{n}</text><rect x='300' y='{y+8}' width='800' height='30' rx='8' fill='{PANEL}'/><rect x='300' y='{y+8}' width='{8*p}' height='30' rx='8' fill='{c}'/><text x='1120' y='{y+30}' fill='{TXT}' font-size='15' font-weight='bold' {F}>{p}%</text>"
b += f"<text x='300' y='660' fill='{MUT}' font-size='13' {F}>■ ≥60% confiable  ·  ■ 25–59% parcial  ·  ■ &lt;25% no usar como única fuente</text>"
(OUT / "02_informe_actualidad.png").write_bytes(cairosvg.svg2png(bytestring=svg(b).encode()))

# 3) Asistente MCP
b = head("Cliente MCP (chat con herramientas)")
b += f"<rect x='28' y='88' width='1224' height='590' rx='12' fill='{PANEL}'/>"
b += f"<rect x='640' y='110' width='592' height='60' rx='12' fill='#075985'/><text x='658' y='146' fill='white' font-size='15' {F}>¿Qué tan confiables son los datos de minería en Salta?</text>"
b += f"<rect x='48' y='190' width='640' height='34' rx='8' fill='{BG}'/><text x='62' y='212' fill='{ACC}' font-size='13' font-family='DejaVu Sans Mono, monospace'>informe_actualidad_sector(sector='mineria', provincia='Salta')</text>"
b += f"<rect x='48' y='244' width='760' height='200' rx='12' fill='{BG}'/>"
for i, t in enumerate(["Resultado (ejemplo):", "• 5 datasets encontrados · 20% vigentes", "• Datos mayormente desactualizados: no usar como única", "  fuente para decisiones operativas de seguridad.", "• Recomendación: verificar con fuente primaria y relevamiento propio."]):
    b += f"<text x='68' y='{278+i*32}' fill='{TXT}' font-size='15' {F}>{t}</text>"
b += f"<rect x='48' y='610' width='1000' height='46' rx='10' fill='{BG}' stroke='#334155'/><text x='64' y='639' fill='{MUT}' font-size='14' {F}>Preguntá por un sector, provincia o dataset…</text>"
b += f"<rect x='1060' y='610' width='172' height='46' rx='10' fill='{ACC}'/><text x='1146' y='639' fill='{BG}' font-size='15' font-weight='bold' text-anchor='middle' {F}>Enviar</text>"
(OUT / "03_asistente_mcp.png").write_bytes(cairosvg.svg2png(bytestring=svg(b).encode()))
