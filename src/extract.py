import pandas as pd
import json
import xml.etree.ElementTree as ET


def extraer_ventas_cali(ruta):

    datos = pd.read_csv(ruta)

    datos = datos.rename(columns={
        "line_id": "sale_line_id",
        "date": "sale_date",
        "branch_code": "store_id",
        "sku": "product_id",
        "units": "quantity",
        "unit_value": "unit_price",
        "promo_code": "promotion_code",
        "payment": "payment_method"
    })

    return datos


def extraer_ventas_bogota(ruta):

    with open(ruta, "r", encoding="utf-8") as archivo:
        datos = json.load(archivo)

    datos = pd.DataFrame(datos)

    datos = datos.rename(columns={
        "id_linea": "sale_line_id",
        "fecha": "sale_date",
        "sucursal": "store_id",
        "codigo_producto": "product_id",
        "unidades": "quantity",
        "precio": "unit_price",
        "promocion": "promotion_code",
        "medio_pago": "payment_method"
    })

    return datos


def extraer_ventas_medellin(ruta):

    arbol = ET.parse(ruta)
    raiz = arbol.getroot()

    filas = []

    for venta in raiz.findall("sale"):

        filas.append({
            "sale_line_id": venta.find("line_id").text,
            "sale_date": venta.find("date").text,
            "store_id": venta.find("branch_code").text,
            "product_id": venta.find("sku").text,
            "quantity": venta.find("units").text,
            "unit_price": venta.find("unit_value").text,
            "promotion_code": venta.find("promo_code").text,
            "payment_method": venta.find("payment").text
        })

    return pd.DataFrame(filas)


def extraer_productos(ruta):
    return pd.read_csv(ruta)


def extraer_tiendas(ruta):
    return pd.read_csv(ruta)


def extraer_promociones(ruta):
    return pd.read_csv(ruta)


def extraer_metas_mensuales(ruta):
    return pd.read_csv(ruta)


def extraer_todas_las_ventas(cali, bogota, medellin):

    ventas_cali = extraer_ventas_cali(cali)
    ventas_bogota = extraer_ventas_bogota(bogota)
    ventas_medellin = extraer_ventas_medellin(medellin)

    ventas = pd.concat(
        [ventas_cali, ventas_bogota, ventas_medellin],
        ignore_index=True
    )

    return ventas