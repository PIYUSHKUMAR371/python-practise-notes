# PyQt5 layout managers

from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QPushButton
import sys

app = QApplication(sys.argv)
window = QWidget()
layout = QHBoxLayout()
layout.addWidget(QPushButton('One'))
layout.addWidget(QPushButton('Two'))
window.setLayout(layout)
window.show()
app.exec_()
