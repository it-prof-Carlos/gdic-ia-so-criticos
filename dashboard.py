"""Frontend Streamlit.  Ejecutar:  streamlit run app/dashboard.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pandas as pd
import streamlit as st

from gdic.analysis import buscar_por_sector, informe_calidad
from gdic.catalog import PROVINCIAS_NORTE, SECTORES
from gdic.ckan_client import CkanClient, CkanError

st.set_page_config(page_title="GDIC · Infraestructuras Críticas", page_icon="🛡️", layout="wide")
st.title("🛡️ Gestión de Datos en Infraestructuras Críticas · SO Distribuidos")
st.caption("Ciberseguridad en IA · Datos abiertos de datos.gob.ar · Autor: Carlos Gallardo (desarrollado y probado con asistencia de IA)")

cli = CkanClient()
with st.sidebar:
    sector = st.selectbox("Sector", list(SECTORES), format_func=lambda k: SECTORES[k]["titulo"])
    prov = st.selectbox("Provincia", ["(todas)"] + PROVINCIAS_NORTE)
    buscar = st.button("Consultar", type="primary")

if buscar:
    try:
        r = buscar_por_sector(cli, sector, None if prov == "(todas)" else prov)
    except CkanError as e:
        st.error(str(e)); st.stop()
    inf = informe_calidad(r["datasets"])
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Datasets", inf["total"]); c2.metric("Vigentes", inf["conteo"]["vigente"])
    c3.metric("Desactualizados", inf["conteo"]["desactualizado"]); c4.metric("Obsoletos", inf["conteo"]["obsoleto"])
    (st.success if inf["porcentaje_vigente"] >= 60 else st.warning)(inf["lectura"])
    df = pd.DataFrame([{"Título": d["titulo"], "Organismo": d["organismo"],
                        "Estado": d["actualidad"]["estado"], "Días": d["actualidad"]["dias"],
                        "Formatos": ", ".join(d["formatos"]), "Enlace": d["url"]} for d in r["datasets"]])
    st.dataframe(df, use_container_width=True, hide_index=True,
                 column_config={"Enlace": st.column_config.LinkColumn()})
else:
    st.info("Elegí un sector y una provincia, y presioná **Consultar**.")
