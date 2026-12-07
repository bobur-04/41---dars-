import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton
print("hello bobur")
app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("mening dasturim")
oyna.resize(400, 450)

label = QLabel("", oyna)
label.move(30, 70)
label.resize(300, 30)

text = QLineEdit(oyna)
text.move(10, 10)

btn = QPushButton(oyna)
btn.move(10, 40)

def clic():
    amal = text.text().split(" ")
    amal[0] = int(amal[0])
    amal[2] = int(amal[2])
    if amal[1] == "/":
           label.setText(str(amal[0] / amal[2]))

    elif amal[1] == "+":
        label.setText(str(amal[0] + amal[2]))

    elif amal[1] == "-":
        label.setText(str(amal[0] - amal[2]))

    elif amal[1] == "*":
        label.setText(str(amal[0] * amal[2]))

btn.clicked.connect(clic)

oyna.show()
sys.exit(app.exec())

