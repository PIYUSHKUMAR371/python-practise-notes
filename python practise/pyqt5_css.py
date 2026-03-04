# PyQt5 CSS styles

from PyQt5.QtWidgets import QApplication, QPushButton
import sys

app = QApplication(sys.argv)
btn = QPushButton('Styled')
btn.setStyleSheet('background-color: cyan; font-size: 20px;')
btn.show()
app.exec_()
