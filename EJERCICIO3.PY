# Problema 3 - Inventario


def calcular_cantidad_pedir(stock_actual: int, stock_minimo: int) -> int:
    # Estructura de control condicional
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


def generar_informe_reabastecimiento(matriz_inventario: list) -> None:
    print("INFORME DE REABASTECIMIENTO")
    print("-" * 50)

    # Bucle repetitivo (for) para recorrer cada fila de la matriz
    for fila in matriz_inventario:
        nombre_articulo = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre_articulo} | Cantidad a pedir: {cantidad_pedir}")


def main() -> None:
    # Lista (matriz) con 6 artículos [Código, Nombre, Stock actual, Stock mínimo]
    inventario = [
        ["ART-101", "Teclado Mecánico RGB", 8, 15],
        ["ART-102", "Mouse Inalámbrico", 22, 20],
        ["ART-103", "Monitor LED 24 pulgadas", 5, 10],
        ["ART-104", "Cable HDMI 2.0", 30, 30],
        ["ART-105", "Diadema USB con Micrófono", 3, 12],
        ["ART-106", "Memoria USB 64GB", 45, 25],
    ]

    generar_informe_reabastecimiento(inventario)


if __name__ == "__main__":
    main()