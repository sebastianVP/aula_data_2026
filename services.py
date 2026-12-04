"""Servicios y reglas de negocio"""

from models import Estudiante
from validators import validar_codigo, validar_nombre, validar_nota

class RegistroAcademico:
    """Clase que representa el registro académico de estudiantes"""
    
    def __init__(self):
        self._estudiantes = {}

    def registrar_estudiante(self, codigo, nombre, nota):
        """Agrega un nuevo estudiante al registro académico"""
        codigo = validar_codigo(codigo)
        nombre = validar_nombre(nombre)
        nota = validar_nota(nota)
        if codigo in self._estudiantes:
            raise ValueError(f"El estudiante con código {codigo} ya está registrado")   
        
        estudiante = Estudiante(codigo, nombre, nota)
        self._estudiantes[codigo] = estudiante
        return estudiante

    def obtener_estudiantes(self):
        """Devuelve la lista de estudiantes registrados"""
        return self.estudiantes

    def buscar_estudiante(self, codigo):
        """Busca un estudiante por su código"""
        codigo = validar_codigo(codigo)
        estudiante = self._estudiantes.get(codigo)
        if estudiante is None:
            raise ValueError(f"No se encontró un estudiante con código {codigo}")
        return estudiante

    def listar_estudiantes(self):
        """Devuelve una lista de todos los estudiantes registrados"""
        return  sorted(self._estudiantes.values(), key=lambda e: e.nombre)

    def calular_promedio(self):
        """Calcula el promedio de las notas de los estudiantes registrados"""
        if not self._estudiantes:
            return 0.0
        total_notas = sum(estudiante.nota for estudiante in self._estudiantes.values())
        return total_notas / len(self._estudiantes)

    def contar_por_estado(self):
        """Cuenta la cantidad de estudiantes por estado (Aprobado/En proceso)"""
        conteo = {"Aprobado": 0, "En proceso": 0}
        for estudiante in self._estudiantes.values():
            estado = estudiante.obtener_estado()
            conteo[estado] += 1
        return conteo

    def cantidad_estudiantes(self):
        """Devuelve la cantidad total de estudiantes registrados"""
        return len(self._estudiantes)