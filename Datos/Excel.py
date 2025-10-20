import pandas as pd
from Alumno import Alumno

class ManejoExcel:
    def __init__(self, rutaArchivo):
        self.__rutaArchivo = rutaArchivo
        self.__df = self.__obtener_datos()  # ✅ Carga el DataFrame desde Excel

    def listar(self):
        alumnos = []

        # ✅ Recorremos cada fila del DataFrame
        for dato in self.__df.values:
            try:
                alumno = Alumno(
                    dato[0],  # Nombre
                    dato[1],  # Apellido paterno
                    dato[2],  # Apellido materno
                    dato[3],  # Telefono
                    dato[4],  # Correo
                    dato[5],  # Curso
                    dato[6]   # Fecha finalización
                )
                alumnos.append(alumno)
            except Exception as e:
                print(f"❌ Error con alumno {dato[0]}: {e}")

        return alumnos

    def obtener_encabezados(self):
        return list(self.__df.columns)

    def guardarDatos(self, datos: pd.DataFrame):
        """Guarda los datos actualizados en el mismo archivo Excel."""
        self.__guardar_datos(datos)

    # ----> Método auxiliar para leer el Excel
    def __obtener_datos(self):
        with pd.ExcelFile(self.__rutaArchivo) as archivo:
            datos = pd.read_excel(
                archivo,
                sheet_name=archivo.sheet_names[0],
                index_col=None
            )
        return datos

    def __guardar_datos(self, datos: pd.DataFrame):
        """Sobrescribe el archivo Excel con los nuevos datos."""
        try:
            with pd.ExcelWriter(self.__rutaArchivo, engine='openpyxl', mode='w') as archivo:
                datos.to_excel(archivo, sheet_name='Hoja1', index=False)
            print(f"✅ Archivo Excel guardado correctamente en:\n{self.__rutaArchivo}")
        except Exception as e:
            print(f"❌ Error al guardar Excel: {e}")
            raise e


# ----> Prueba directa
if __name__ == '__main__':
    print('\n Pruebas'.ljust(70, '-'))

    rutaArchivo = r'C:\Users\Alejandro Vidauri\OneDrive\Documentos\Ejercicios Python\Python\CLASS\ControlAlumnos.xlsx'
    excel = ManejoExcel(rutaArchivo)

    lista = excel.listar()
    if lista:
        print(lista[0])
    else:
        print("⚠️ No se encontraron alumnos válidos.")

    print(excel.obtener_encabezados())
