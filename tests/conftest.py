# Permite que las pruebas importen las carpetas del proyecto
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
