from PySide6.QtWidgets import (
    QMainWindow, QFileDialog, QAbstractItemView, QHeaderView,
    QTableWidgetItem, QMessageBox
)
from os import path
import pandas as pd

# ✅ Importaciones correctas
from Vista.fromControl import Ui_fromControl
from Datos.Excel import ManejoExcel as exc
from Datos.Alumno import Alumno
from Datos.Sqlite import BdAlumnos as BdAl


class ControlAlumnosWindow(QMainWindow, Ui_fromControl):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # Variables de inicio
        self.__df = None
        self.__bd = BdAl('Datos/BdAlumnos.db', 'TbAlumnos')

        # Inicializar aplicación
        self.__iniciar_aplicacion(False)
        self.__habilitar_edicion(False)

        # Conexiones de botones
        self.btnExcel.clicked.connect(self.__cargar_excel)
        self.btnLimpiar.clicked.connect(self.__limpiar_campos)
        self.btnAgregar.clicked.connect(self.__agregar_alumno)
        self.btnEditar.clicked.connect(self.__editar_alumno)
        self.btnActualizar.clicked.connect(self.__actualizar_alumno)
        self.btnCancelar.clicked.connect(self.__cancelar_actualizacion)
        self.btnEliminar.clicked.connect(self.__eliminar_alumno)
        self.btnGuardarExcel.clicked.connect(self.__guardar_excel)
        self.btnguardarSQL.clicked.connect(self.__guardar_sqlite)

    # -------------------------------
    # CARGAR EXCEL
    # -------------------------------
    def __cargar_excel(self):
        nombreArchivo = QFileDialog.getOpenFileName(
            parent=self,
            caption='Elige un archivo Excel con el formato requerido',
            filter='Excel (*.xlsx)'
        )[0]

        if nombreArchivo and path.exists(nombreArchivo) and nombreArchivo.endswith('.xlsx'):
            print("Archivo cargado correctamente:", nombreArchivo)
            self.__df = exc(nombreArchivo)
            self.__inicializar_tabla()
            self.__mostrar_datos_tabla()
            self.__iniciar_aplicacion(True)
        else:
            print("⚠️ No se seleccionó un archivo válido.")
            self.__df = None
            self.__iniciar_aplicacion(False)

    def __inicializar_tabla(self):
        encabezados = self.__df.obtener_encabezados()
        if len(encabezados) > 0:
            self.tbAlumnos.setColumnCount(len(encabezados))
            self.tbAlumnos.setHorizontalHeaderLabels(encabezados)
            self.tbAlumnos.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
            self.tbAlumnos.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
            self.tbAlumnos.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

    def __mostrar_datos_tabla(self):
        alumnos = self.__df.listar()
        self.tbAlumnos.setRowCount(len(alumnos))

        for fila, alumno in enumerate(alumnos):
            self.tbAlumnos.setItem(fila, 0, QTableWidgetItem(str(alumno.nombre)))
            self.tbAlumnos.setItem(fila, 1, QTableWidgetItem(str(alumno.apellidoPaterno)))
            self.tbAlumnos.setItem(fila, 2, QTableWidgetItem(str(alumno.apellidoMaterno)))
            self.tbAlumnos.setItem(fila, 3, QTableWidgetItem(str(alumno.telefono)))
            self.tbAlumnos.setItem(fila, 4, QTableWidgetItem(str(alumno.correo)))
            self.tbAlumnos.setItem(fila, 5, QTableWidgetItem(str(alumno.curso)))
            self.tbAlumnos.setItem(fila, 6, QTableWidgetItem(str(alumno.fechaFinalizacion)))

    # -------------------------------
    # FUNCIONES DE INTERFAZ
    # -------------------------------
    def __iniciar_aplicacion(self, estado):
        self.frControlExcel.setEnabled(not estado)
        self.frControlAlumnos.setEnabled(estado)
        self.tab2.setEnabled(estado)

    def __limpiar_campos(self):
        self.txtNombre.clear()
        self.txtApPaterno.clear()
        self.txtApMaterno.clear()
        self.txtTel.clear()
        self.txtCorreo.clear()
        self.textCurso.clear()
        self.txtFechaFin.clear()

    # -------------------------------
    # AGREGAR ALUMNO
    # -------------------------------
    def __agregar_alumno(self):
        try:
            alumno = Alumno(
                self.txtNombre.text(),
                self.txtApPaterno.text(),
                self.txtApMaterno.text(),
                self.txtTel.text(),
                self.txtCorreo.text(),
                self.textCurso.text(),
                self.txtFechaFin.text()
            )

            nuevaFila = self.tbAlumnos.rowCount()
            self.tbAlumnos.insertRow(nuevaFila)

            self.tbAlumnos.setItem(nuevaFila, 0, QTableWidgetItem(alumno.nombre))
            self.tbAlumnos.setItem(nuevaFila, 1, QTableWidgetItem(alumno.apellidoPaterno))
            self.tbAlumnos.setItem(nuevaFila, 2, QTableWidgetItem(alumno.apellidoMaterno))
            self.tbAlumnos.setItem(nuevaFila, 3, QTableWidgetItem(alumno.telefono))
            self.tbAlumnos.setItem(nuevaFila, 4, QTableWidgetItem(alumno.correo))
            self.tbAlumnos.setItem(nuevaFila, 5, QTableWidgetItem(alumno.curso))
            self.tbAlumnos.setItem(nuevaFila, 6, QTableWidgetItem(alumno.fechaFinalizacion))

            self.__limpiar_campos()
            # ✅ Selecciona la nueva fila
            self.tbAlumnos.selectRow(nuevaFila)
            self.tbAlumnos.scrollToBottom()

        except Exception as e:
            QMessageBox.critical(self, '¡Error!', f'{type(e).__name__}: \n {e}')

    # -------------------------------
    # EDITAR Y ACTUALIZAR
    # -------------------------------
    def __editar_alumno(self):
        fila = self.tbAlumnos.currentRow()
        if fila != -1:
            self.txtNombre.setText(self.tbAlumnos.item(fila, 0).text())
            self.txtApPaterno.setText(self.tbAlumnos.item(fila, 1).text())
            self.txtApMaterno.setText(self.tbAlumnos.item(fila, 2).text())
            self.txtTel.setText(self.tbAlumnos.item(fila, 3).text())
            self.txtCorreo.setText(self.tbAlumnos.item(fila, 4).text())
            self.textCurso.setText(self.tbAlumnos.item(fila, 5).text())
            self.txtFechaFin.setText(self.tbAlumnos.item(fila, 6).text())
            self.__habilitar_edicion(True)

    def __actualizar_alumno(self):
        try:
            fila = self.tbAlumnos.currentRow()
            if fila == -1:
                raise Exception("Selecciona una fila para actualizar")

            alumno = Alumno(
                self.txtNombre.text(),
                self.txtApPaterno.text(),
                self.txtApMaterno.text(),
                self.txtTel.text(),
                self.txtCorreo.text(),
                self.textCurso.text(),
                self.txtFechaFin.text()
            )

            self.tbAlumnos.setItem(fila, 0, QTableWidgetItem(alumno.nombre))
            self.tbAlumnos.setItem(fila, 1, QTableWidgetItem(alumno.apellidoPaterno))
            self.tbAlumnos.setItem(fila, 2, QTableWidgetItem(alumno.apellidoMaterno))
            self.tbAlumnos.setItem(fila, 3, QTableWidgetItem(alumno.telefono))
            self.tbAlumnos.setItem(fila, 4, QTableWidgetItem(alumno.correo))
            self.tbAlumnos.setItem(fila, 5, QTableWidgetItem(alumno.curso))
            self.tbAlumnos.setItem(fila, 6, QTableWidgetItem(alumno.fechaFinalizacion))

            self.__limpiar_campos()
            self.__habilitar_edicion(False)

        except Exception as e:
            QMessageBox.critical(self, '¡Error!', f'{type(e).__name__}: \n {e}')

    def __cancelar_actualizacion(self):
        self.__limpiar_campos()
        self.__habilitar_edicion(False)

    def __habilitar_edicion(self, estado):
        self.btnActualizar.setVisible(estado)
        self.btnCancelar.setVisible(estado)
        self.btnAgregar.setVisible(not estado)
        self.btnLimpiar.setVisible(not estado)

    # -------------------------------
    # ELIMINAR
    # -------------------------------
    def __eliminar_alumno(self):
        fila = self.tbAlumnos.currentRow()
        if fila != -1:
            self.tbAlumnos.removeRow(fila)

    # -------------------------------
    # GUARDAR DATOS
    # -------------------------------
    def __guardar_excel(self):
        try:
            df = self.__convertir_tabla_a_dataframe()
            self.__df.guardarDatos(df)
            QMessageBox.information(self, 'Excel', 'Archivo de Excel actualizado correctamente')
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'{type(e).__name__}: {e}')

    def __guardar_sqlite(self):
        try:
            df = self.__convertir_tabla_a_dataframe()
            self.__bd.actualizar_alumnos(df)
            QMessageBox.information(self, 'SQLite', 'Base de datos actualizada correctamente')
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'{type(e).__name__}: {e}')

    # -------------------------------
    # CONVERSIÓN DE TABLA → DATAFRAME
    # -------------------------------
    def __convertir_tabla_a_dataframe(self):
        alumnos = {}
        for col in range(self.tbAlumnos.columnCount()):
            nombre_col = self.tbAlumnos.horizontalHeaderItem(col).text()
            alumnos[nombre_col] = [
                self.tbAlumnos.item(fila, col).text() if self.tbAlumnos.item(fila, col) else ''
                for fila in range(self.tbAlumnos.rowCount())
            ]
        df = pd.DataFrame(alumnos)
        print(df)
        return df
