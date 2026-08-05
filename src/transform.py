import pandas as pd

def perfil_datos(df):

    print("===== PERFIL DE LOS DATOS =====")

    # Número de filas y columnas
    print(f"Filas: {df.shape[0]}")
    print(f"Columnas: {df.shape[1]}")

    # Tipos de datos
    print("\nTipos de datos:")
    print(df.dtypes)

    # Valores nulos
    print("\nValores nulos:")
    print(df.isnull().sum())

    # IDs duplicados
    duplicados = df["sale_line_id"].duplicated().sum()
    print(f"\nIDs duplicados: {duplicados}")

    # Valores únicos
    print("\nTiendas:")
    print(df["store_id"].unique())

    print("\nMétodos de pago:")
    print(df["payment_method"].unique())

    print("\nPromociones:")
    print(df["promotion_code"].dropna().unique())

    # Cantidades inválidas
    cantidades = pd.to_numeric(df["quantity"], errors="coerce")
    print("Cantidades inválidas:", (cantidades <= 0).sum())

    # Precios inválidos
    precios = pd.to_numeric(df["unit_price"], errors="coerce")
    print("Precios inválidos:", (precios <= 0).sum())

    # Fechas inválidas
    fechas = pd.to_datetime(df["sale_date"], errors="coerce", format="mixed")
    print("Fechas inválidas:", fechas.isna().sum())

def limpiar_ventas(df):

    # Estandarizar nombres de columnas
    df.columns = df.columns.str.strip().str.lower()

    # Eliminar espacios
    columnas_texto = [
        "sale_line_id",
        "store_id",
        "product_id",
        "promotion_code",
        "payment_method"
    ]

    for columna in columnas_texto:
        df[columna] = df[columna].astype(str).str.strip()

    # Tiendas en mayúsculas
    df["store_id"] = df["store_id"].str.upper()

    # Métodos de pago
    df["payment_method"] = df["payment_method"].str.capitalize()

    # Promociones
    df["promotion_code"] = df["promotion_code"].replace("N/A", pd.NA)

    df["sale_date"] = pd.to_datetime(
    df["sale_date"],
    errors="coerce",
    format="mixed"
)

    # Cantidad y precio
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")

    # Eliminar duplicados
    df = df.drop_duplicates(subset="sale_line_id", keep="first")

    # Eliminar registros inválidos
    df = df[
        (df["sale_date"].notna()) &
        (df["quantity"] > 0) &
        (df["unit_price"] > 0)
    ]

    return df

def transformar_ventas(ventas, productos, tiendas, promociones, metas):

    # Agregar información de productos
    ventas = ventas.merge(
        productos[["product_id", "product_name", "category"]],
        on="product_id",
        how="left"
    )

    # Agregar información de las tiendas
    ventas = ventas.merge(
        tiendas[["store_id", "store_name", "city", "region"]],
        on="store_id",
        how="left"
    )
    # Agregar información de promociones
    ventas = ventas.merge(
        promociones[["promotion_code", "discount_pct", "campaign_name"]],
        on="promotion_code",
        how="left"
    )
    # Si no hay descuento, usar 0
    ventas["discount_pct"] = ventas["discount_pct"].fillna(0)

    # Calcular ventas brutas
    ventas["gross_sales"] = ventas["quantity"] * ventas["unit_price"]

    # Calcular monto del descuento
    ventas["discount_amount"] = (
        ventas["gross_sales"] * ventas["discount_pct"]
    )

    # Calcular ventas netas
    ventas["net_sales"] = (
        ventas["gross_sales"] - ventas["discount_amount"]
    )
    # Crear columnas de fecha
    ventas["month"] = ventas["sale_date"].dt.strftime("%Y-%m")
    ventas["week"] = ventas["sale_date"].dt.isocalendar().week
    ventas["day_name"] = ventas["sale_date"].dt.day_name()
    ventas = ventas.merge(
    metas,
    on=["store_id", "month"],
    how="left"
)
    return ventas

def validar_ventas(ventas):

    print("\n===== VALIDANDO DATOS =====")

    # 1. sale_line_id único
    if ventas["sale_line_id"].duplicated().any():
        raise ValueError("Error: existen sale_line_id duplicados.")

    # 2. IDs y fechas obligatorios
    columnas_obligatorias = [
        "sale_line_id",
        "product_id",
        "store_id",
        "sale_date"
    ]

    for columna in columnas_obligatorias:
        if ventas[columna].isnull().any():
            raise ValueError(f"Error: valores nulos en {columna}")

    # 3. Valores positivos
    columnas_positivas = [
        "quantity",
        "unit_price",
        "gross_sales",
        "net_sales"
    ]

    for columna in columnas_positivas:
        if (ventas[columna] <= 0).any():
            raise ValueError(f"Error: valores inválidos en {columna}")
    # 4. Todos los productos existen
    if ventas["product_name"].isnull().any():
        raise ValueError("Error: existen productos que no están en products.csv.")

    # 5. Todas las tiendas existen
    if ventas["store_name"].isnull().any():
        raise ValueError("Error: existen tiendas que no están en stores.csv.")

    # 6. net_sales = gross_sales - discount_amount
    calculo = ventas["gross_sales"] - ventas["discount_amount"]

    if not (ventas["net_sales"].round(2) == calculo.round(2)).all():
        raise ValueError("Error: net_sales no coincide con gross_sales - discount_amount.")

    print("Validaciones completadas correctamente.")