#Nombre: Laura lorena viasus corrales
#Grupo:213022b_2204
#Curso: Ingenieria en IA y ciencia de datos

def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto aplicando un 15% de descuento 
    si pertenece a la categoria objetivo y su precio base supera el umbral.
    """
    #Logica de negocio: verificar ambas condiciones simultaneamente
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
        return precio_final
    else:
        return precio_base
def main():
    #1. Matriz con al menos 6 productos, cada uno con su categoria y precio base
    menu= [
        ["Hamburguesa criolla", "Comida rápida", 49000],
        ["Pizza margarita", "Comida rápida", 48000], 
        ["Ensalada César", "Comida saludable", 12000],
        ["Sushi roll", "Comida japonesa", 42000],
        ["Tacos al pastor", "Comida mexicana", 25000],
        ["Pasta Alfredo", "Comida italiana", 8000]
    ]
    #2. Definicion de parametros para la promocion
    categoria_objetivo = "Comida rápida"
    umbral_precio = 40000   

    print("============================================================")
    print (f"reporte de precios del menu (promocion 15% de descuento en ´{categoria_objetivo}´ >${umbral_precio:,.0f})")
    print("============================================================")
    print(f"{'Producto':<25} {'Categoria':<20} {'Precio Base':<15} {'Precio Final':<15}")
    print("-"*65)
    #3 Estructura repetitiva para recorrer la matriz y calcular el precio final de cada producto
    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        #llamada al modulo (funcion) para calcular el precio final
        precio_final = calcular_precio_final(categoria, precio_base, categoria_objetivo,umbral_precio)
        #4 salida formateada de los resultados
        print (f"{nombre:<25} {categoria:<20} ${precio_base:<14,.0f} ${precio_final:<14,.0f}")
    print("============================================================")
    # Ejecucion del programa principal
if __name__ == "__main__":
    main()  
    
    