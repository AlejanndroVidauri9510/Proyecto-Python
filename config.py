from sys import path
from os.path import abspath, dirname
#Ubicacion en el disco duro
rutaProyectoRaiz=dirname(abspath(__file__))
#Busaca los modulos
path.extend([
    rutaProyectoRaiz + r'\Control',
    rutaProyectoRaiz + r'\Datos',
    rutaProyectoRaiz + r'\Recursos',
    rutaProyectoRaiz + r'\Vista',
])

if __name__ == '__main':

    print('\n Pruebas'.ljust(70, '-'))
    #print(rutaProyectoRaiz)
    print(path) 
    print() 