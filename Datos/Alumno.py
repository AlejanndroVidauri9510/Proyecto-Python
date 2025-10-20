# Aquino no necesitamos mandar llamar el nombre de la carpeta
# Porque están en la misma a la hora de importar
from Errores import ErrorControlAlumnos
import re
from datetime import datetime

# Creamos la clase Alumno
class Alumno:
    # Método constructor
    def __init__(self, nombre, apellidoPaterno, apellidoMaterno,
                 telefono, correo, curso, fechaFinalizacion):
        self.nombre = nombre
        self.apellidoPaterno = apellidoPaterno
        self.apellidoMaterno = apellidoMaterno
        self.telefono = telefono
        self.correo = correo    
        self.curso = curso
        self.fechaFinalizacion = fechaFinalizacion

    # --> NOMBRE
    @property
    def nombre(self):
        return self.__nombre
    
    @nombre.setter
    def nombre(self, dato: str):
        if dato:
            self.__nombre = dato.capitalize()
        else:
            raise ErrorControlAlumnos('Nombre invalido')

    # --> APELLIDO PATERNO
    @property
    def apellidoPaterno(self):
        return self.__apellidoPaterno
    
    @apellidoPaterno.setter
    def apellidoPaterno(self, dato: str):
        if dato:
            self.__apellidoPaterno = dato.capitalize()
        else:
            raise ErrorControlAlumnos('Apellido Paterno invalido')

    # --> APELLIDO MATERNO
    @property
    def apellidoMaterno(self):
        return self.__apellidoMaterno
    
    @apellidoMaterno.setter
    def apellidoMaterno(self, dato: str):
        if dato:
            self.__apellidoMaterno = dato.capitalize()
        else:
            raise ErrorControlAlumnos('Apellido Materno invalido')

    # --> TELEFONO
    @property
    def telefono(self):
        return self.__telefono
    
    @telefono.setter
    def telefono(self, dato: str):
        if re.search(r'^[0-9]{10}$', str(dato)):
            self.__telefono = dato
        else:
            raise ErrorControlAlumnos('Telefono invalido')

    # --> CORREO
    @property
    def correo(self):
        return self.__correo
    
    @correo.setter
    def correo(self, dato: str):
        if re.search(r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$', str(dato)):
            self.__correo = dato
        else: 
            raise ErrorControlAlumnos('Correo invalido')

    # --> CURSO
    @property
    def curso(self):
        return self.__curso
    
    @curso.setter
    def curso(self, dato: str):
        if dato:
            self.__curso = dato.capitalize()
        else:
            raise ErrorControlAlumnos('Nombre del curso invalido')

    # --> FECHA
    @property
    def fechaFinalizacion(self):
        return self.__fechaFinalizacion

    @fechaFinalizacion.setter
    def fechaFinalizacion(self, dato):
        """
        Setter para validar fecha de finalización.
        Acepta string 'dd/mm/yyyy' o datetime.
        """
        if isinstance(dato, datetime):
            dato = dato.strftime('%d/%m/%Y')  # Convertimos datetime a string

        # Validamos que sea formato 'dd/mm/yyyy'
        if re.match(r'^[0-3][0-9]/[0-1][0-9]/[0-9]{4}$', str(dato)):
            self.__fechaFinalizacion = dato
        else:
            raise ErrorControlAlumnos('Fecha invalida')

    # --> Método para imprimir los datos del alumno
    def __str__(self): 
        return (f'El nombre del alumno es: {self.nombre}'
                f' su apellido paterno: {self.apellidoPaterno}' 
                f' su apellido materno: {self.apellidoMaterno} \n' 
                f'El numero telefonico: {self.telefono} su correo: {self.correo}\n' 
                f'En el curso de: {self.curso}\n'
                f'Ingreso: {self.fechaFinalizacion}')


# ====== Prueba ======
if __name__ =='__main__':
    print('\nClase Alumno'.ljust(70,'-'))

    alumno1 = Alumno('Ivan', 'Quiroz', 'Martinez',
                     '5525050348', 'vidauri98@gmail.com', 'python', '15/10/2025')
    
    print(alumno1)
 