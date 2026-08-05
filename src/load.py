import sqlite3

def cargar_ventas(df):

    # Guardar el archivo procesado
    df.to_csv(
        "data/processed/integrated_sales.csv",
        index=False
    )

    # Conectar a SQLite
    conexion = sqlite3.connect("database/retail_analytics.db")

    # Cargar la tabla
    df.to_sql(
        "sales_analytics",
        conexion,
        if_exists="replace",
        index=False
    )

    conexion.close()

    print("Datos cargados correctamente.")