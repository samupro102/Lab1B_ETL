from extract import extraer_todas_las_ventas,extraer_productos,extraer_tiendas,extraer_promociones,extraer_metas_mensuales
from transform import perfil_datos, limpiar_ventas, transformar_ventas, validar_ventas
from load import cargar_ventas
from queries import producto_top_por_tienda, tienda_mas_visitada, ingresos_por_tienda, mes_mas_visitado,ingresos_por_mes, region_mas_visitada

import logging


logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


if __name__ == "__main__":

    try:

        logging.info("========== PIPELINE STARTED ==========")
        print("========== PIPELINE STARTED ==========")

        # ==========================
        # ETL
        # ==========================

        # Extract
        ventas = extraer_todas_las_ventas(
            "data/raw/sales_cali.csv",
            "data/raw/sales_bogota.json",
            "data/raw/sales_medellin.xml"
        )

        logging.info(f"Extract: {len(ventas)} filas extraídas")
        print(f"Extract: {len(ventas)} filas extraídas")

        # Clean
        ventas = limpiar_ventas(ventas)

        print("\n===== DATOS DESPUÉS DE LA LIMPIEZA =====")
        print(ventas.head())

        logging.info(f"Clean: {len(ventas)} filas después de limpiar")
        print(f"Clean: {len(ventas)} filas después de limpiar")

        # Tablas de referencia
        productos = extraer_productos("data/raw/products.csv")
        tiendas = extraer_tiendas("data/raw/stores.csv")
        promociones = extraer_promociones("data/raw/promotions.csv")
        metas = extraer_metas_mensuales("data/raw/monthly_targets.csv")

        # Transform
        ventas = transformar_ventas(
            ventas,
            productos,
            tiendas,
            promociones,
            metas
        )

        print("\n===== DATOS DESPUÉS DE LA TRANSFORMACIÓN =====")
        print(ventas.head())
        
        logging.info(f"Transform: {len(ventas)} filas transformadas")
        print(f"Transform: {len(ventas)} filas transformadas")

        # Validate
        validar_ventas(ventas)

        logging.info("Validation completada correctamente.")
        print("Validation completada correctamente.")

        # Load
        cargar_ventas(ventas)

        logging.info(f"Load: {len(ventas)} filas cargadas")
        print(f"Load: {len(ventas)} filas cargadas")

        logging.info("========== PIPELINE FINISHED ==========")
        print("========== PIPELINE FINISHED ==========")

    except Exception as e:

        logging.error(f"Pipeline detenido: {e}")

        print("\n========== ERROR EN EL PIPELINE ==========")
        print(e)
        print("Revise el archivo logs/pipeline.log para más detalles.")

        exit()

    # ==========================
    # MENÚ
    # ==========================

    while True:

        print("\n===== CONSULTAS ANALITICAS =====")
        print("1. Producto mas vendido por tienda")
        print("2. Tienda mas visitada")
        print("3. Ingresos por tienda")
        print("4. Mes mas visitado")
        print("5. Ingresos por mes")
        print("6. Region mas visitada")
        print("0. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            producto_top_por_tienda()

        elif opcion == "2":
            tienda_mas_visitada()

        elif opcion == "3":
            ingresos_por_tienda()

        elif opcion == "4":
            mes_mas_visitado()

        elif opcion == "5":
            ingresos_por_mes()

        elif opcion == "6":
            region_mas_visitada()

        elif opcion == "0":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.")