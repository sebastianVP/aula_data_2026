"""generacion de reportes"""

def generar_reporte(registro):
    estudiantes = registro.listar_estudiantes()
    conteo      = registro.contar_por_estado()
    lineas = ["Reporte de Estudiantes\n",
              f"Total de estudiantes: {registro.cantidad_estudiantes()}\n",
              f"Aprobados: {conteo['Aprobado']}\n",
              f"En proceso: {conteo['En proceso']}\n"
              f"Promedio de notas: {registro.calular_promedio():.2f}\n",
              "Detalle de estudiantes:\n"]
    lineas.extend(str(e) for e in estudiantes) if estudiantes else lineas.append("No hay registros.")
    return "\n".join(lineas)