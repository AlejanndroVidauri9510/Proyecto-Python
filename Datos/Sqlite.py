import sqlite3
from sqlite3 import Error
from pandas import DataFrame

class BdAlumnos:
    def __init__(self, rutaBaseDeDatos, nombreTabla):
        self.__rutaBd = rutaBaseDeDatos
        self.__nombreTabla = nombreTabla

        # 🔹 Aseguramos que la tabla exista al iniciar
        self.crear_tabla_si_no_existe()

    # =========================================================
    #   GUARDA/ACTUALIZA DATOS EN LA BASE DE DATOS
    # =========================================================
    def actualizar_alumnos(self, alumnos: DataFrame):
        """
        Reemplaza todos los registros de la tabla con los datos nuevos del DataFrame.
        """
        if self.__restablecer_tabla():
            renglones = alumnos.shape[0]
            columnas = alumnos.shape[1]

            for renglon in range(renglones):
                alumno = tuple(alumnos.iloc[renglon, :columnas])
                if not self.__insertar_alumno(alumno):
                    raise Exception('❌ Error al insertar alumno en la base de datos')
        else:
            raise Exception('❌ Error al restablecer la tabla en la base de datos')

    # =========================================================
    #   CREA TABLA SI NO EXISTE
    # =========================================================
    def crear_tabla_si_no_existe(self):
        """
        Crea la tabla en la base de datos si no existe.
        """
        conn = self.__crear_conexion()
        sqlCmd = f"""
        CREATE TABLE IF NOT EXISTS {self.__nombreTabla} (
            Nombre TEXT,
            ApellidoPaterno TEXT,
            ApellidoMaterno TEXT,
            Telefono TEXT,
            Correo TEXT,
            Curso TEXT,
            FechaFinalizacion TEXT
        );
        """
        try:
            cursor = conn.cursor()
            cursor.execute(sqlCmd)
            conn.commit()
        except Error as e:
            raise Exception(f'❌ Error al crear la tabla: {e}')
        finally:
            if conn:
                cursor.close()
                conn.close()

    # =========================================================
    #   INSERTA UN REGISTRO
    # =========================================================
    def __insertar_alumno(self, data):
        conn = self.__crear_conexion()
        sqlCmd = f"INSERT INTO {self.__nombreTabla} VALUES(?, ?, ?, ?, ?, ?, ?);"

        try:
            cursor = conn.cursor()
            cursor.execute(sqlCmd, data)
            conn.commit()
            return True
        except Error as e:
            print(f"❌ Error al insertar alumno: {e}")
            return False
        finally:
            if conn:
                cursor.close()
                conn.close()

    # =========================================================
    #   ELIMINA TODO EL CONTENIDO DE LA TABLA
    # =========================================================
    def __restablecer_tabla(self):
        conn = self.__crear_conexion()
        sqlCmd = f"DELETE FROM {self.__nombreTabla};"

        try:
            cursor = conn.cursor()
            cursor.execute(sqlCmd)
            conn.commit()
            return True
        except Error as e:
            print(f"❌ Error al restablecer tabla: {e}")
            return False
        finally:
            if conn:
                cursor.close()
                conn.close()

    # =========================================================
    #   CREA CONEXIÓN A LA BASE DE DATOS
    # =========================================================
    def __crear_conexion(self):
        try:
            conn = sqlite3.connect(self.__rutaBd)
            return conn
        except Error as e:
            raise Exception(f'❌ Error al conectar con la base de datos: {e}')


# =========================================================
#   PRUEBA DIRECTA DEL MÓDULO
# =========================================================
if __name__ == '__main__':
    print('\n Prueba de conexión con la base de datos '.center(70, '-'))

    from ManejoExcel import ManejoExcel

    # ✅ Ruta del archivo Excel
    ruta_excel = r'C:\Users\Alejandro Vidauri\OneDrive\Documentos\Ejercicios Python\Python\CLASS\ControlAlumnos.xlsx'

    # ✅ Cargamos los datos del Excel
    excel = ManejoExcel(ruta_excel)
    df = excel._ManejoExcel__obtener_datos()

    # ✅ Ruta de la base de datos
    ruta_bd = r'C:\Users\Alejandro Vidauri\OneDrive\Documentos\Ejercicios Python\Python\CLASS\ControlAlumnos.db'

    # ✅ Inicializamos la conexión y guardamos los datos
    bd = BdAlumnos(ruta_bd, 'Alumnos')
    bd.actualizar_alumnos(df)

    print("✅ Datos guardados correctamente en la base de datos.")
