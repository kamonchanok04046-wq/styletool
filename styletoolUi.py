try:
	from PySide6 import QtCore, QtGui, QtWidgets
	from shiboken6 import wrapInstance
except:
	from PySide2 import QtCore, QtGui, QtWidgets
	from shiboken2 import wrapInstance
import maya.OpenMayaUI as omui 

IMAGE_DIR = 'C:/Users/asus/Documents/maya/scripts/styletool'

class StyleToolDialog(QtWidgets.QDialog):
	def __init__(self, parent=None):
		super().__init__(parent)

		self.setWindowTitle('Style Tool')
		self.resize(300,100)

		self.mainLayout = QtWidgets.QVBoxLayout()
		self.setLayout(self.mainLayout)
		self.setStyleSheet(
			'''
				QDialog{
					front-family: Papyrus;
					background-color: #FFC7A7
				}

			'''

		)

		self.imgeLabel = QtWidgets.QLabel()
		self.imgePixmap = QtGui.QPixmap(f'{IMAGE_DIR}/dan.png')
		scaledPixmap = self.imgePixmap.scaled(
			QtCore.QSize(300,300),
			QtCore.Qt.KeepAspectRatio,
			QtCore.Qt.SmoothTransformation
		)

		self.imgeLabel.setPixmap(scaledPixmap)
		self.mainLayout.addWidget(self.imgeLabel)

		self.nameLayout = QtWidgets.QHBoxLayout()
		self.mainLayout.addLayout(self.nameLayout)
		self.nameLabel = QtWidgets.QLabel('Name')
		self.nameLabel.setStyleSheet(
			'''
				QLabel {
					font-size: 14px;
					color: #000000;
				}
			'''
		)
		self.nameLineEdit = QtWidgets.QLineEdit()
		self.nameLineEdit.setStyleSheet(
			'''
				QLineEdit {
					background-color: #F5E5C4;
					border-radius: 8px;
					font-family: Arial;
					font-weight: bold;
				}

			'''
		)
		self.nameLayout.addWidget(self.nameLabel)
		self.nameLayout.addWidget(self.nameLineEdit)

		self.buttonLayout = QtWidgets.QHBoxLayout()
		self.mainLayout.addLayout(self.buttonLayout)
		self.selectButton = QtWidgets.QPushButton('Select')
		self.selectButton.setStyleSheet(
			'''
				QPushButton {
					background-color: #FFB8DC;
					border-radius: 12px;
					font-size: 16px;
					font-family: Papyrus;
					font-weight: bold;
					padding: 4px;
					color: #000000
				}
				QPushButton:hover {
					background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 beige, stop:1 #FDAAAA);
				}
				QPushButton:pressed {
					background-color: black;
				}

			'''
		)

		self.cancelButton = QtWidgets.QPushButton('Cancel')
		self.cancelButton.setStyleSheet(
			'''
				QPushButton {
					background-color: #FFB8DC;
					border-radius: 12px;
					font-size: 16px;
					font-family: Papyrus;
					font-weight: bold;
					padding: 4px;
					color: #000000
				}
				QPushButton:hover {
					background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 beige, stop:1 #FDAAAA);
				}
				QPushButton:pressed {
					background-color: black;
				}

			'''
		)
		self.buttonLayout.addWidget(self.selectButton)
		self.buttonLayout.addWidget(self.cancelButton)

		self.mainLayout.addStretch()


def run():
	global ui 
	try: 
		ui.close()
	except:
		pass
	ptr = wrapInstance(int(omui.MQtUtil.mainWindow()), QtWidgets.QWidget)
	ui = StyleToolDialog(parent=ptr)
	ui.show()
