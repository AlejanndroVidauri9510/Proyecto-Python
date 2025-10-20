import config
import sys
from PySide6.QtWidgets import QApplication 
from Recursos.AlumnosWindow import ControlAlumnosWindow

app=QApplication(sys.argv)
ventana=ControlAlumnosWindow()
ventana.show()
sys.exit(app.exec()) 