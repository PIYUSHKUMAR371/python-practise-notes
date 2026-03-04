# PyQt5 labels example

from PyQt5.QtWidgets import QApplication, QLabel, QWidget, QVBoxLayout
import sys

app = QApplication(sys.argv)
window = QWidget()
layout = QVBoxLayout()
label = QLabel('This is a label')
layout.addWidget(label)
window.setLayout(layout)
window.show()
app.exec_()
