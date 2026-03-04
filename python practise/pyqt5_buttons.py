# PyQt5 buttons

from PyQt5.QtWidgets import QApplication, QPushButton, QWidget
import sys

app = QApplication(sys.argv)
window = QWidget()
button = QPushButton('Click me', window)
window.show()
app.exec_()
