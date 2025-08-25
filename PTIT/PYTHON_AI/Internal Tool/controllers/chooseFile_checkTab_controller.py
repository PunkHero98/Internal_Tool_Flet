import pandas as pd
from PyQt6.QtWidgets import QFileDialog

class chooseFile_checkTab_controller:
    def __init__(self , ui):
        self.ui = ui
        self.sheet_names = []

        self.ui.pushButton.clicked.connect(self.choose_file)
        self.ui.sheet1_cbx.currentIndexChanged.connect(self.update_sheet1)
        self.ui.sheet2_cbx.currentIndexChanged.connect(self.update_sheet2)
        self.ui.set_logo("./resources/Icons/qsl-logo.png")

    def choose_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self.ui, "Choose an excel file", "", "Excel File(*.xlsx *.xls);;All Files (*)"
        )
        if not file_path:
            return

        self.ui.lineEdit.setText(file_path)
        try:
            xls = pd.ExcelFile(file_path)
            self.sheet_names = xls.sheet_names

            self.ui.sheet1_cbx.clear()
            self.ui.sheet2_cbx.clear()

            self.ui.sheet1_cbx.addItems(self.sheet_names)
            self.ui.sheet2_cbx.addItems(self.sheet_names)
        except Exception as e:
            self.ui.show_message("Error", f"Failed to read file: {e}", error=True)

    def update_sheet1(self, index):
        sheet1 = self.ui.sheet1_cbx.currentText()
        for i in range(self.ui.sheet2_cbx.count()):
            item_text = self.ui.sheet2_cbx.itemText(i)
            self.ui.sheet2_cbx.model().item(i).setEnabled(item_text != sheet1)

    def update_sheet2(self, index):
        sheet2 = self.ui.sheet2_cbx.currentText()
        for i in range(self.ui.sheet1_cbx.count()):
            item_text = self.ui.sheet1_cbx.itemText(i)
            self.ui.sheet1_cbx.model().item(i).setEnabled(item_text != sheet2)