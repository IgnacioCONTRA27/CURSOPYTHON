# Programa para gestionar calificaciones de estudiantes

def calcular_promedio(calificaciones):
    """Recibe una lista de notas y retorna el promedio"""
    if not calificaciones:
        return 0
    return sum(calificaciones) / len(calificaciones)


def determinar_categoria(promedio):
    """Clasifica el promedio según los rangos indicados"""
    if 90 <= promedio <= 100:
        return "Excelente"
    elif 80 <= promedio < 90:
        return "Bueno"
    elif 70 <= promedio < 80:
        return "Regular"
    else:
        return "Necesita mejorar"

def encontrar_mejor_estudiante(estudiantes):
    """Encuentra el estudiante con mejor promedio usando un bucle while"""
    nombres = list(estudiantes.keys())
    i = 0
    mejor_promedio = -1
    mejor_estudiante = None
    while i < len(nombres):
        nombre = nombres[i]
        promedio = calcular_promedio(estudiantes[nombre])
        if promedio > mejor_promedio:
            mejor_promedio = promedio
            mejor_estudiante = nombre
        i += 1
    return mejor_estudiante, mejor_promedio

# Lista de estudiantes y sus calificaciones
estudiantes = {
    "Ana": [95, 88, 92],
    "Luis": [78, 85, 80],
    "Maria": [65, 70, 60],
    "Pedro": [72, 75, 70]
}

for nombre, calificaciones in estudiantes.items():
    promedio = calcular_promedio(calificaciones)
    categoria = determinar_categoria(promedio)
    print(f"Estudiante: {nombre}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Categoría: {categoria}\n")

mejor_nombre, mejor_prom = encontrar_mejor_estudiante(estudiantes)
print(f"El estudiante con mejor promedio es: {mejor_nombre} ({mejor_prom:.2f})")
