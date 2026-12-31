python
import pandas as pd

productos = pd.read_csv("productos.csv")
ventas = pd.read_csv("ventas.csv")

# 1. INNER JOIN: Solo ventas con productos validos en el catalogo
df_inner = pd.merge(ventas, productos, on="id_producto", how="inner")
df_inner["ingreso_total"] = df_inner["cantidad"] * df_inner["precio_unitario"]

print("--- INGRESOS POR CATEGORIA (INNER JOIN) ---")
resumen_categoria = df_inner.groupby("categoria")["ingreso_total"].sum().reset_index()
print(resumen_categoria)

# 2. LEFT JOIN: Todas las ventas, detectando anomalias (productos no registrados)
df_left = pd.merge(ventas, productos, on="id_producto", how="left")
anomalias = df_left[df_left["nombre"].isna()]

print("\n--- VENTAS CON ID DE PRODUCTO INEXISTENTE (LEFT JOIN) ---")
print(anomalias[["id_venta", "fecha", "id_producto", "sucursal", "cantidad"]])
