# PyQt5 images example

from PyQt5.QtWidgets import QApplication, QLabel
from PyQt5.QtGui import QPixmap
import sys

app = QApplication(sys.argv)
label = QLabel()
pixmap = QPixmap('image.png')
label.setPixmap(pixmap)
label.show()
app.exec_()
