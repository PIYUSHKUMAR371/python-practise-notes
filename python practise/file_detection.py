# File detection example

import os

path = "example.txt"
if os.path.exists(path):
    print("File exists")
else:
    print("File does not exist")
