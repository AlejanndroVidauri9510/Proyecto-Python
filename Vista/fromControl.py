# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'fromControlcipHbs.ui'
##
## Created by: Qt User Interface Compiler version 6.9.3
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QTabWidget, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_fromControl(object):
    def setupUi(self, fromControl):
        if not fromControl.objectName():
            fromControl.setObjectName(u"fromControl")
        fromControl.resize(705, 454)
        font = QFont()
        font.setPointSize(11)
        fromControl.setFont(font)
        self.centralwidget = QWidget(fromControl)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.textCajaNombre = QTabWidget(self.centralwidget)
        self.textCajaNombre.setObjectName(u"textCajaNombre")
        self.tab1 = QWidget()
        self.tab1.setObjectName(u"tab1")
        self.frControlEtiquetas = QFrame(self.tab1)
        self.frControlEtiquetas.setObjectName(u"frControlEtiquetas")
        self.frControlEtiquetas.setGeometry(QRect(260, 20, 191, 231))
        self.verticalLayout_2 = QVBoxLayout(self.frControlEtiquetas)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.labeNombre = QLabel(self.frControlEtiquetas)
        self.labeNombre.setObjectName(u"labeNombre")

        self.verticalLayout_2.addWidget(self.labeNombre)

        self.labeApPaterno = QLabel(self.frControlEtiquetas)
        self.labeApPaterno.setObjectName(u"labeApPaterno")

        self.verticalLayout_2.addWidget(self.labeApPaterno)

        self.labeApMaterno = QLabel(self.frControlEtiquetas)
        self.labeApMaterno.setObjectName(u"labeApMaterno")

        self.verticalLayout_2.addWidget(self.labeApMaterno)

        self.labeTelefono = QLabel(self.frControlEtiquetas)
        self.labeTelefono.setObjectName(u"labeTelefono")

        self.verticalLayout_2.addWidget(self.labeTelefono)

        self.labeCorreo = QLabel(self.frControlEtiquetas)
        self.labeCorreo.setObjectName(u"labeCorreo")

        self.verticalLayout_2.addWidget(self.labeCorreo)

        self.labeCurso = QLabel(self.frControlEtiquetas)
        self.labeCurso.setObjectName(u"labeCurso")

        self.verticalLayout_2.addWidget(self.labeCurso)

        self.labefecha = QLabel(self.frControlEtiquetas)
        self.labefecha.setObjectName(u"labefecha")

        self.verticalLayout_2.addWidget(self.labefecha)

        self.frControlDatos = QFrame(self.tab1)
        self.frControlDatos.setObjectName(u"frControlDatos")
        self.frControlDatos.setGeometry(QRect(500, 20, 152, 231))
        self.verticalLayout_3 = QVBoxLayout(self.frControlDatos)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.txtNombre = QLineEdit(self.frControlDatos)
        self.txtNombre.setObjectName(u"txtNombre")

        self.verticalLayout_3.addWidget(self.txtNombre)

        self.txtApPaterno = QLineEdit(self.frControlDatos)
        self.txtApPaterno.setObjectName(u"txtApPaterno")

        self.verticalLayout_3.addWidget(self.txtApPaterno)

        self.txtApMaterno = QLineEdit(self.frControlDatos)
        self.txtApMaterno.setObjectName(u"txtApMaterno")

        self.verticalLayout_3.addWidget(self.txtApMaterno)

        self.txtTel = QLineEdit(self.frControlDatos)
        self.txtTel.setObjectName(u"txtTel")

        self.verticalLayout_3.addWidget(self.txtTel)

        self.txtCorreo = QLineEdit(self.frControlDatos)
        self.txtCorreo.setObjectName(u"txtCorreo")

        self.verticalLayout_3.addWidget(self.txtCorreo)

        self.textCurso = QLineEdit(self.frControlDatos)
        self.textCurso.setObjectName(u"textCurso")

        self.verticalLayout_3.addWidget(self.textCurso)

        self.txtFechaFin = QLineEdit(self.frControlDatos)
        self.txtFechaFin.setObjectName(u"txtFechaFin")

        self.verticalLayout_3.addWidget(self.txtFechaFin)

        self.layoutWidget = QWidget(self.tab1)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(150, 320, 391, 41))
        self.frControlAlumnos = QHBoxLayout(self.layoutWidget)
        self.frControlAlumnos.setObjectName(u"frControlAlumnos")
        self.frControlAlumnos.setContentsMargins(0, 0, 0, 0)
        self.btnCancelar = QPushButton(self.layoutWidget)
        self.btnCancelar.setObjectName(u"btnCancelar")

        self.frControlAlumnos.addWidget(self.btnCancelar)

        self.btnAgregar = QPushButton(self.layoutWidget)
        self.btnAgregar.setObjectName(u"btnAgregar")

        self.frControlAlumnos.addWidget(self.btnAgregar)

        self.btnActualizar = QPushButton(self.layoutWidget)
        self.btnActualizar.setObjectName(u"btnActualizar")

        self.frControlAlumnos.addWidget(self.btnActualizar)

        self.btnLimpiar = QPushButton(self.layoutWidget)
        self.btnLimpiar.setObjectName(u"btnLimpiar")

        self.frControlAlumnos.addWidget(self.btnLimpiar)

        self.frControlExcel = QFrame(self.tab1)
        self.frControlExcel.setObjectName(u"frControlExcel")
        self.frControlExcel.setGeometry(QRect(10, 38, 191, 151))
        self.verticalLayout_4 = QVBoxLayout(self.frControlExcel)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label = QLabel(self.frControlExcel)
        self.label.setObjectName(u"label")
        font1 = QFont()
        font1.setPointSize(12)
        self.label.setFont(font1)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_4.addWidget(self.label)

        self.btnExcel = QPushButton(self.frControlExcel)
        self.btnExcel.setObjectName(u"btnExcel")
        icon = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.DocumentOpen))
        self.btnExcel.setIcon(icon)

        self.verticalLayout_4.addWidget(self.btnExcel)

        self.textCajaNombre.addTab(self.tab1, "")
        self.tab2 = QWidget()
        self.tab2.setObjectName(u"tab2")
        self.tbAlumnos = QTableWidget(self.tab2)
        self.tbAlumnos.setObjectName(u"tbAlumnos")
        self.tbAlumnos.setGeometry(QRect(10, 100, 661, 192))
        self.layoutWidget1 = QWidget(self.tab2)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(70, 320, 331, 41))
        self.horizontalLayout = QHBoxLayout(self.layoutWidget1)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.btnGuardarExcel = QPushButton(self.layoutWidget1)
        self.btnGuardarExcel.setObjectName(u"btnGuardarExcel")

        self.horizontalLayout.addWidget(self.btnGuardarExcel)

        self.btnguardarSQL = QPushButton(self.layoutWidget1)
        self.btnguardarSQL.setObjectName(u"btnguardarSQL")

        self.horizontalLayout.addWidget(self.btnguardarSQL)

        self.layoutWidget2 = QWidget(self.tab2)
        self.layoutWidget2.setObjectName(u"layoutWidget2")
        self.layoutWidget2.setGeometry(QRect(60, 40, 261, 41))
        self.horizontalLayout_2 = QHBoxLayout(self.layoutWidget2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.btnEditar = QPushButton(self.layoutWidget2)
        self.btnEditar.setObjectName(u"btnEditar")

        self.horizontalLayout_2.addWidget(self.btnEditar)

        self.btnEliminar = QPushButton(self.layoutWidget2)
        self.btnEliminar.setObjectName(u"btnEliminar")

        self.horizontalLayout_2.addWidget(self.btnEliminar)

        self.textCajaNombre.addTab(self.tab2, "")

        self.verticalLayout.addWidget(self.textCajaNombre)

        fromControl.setCentralWidget(self.centralwidget)

        self.retranslateUi(fromControl)

        self.textCajaNombre.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(fromControl)
    # setupUi

    def retranslateUi(self, fromControl):
        fromControl.setWindowTitle(QCoreApplication.translate("fromControl", u"Control", None))
        self.labeNombre.setText(QCoreApplication.translate("fromControl", u"Nombre:", None))
        self.labeApPaterno.setText(QCoreApplication.translate("fromControl", u"Apellido Paterno: ", None))
        self.labeApMaterno.setText(QCoreApplication.translate("fromControl", u"Apellido Materno:", None))
        self.labeTelefono.setText(QCoreApplication.translate("fromControl", u"Tel\u00e9fono:", None))
        self.labeCorreo.setText(QCoreApplication.translate("fromControl", u"Correo:", None))
        self.labeCurso.setText(QCoreApplication.translate("fromControl", u"Curso:", None))
        self.labefecha.setText(QCoreApplication.translate("fromControl", u"Fecha de finalizac\u00f3n:", None))
        self.btnCancelar.setText(QCoreApplication.translate("fromControl", u"Cancelar", None))
        self.btnAgregar.setText(QCoreApplication.translate("fromControl", u"Agregar", None))
        self.btnActualizar.setText(QCoreApplication.translate("fromControl", u"Actualizar", None))
        self.btnLimpiar.setText(QCoreApplication.translate("fromControl", u"Limpiar", None))
        self.label.setText(QCoreApplication.translate("fromControl", u"Registro", None))
        self.btnExcel.setText(QCoreApplication.translate("fromControl", u"Archivo Excel", None))
        self.textCajaNombre.setTabText(self.textCajaNombre.indexOf(self.tab1), QCoreApplication.translate("fromControl", u"Control de alumnos", None))
        self.btnGuardarExcel.setText(QCoreApplication.translate("fromControl", u"Guardar Excel", None))
        self.btnguardarSQL.setText(QCoreApplication.translate("fromControl", u"Guardar SQL", None))
        self.btnEditar.setText(QCoreApplication.translate("fromControl", u"Editar", None))
        self.btnEliminar.setText(QCoreApplication.translate("fromControl", u"Eliminar", None))
        self.textCajaNombre.setTabText(self.textCajaNombre.indexOf(self.tab2), QCoreApplication.translate("fromControl", u"Tabla", None))
    # retranslateUi

