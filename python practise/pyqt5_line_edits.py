# PyQt5 line edit example

from PyQt5.QtWidgets import QApplication, QLineEdit, QWidget, QVBoxLayout
import sys

app = QApplication(sys.argv)
window = QWidget()
layout = QVBoxLayout()
le = QLineEdit()
layout.addWidget(le)
window.setLayout(layout)
window.show()
app.exec_()
