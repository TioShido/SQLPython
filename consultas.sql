sql
-- 1. Total vendido por sucursal (INNER JOIN)
SELECT 
    v.sucursal,
    SUM(v.cantidad * p.precio_unitario) AS total_vendido
FROM ventas v
INNER JOIN productos p ON v.id_producto = p.id_producto
GROUP BY v.sucursal
ORDER BY total_vendido DESC;

-- 2. Detectar productos del catalogo que nunca se han vendido (LEFT JOIN)
SELECT 
    p.id_producto,
    p.nombre,
    p.categoria
FROM productos p
LEFT JOIN ventas v ON p.id_producto = v.id_producto
WHERE v.id_venta IS NULL;
