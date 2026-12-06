
# Fase 5 - Evaluacion Final POA
# Problema 3: Control de inventario y reabastecimiento
# Curso: Fundamentos de Programacion

# Funcion para calcular la cantidad a pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Matriz con los datos de los articulos
inventario = [
    [101, "Cuadernos", 8, 20],
    [102, "Lapiceros", 15, 10],
    [103, "Borradores", 4, 12],
    [104, "Carpetas", 25, 15],
    [105, "Marcadores", 6, 18]
]


# Mostrar titulo
print("======================================")
print(" SISTEMA DE CONTROL DE INVENTARIO")
print("======================================")

# Recorrer la matriz y calcular el reabastecimiento
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("--------------------------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad_pedir)

print("--------------------------------------")
print("Proceso finalizado.")
