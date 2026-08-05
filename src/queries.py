import sqlite3
import pandas as pd

conexion = sqlite3.connect("database/retail_analytics.db")

def producto_top_por_tienda():

    consulta = """
    SELECT store_name,
           product_name,
           SUM(quantity) AS total_units
    FROM sales_analytics
    GROUP BY store_name, product_name
    ORDER BY store_name, total_units DESC;
    """

    print("\nTop-selling products by store")
    print(pd.read_sql_query(consulta, conexion))

def tienda_mas_visitada():

    consulta = """
    SELECT store_name,
           COUNT(sale_line_id) AS total_sales
    FROM sales_analytics
    GROUP BY store_name
    ORDER BY total_sales DESC;
    """

    print("\nMost visited store")
    print(pd.read_sql_query(consulta, conexion))

def ingresos_por_tienda():

    consulta = """
    SELECT store_name,
           SUM(net_sales) AS revenue
    FROM sales_analytics
    GROUP BY store_name
    ORDER BY revenue DESC;
    """

    print("\nRevenue by store")
    print(pd.read_sql_query(consulta, conexion))

def mes_mas_visitado():

    consulta = """
    SELECT month,
           COUNT(sale_line_id) AS total_sales
    FROM sales_analytics
    GROUP BY month
    ORDER BY total_sales DESC;
    """

    print("\nMost visited month")
    print(pd.read_sql_query(consulta, conexion))

def ingresos_por_mes():

    consulta = """
    SELECT month,
           SUM(net_sales) AS revenue
    FROM sales_analytics
    GROUP BY month
    ORDER BY revenue DESC;
    """

    print("\nRevenue by month")
    print(pd.read_sql_query(consulta, conexion))

def region_mas_visitada():

    consulta = """
    SELECT region,
           COUNT(sale_line_id) AS total_sales
    FROM sales_analytics
    GROUP BY region
    ORDER BY total_sales DESC;
    """

    print("\nMost visited region")
    print(pd.read_sql_query(consulta, conexion))

