# Nombre del estudiante: Jhorman Jose Ramirez Gelves
# Grupo: 2204
# Programa: Ingeniería de Sistemas
# Código Fuente: Autoría propia

# ==============================================================================
# FUNCIÓN MÓDULO EXIGIDA EN LA GUÍA (Cálculo del Precio Final con Descuento)
# ==============================================================================
def calcular_precio_final(categoria: str, precio_base: float, categoria_objetivo: str, umbral: float) -> float:
    """
    Aplica 15% de descuento si la categoría coincide con la categoría objetivo
    y el precio base supera el umbral establecido.
    """
    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral:
        return precio_base * 0.85
    return precio_base


# ==============================================================================
# CUERPO PRINCIPAL DEL PROGRAMA (Matriz, Recorrido e Impresión)
# ==============================================================================

# Matriz con 6 productos: [Nombre del producto, Categoría, Precio base]
menu = [
    ["Hamburguesa Doble", "Plato Principal", 25000.0],
    ["Pizza Familiar", "Plato Principal", 45000.0],
    ["Gaseosa 1.5L", "Bebida", 8000.0],
    ["Jugo Natural", "Bebida", 6000.0],
    ["Helado Artesanal", "Postre", 12000.0],
    ["Corte de Carne", "Plato Principal", 38000.0]
]

categoria_promocion = "Plato Principal"
umbral_descuento = 20000.0

print("======================================================================")
print("           INFORME DE PROMOCIONES DE RESTAURANTE (Fase 5)            ")
print("======================================================================")
print(f"{'Producto':<22} | {'Categoría':<16} | {'Precio Base':<12} | {'Precio Final':<12}")
print("-" * 70)

# Recorrido de la matriz con ciclo for
for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]
    
    # Llamado a la función exigida
    precio_final = calcular_precio_final(categoria, precio_base, categoria_promocion, umbral_descuento)
    print(f"{nombre:<22} | {categoria:<16} | ${precio_base:<11,.0f} | ${precio_final:<11,.0f}")

print("======================================================================")