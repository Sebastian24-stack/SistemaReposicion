import streamlit as st
import database
from modules.dashboard import mostrar_dashboard
from modules.reposicion import mostrar_reposicion
from modules.alertas import mostrar_alertas
from modules.reportes import mostrar_reportes

# CONFIGURACION
st.set_page_config(
    page_title="Sistema Vendetta",
    page_icon="📦",
    layout="wide"
)

# SIDEBAR
st.sidebar.title("📋 Menú")

opcion = st.sidebar.selectbox(
    "Selecciona una opción",
    ["Dashboard", "Reposición", "Alertas", "Reportes"]
)

# TITULO PRINCIPAL
st.title("📦 Sistema Vendetta de Reposición y Stock")

st.markdown("---")

# NAVEGACION
if opcion == "Dashboard":
    mostrar_dashboard()

elif opcion == "Reposición":
    mostrar_reposicion()

elif opcion == "Alertas":
    mostrar_alertas()

elif opcion == "Reportes":
    mostrar_reportes()