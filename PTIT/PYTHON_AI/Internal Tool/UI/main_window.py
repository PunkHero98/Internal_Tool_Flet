from PyQt6.QtWidgets import QMainWindow , QMessageBox
from PyQt6.QtGui import QPixmap
from UI.mainwindow import Ui_MainWindow
import os

class MainWindow(QMainWindow , Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

    def set_logo(self , relative_path: str):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        logo_path = os.path.join(base_dir, relative_path)

        if os.path.exists(logo_path):
            pixmap = QPixmap(logo_path)
            self.label_2.setPixmap(pixmap)
        else:
            QMessageBox.warning(self, "Logo Missing", f"Logo does not exist: {logo_path}")

    def show_message(self, title, text, error=False):
        if error:
            QMessageBox.critical(self, title, text)
        else:
            QMessageBox.information(self, title, text)

    def get_selected_sheets(self):
        return self.sheet1_cbx.currentText(), self.sheet2_cbx.currentText()
