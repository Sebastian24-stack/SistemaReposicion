import streamlit as st
from PIL import Image

def mostrar_reposicion():

    st.subheader("📥 Registrar Reposición")

    if "reposiciones" not in st.session_state:
        st.session_state.reposiciones = []

    producto = st.text_input("Producto")

    cantidad = st.number_input(
        "Cantidad",
        min_value=1
    )

    tienda = st.selectbox(
        "Tienda",
        ["Plaza Vea", "Tottus", "Metro", "Makro"]
    )

    # FOTO ANTES
    st.markdown("### 📸 Foto Antes")

    foto_antes = st.file_uploader(
        "Sube foto antes",
        type=["jpg", "png", "jpeg"],
        key="antes"
    )

    if foto_antes is not None:

        imagen_antes = Image.open(foto_antes)

        st.image(
            imagen_antes,
            caption="Foto Antes",
            width=250
        )

    # FOTO DESPUES
    st.markdown("### 📸 Foto Después")

    foto_despues = st.file_uploader(
        "Sube foto después",
        type=["jpg", "png", "jpeg"],
        key="despues"
    )

    if foto_despues is not None:

        imagen_despues = Image.open(foto_despues)

        st.image(
            imagen_despues,
            caption="Foto Después",
            width=250
        )

    if st.button("Guardar Reposición"):

        nueva_reposicion = {
            "Producto": producto,
            "Cantidad": cantidad,
            "Tienda": tienda
        }

        st.session_state.reposiciones.append(
            nueva_reposicion
        )

        st.success(
            "✅ Reposición registrada correctamente"
        )