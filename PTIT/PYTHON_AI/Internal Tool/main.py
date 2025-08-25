import sys
from PyQt6.QtWidgets import QApplication
from UI.main_window import MainWindow
from controllers.chooseFile_checkTab_controller import chooseFile_checkTab_controller

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    controller = chooseFile_checkTab_controller(window)
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()