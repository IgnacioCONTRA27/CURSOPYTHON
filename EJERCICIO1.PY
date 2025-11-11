# Proyecto: Calculadora de Perfil Personal

# 1. Recopilación de Información Personal
nombre = input("¿Cuál es tu nombre? ")
edad = int(input("¿Cuántos años tienes? "))
color_favorito = input("¿Cuál es tu color favorito? ")
pasatiempos_str = input("Escribe una lista de tus pasatiempos, separados por comas: ")

# 2. Manipulación y Cálculos de Datos
edad_perro = edad * 7
longitud_nombre = len(nombre)
primer_color = color_favorito[0] if color_favorito else ''
ultimo_color = color_favorito[-1] if color_favorito else ''
pasatiempos = [p.strip() for p in pasatiempos_str.split(',') if p.strip()]

# 3. Lógica y Comparaciones Simples
edad_par = edad % 2 == 0
nombre_largo = longitud_nombre > 5
color_contiene_a = 'a' in color_favorito.lower()

# 4. Generación del Reporte Final
reporte = f"""
--- Perfil Personal ---
Nombre: {nombre}
Edad: {edad} años (en años perro: {edad_perro})
Longitud del nombre: {longitud_nombre} caracteres
Color favorito: {color_favorito}
 - Primer carácter: '{primer_color}'
 - Último carácter: '{ultimo_color}'
Pasatiempos: {', '.join(pasatiempos) if pasatiempos else 'Ninguno'}

¿Edad par?: {'Sí' if edad_par else 'No'}
¿Nombre largo (>5 caracteres)?: {'Sí' if nombre_largo else 'No'}
¿Color favorito contiene la letra 'a'?: {'Sí' if color_contiene_a else 'No'}
-----------------------
"""
print(reporte)
