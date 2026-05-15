import streamlit as st
import pandas as pd

from database import obtener_reposiciones

def mostrar_reportes():

    st.subheader("📊 Reporte General")

    datos = obtener_reposiciones()

    if datos:

        reporte = pd.DataFrame(
            datos,
            columns=[
                "ID",
                "Producto",
                "Cantidad",
                "Tienda"
            ]
        )

        st.dataframe(
            reporte,
            use_container_width=True
        )

    else:

        st.info(
            "No hay reposiciones registradas"
        )