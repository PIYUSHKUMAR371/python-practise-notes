# PyQt5 checkboxes

from PyQt5.QtWidgets import QApplication, QCheckBox, QWidget, QVBoxLayout
import sys

app = QApplication(sys.argv)
window = QWidget()
layout = QVBoxLayout()
cb = QCheckBox('Option')
layout.addWidget(cb)
window.setLayout(layout)
window.show()
app.exec_()
