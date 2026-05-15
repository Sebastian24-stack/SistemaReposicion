from sqlalchemy import create_engine
from sqlalchemy import text

# CONEXION
engine = create_engine(
    "sqlite:///data/reposiciones.db"
)

# CREAR TABLA
with engine.connect() as conn:

    conn.execute(text("""

        CREATE TABLE IF NOT EXISTS reposiciones (

            id INTEGER PRIMARY KEY AUTOINCREMENT,
            producto TEXT,
            cantidad INTEGER,
            tienda TEXT

        )

    """))

    conn.commit()

# GUARDAR REPOSICION
def guardar_reposicion(
    producto,
    cantidad,
    tienda
):

    with engine.connect() as conn:

        conn.execute(
            text("""

                INSERT INTO reposiciones
                (producto, cantidad, tienda)

                VALUES
                (:producto, :cantidad, :tienda)

            """),
            {
                "producto": producto,
                "cantidad": cantidad,
                "tienda": tienda
            }
        )

        conn.commit()

# OBTENER REPOSICIONES
def obtener_reposiciones():

    with engine.connect() as conn:

        resultado = conn.execute(
            text("""

                SELECT *
                FROM reposiciones

            """)
        )

        return resultado.fetchall()