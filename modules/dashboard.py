import streamlit as st
import pandas as pd
import plotly.express as px

def mostrar_dashboard():

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Tiendas Activas", "12")
    col2.metric("Productos Repuestos", "350")
    col3.metric("Alertas", "5")
    col4.metric("Eficiencia", "92%")

    st.markdown("---")

    datos = pd.DataFrame({
        "Tienda": ["Plaza Vea", "Tottus", "Metro", "Makro"],
        "Reposiciones": [120, 90, 80, 60]
    })

    fig = px.bar(
        datos,
        x="Tienda",
        y="Reposiciones",
        title="Reposiciones por Tienda"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )