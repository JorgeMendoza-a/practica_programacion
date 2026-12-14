
from functools import reduce

# 1. Datos originales (inmutables)
nombres = (
    "Ana",
    "Carlos",
    "Maria",
    "Jose",
    "Pedro",
    "Lucia"
)

calificaciones = (9.5, 6.0, 8.7, 5.5, 7.8, 9.0)


# 2. Función pura: combinar nombres y notas
def combinar_datos(nombres, notas):
    return tuple(zip(nombres, notas))


# 3. Función de orden superior
def aplicar_funcion(funcion, datos):
    return tuple(map(funcion, datos))


# 4. Función de orden superior para filtrar
def filtrar_datos(condicion, datos):
    return tuple(filter(condicion, datos))


# 5. Función pura: calcular promedio
def calcular_promedio(datos):
    total = reduce(
        lambda acumulado, estudiante:
        acumulado + estudiante[1],
        datos,
        0
    )
    return total / len(datos)


# 6. Función pura: obtener la nota mayor
def obtener_nota_mayor(datos):
    return max(datos, key=lambda estudiante: estudiante[1])


# 7. Función pura: generar reporte
def generar_reporte(datos):
    aprobados = filtrar_datos(
        lambda estudiante: estudiante[1] >= 7,
        datos
    )

    reprobados = filtrar_datos(
        lambda estudiante: estudiante[1] < 7,
        datos
    )

    promedio = calcular_promedio(datos)
    nota_mayor = obtener_nota_mayor(datos)

    reporte = (
        "===== REPORTE ACADEMICO =====",
        "",
        "Calificaciones de estudiantes:"
    )

    reporte += aplicar_funcion(
        lambda estudiante:
        f"{estudiante[0]}: {estudiante[1]}",
        datos
    )

    reporte += (
        "",
        f"Estudiantes aprobados: {len(aprobados)}",
        f"Estudiantes reprobados: {len(reprobados)}",
        f"Promedio general: {promedio:.2f}",
        f"Nota mas alta: {nota_mayor[1]} "
        f"({nota_mayor[0]})",
        "",
        "===== APROBADOS ====="
    )

    reporte += aplicar_funcion(
        lambda estudiante:
        f"{estudiante[0]} - {estudiante[1]}",
        aprobados
    )

    reporte += ("", "===== REPROBADOS =====")

    reporte += aplicar_funcion(
        lambda estudiante:
        f"{estudiante[0]} - {estudiante[1]}",
        reprobados
    )

    return reporte


# 8. Ejecución del programa
estudiantes = combinar_datos(nombres, calificaciones)

resultado = generar_reporte(estudiantes)

print("\n".join(resultado))
