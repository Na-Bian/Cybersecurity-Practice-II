import os
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication,
    QFileDialog,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from hide import Hide


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("BMP LSB 信息隐藏")
        self.resize(760, 520)

        container = QWidget()
        self.setCentralWidget(container)

        root = QVBoxLayout(container)
        root.setContentsMargins(18, 18, 18, 18)
        root.setSpacing(14)

        root.addWidget(self._build_hide_group())
        root.addWidget(self._build_extract_group())
        root.addWidget(self._build_info_group())

    def _build_hide_group(self):
        group = QGroupBox("隐藏信息")
        layout = QGridLayout(group)
        layout.setColumnStretch(1, 1)

        self.input_edit = QLineEdit()
        self.output_edit = QLineEdit()
        self.secret_edit = QTextEdit()
        self.secret_edit.setFixedHeight(86)

        input_button = QPushButton("选择图片")
        input_button.clicked.connect(self.choose_input)

        output_button = QPushButton("另存为")
        output_button.clicked.connect(self.choose_output)

        hide_button = QPushButton("写入携密图")
        hide_button.clicked.connect(self.hide_secret)
        hide_button.setMinimumHeight(34)

        layout.addWidget(QLabel("原始图片"), 0, 0)
        layout.addWidget(self.input_edit, 0, 1)
        layout.addWidget(input_button, 0, 2)

        layout.addWidget(QLabel("输出图片"), 1, 0)
        layout.addWidget(self.output_edit, 1, 1)
        layout.addWidget(output_button, 1, 2)

        layout.addWidget(QLabel("隐藏文本"), 2, 0, alignment=Qt.AlignmentFlag.AlignTop)
        layout.addWidget(self.secret_edit, 2, 1, 1, 2)
        layout.addWidget(hide_button, 3, 1, 1, 2)

        return group

    def _build_extract_group(self):
        group = QGroupBox("提取信息")
        layout = QGridLayout(group)
        layout.setColumnStretch(1, 1)

        self.extract_edit = QLineEdit()
        self.result_edit = QTextEdit()
        self.result_edit.setFixedHeight(82)

        extract_file_button = QPushButton("选择携密图")
        extract_file_button.clicked.connect(self.choose_extract_file)

        extract_button = QPushButton("提取文本")
        extract_button.clicked.connect(self.extract_secret)
        extract_button.setMinimumHeight(34)

        layout.addWidget(QLabel("携密图片"), 0, 0)
        layout.addWidget(self.extract_edit, 0, 1)
        layout.addWidget(extract_file_button, 0, 2)

        layout.addWidget(QLabel("提取结果"), 1, 0, alignment=Qt.AlignmentFlag.AlignTop)
        layout.addWidget(self.result_edit, 1, 1, 1, 2)
        layout.addWidget(extract_button, 2, 1, 1, 2)

        return group

    def _build_info_group(self):
        group = QGroupBox("图像信息")
        layout = QHBoxLayout(group)

        self.info_label = QLabel("未选择图片")
        self.info_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)

        layout.addWidget(self.info_label, 1)

        return group

    def choose_input(self):
        path, _ = QFileDialog.getOpenFileName(
            self,
            "选择原始图片",
            os.getcwd(),
            "BMP Images (*.bmp);;All Files (*)",
        )
        if not path:
            return

        self.input_edit.setText(path)
        if not self.output_edit.text().strip():
            root, ext = os.path.splitext(path)
            self.output_edit.setText(f"{root}_stego{ext}")
        self._load_info(path)

    def choose_output(self):
        path, _ = QFileDialog.getSaveFileName(
            self,
            "保存携密图片",
            self.output_edit.text().strip() or os.getcwd(),
            "BMP Images (*.bmp);;All Files (*)",
        )
        if path:
            if not path.lower().endswith(".bmp"):
                path += ".bmp"
            self.output_edit.setText(path)

    def choose_extract_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self,
            "选择携密图片",
            os.getcwd(),
            "BMP Images (*.bmp);;All Files (*)",
        )
        if path:
            self.extract_edit.setText(path)
            self._load_info(path)

    def hide_secret(self):
        input_bmp = self.input_edit.text().strip()
        output_bmp = self.output_edit.text().strip()
        secret = self.secret_edit.toPlainText()

        if not input_bmp or not output_bmp:
            self._warn("请先选择原始图片和输出路径！")
            return
        if secret == "":
            self._warn("请输入要隐藏的文本！")
            return

        try:
            hider = Hide(input_bmp, output_bmp, secret)
            hider.hide()
        except Exception as exc:
            self._error(str(exc))
            return

        self.extract_edit.setText(output_bmp)
        self._load_info(output_bmp)
        QMessageBox.information(self, "完成", f"携密图片已保存：\n{output_bmp}")

    def extract_secret(self):
        bmp = self.extract_edit.text().strip()
        if not bmp:
            self._warn("请先选择携密图片！")
            return

        try:
            text = Hide(bmp).extract()
        except Exception as exc:
            self._error(str(exc))
            return

        self.result_edit.setPlainText(text)

    def show_bmp_info(self):
        path = self.input_edit.text().strip() or self.extract_edit.text().strip()
        if not path:
            self._warn("请先选择一个 BMP 文件！")
            return
        self._load_info(path)

    def _load_info(self, path):
        try:
            hider = Hide(path)
        except Exception as exc:
            self.info_label.setText(str(exc))
            return

        self.info_label.setText(
            f"{os.path.basename(path)} | "
            f"{hider.width} x {hider.height_abs} | "
            f"{hider.bitcount} 位 | "
            f"可隐藏约 {hider.capacity_bytes()} 字节"
        )

    def _warn(self, message):
        QMessageBox.warning(self, "提示", message)

    def _error(self, message):
        QMessageBox.critical(self, "错误", message)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
