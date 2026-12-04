"""Modelo del Dominio Academico"""

"""
@property: Permite consultar un metodo como atributo

"""

from datetime import datetime

class Estudiante:
    """ Representa a un estudiante y su nota"""
    NOTA_MINIMA = 13.0 
    
    def __init__(self, codigo,nombre,nota):
        self.codigo = codigo
        self.nombre = nombre
        self._nota = 0.0
        self.actualizar_nota(nota)
        self.fecha_registro = datetime.now()

    
    @property
    def nota(self):
        """Devuelve nota actual"""
        return self._nota

    def obtener_estado(self):
        """Devuelve el estado del estudiante"""
        if self.nota >= self.NOTA_MINIMA:
            return "Aprobado"
        else:
            return "En proceso"

    def actualizar_nota(self, nueva_nota):
        """Actualiza la nota del estudiante"""
        if isinstance(nueva_nota, str):
            raise ValueError("La nota debe ser un número")
        if nueva_nota < 0 or nueva_nota > 20:
            raise ValueError("La nota debe estar entre 0 y 20")
        self._nota = nueva_nota

    def __str__(self):
        return f"Estudiante: {self.nombre}, Codigo: {self.codigo}, Nota: {self.nota}, Estado: {self.obtener_estado()}, Fecha de Registro: {self.fecha_registro.strftime('%Y-%m-%d %H:%M:%S')}"


#estudiante = Estudiante("12345", "Juan Perez", 15)
#print(estudiante)