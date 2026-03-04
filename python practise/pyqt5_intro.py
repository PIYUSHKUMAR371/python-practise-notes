# PyQt5 GUI introduction

from PyQt5.QtWidgets import QApplication, QWidget
import sys

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle('PyQt5 Intro')
window.show()
app.exec_()
