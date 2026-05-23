# GESTIÓN DE PRECIOS - MENÚ DE RESTAURANTE
# Solución para aplicar promociones a productos específicos

#=========================
# 1. Matriz de productos
#=========================
# Estructura: [nombre_producto, categoria, precio_base]

menu_restaurante= [
    ["caldo de costilla","desayuno",20000],
    ["chocolate pan y queso", "desayuno", 15000],
    ["almuerzo ejecutivo", "plato principal", 30000],
    ["almuerzo del dia", "plato principal", 25000],
    ["hamburguesa especial", "comida rapida", 35000],
    ["helado premium", "postre", 20000],
    ]

#=============================
# 2. parametros de promocion
#=============================

CATEGORIA_OBJETIVO = "comida rapida"
UMBRAL_PRECIO = 20000
DESCUENTO_PORCENTAJE = 0.15


#=========================================================
#  3. Modulo para calcular el precio final de un producto
#=========================================================

def calcular_precio_final(nombre_producto, categoria, precio_base):

    """
    Calcula el precio final aplicando
    un descuento del 15% si cumple:
    - Categoría objetivo
    - Precio mayor al umbral
    """
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:

       descuento_aplicado = precio_base * DESCUENTO_PORCENTAJE
       precio_final = precio_base - descuento_aplicado
       tiene_promocion = True

    else:
        precio_final = precio_base
        tiene_promocion = False
        descuento_aplicado = 0

    return {
        "nombre_producto": nombre_producto,
        "categoria": categoria,
        "precio_base": precio_base,
        "precio_final": precio_final,
        "tiene_promocion": tiene_promocion,
        "descuento_aplicado": descuento_aplicado
    }       

#========================
# PROCESAMIENTO Y SALIDA
#========================

print ("=======================")
print (" Menu del Restaurante")
print ("=======================")

# recorre cada producto de la matriz
for producto in menu_restaurante:
    # obtener datos del producto
    nombre_producto = producto[0]
    categoria_producto = producto[1]
    precio_base = producto[2]

    # llama la función
    resultado = calcular_precio_final(nombre_producto, categoria_producto, precio_base)
    precio_final = resultado["precio_final"]
    descuento = resultado["descuento_aplicado"]

    # mostrar resultados
    print("\n------------------------------")
    print("producto:", nombre_producto)
    print("categoria:", categoria_producto)
    print("precio base: $", precio_base)
    print("precio_final: $", precio_final)

    # verificar si tuvo promoción
    if descuento > 0:
        print("descuento aplicado: $", descuento)
        print("promoción aplicada")
    else:
        print("promoción no aplicada")


