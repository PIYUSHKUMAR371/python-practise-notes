# PyQt5 radio buttons

from PyQt5.QtWidgets import QApplication, QRadioButton, QWidget, QVBoxLayout
import sys

app = QApplication(sys.argv)
window = QWidget()
layout = QVBoxLayout()
rb1 = QRadioButton('A')
rb2 = QRadioButton('B')
layout.addWidget(rb1)
layout.addWidget(rb2)
window.setLayout(layout)
window.show()
app.exec_()
