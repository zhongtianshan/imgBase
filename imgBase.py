import sys
import base64
from PyQt6.QtWidgets import *
from PyQt6.QtCore import Qt
from PIL import Image
from io import BytesIO

class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt6 图片 ↔ Base64 优化版")
        self.resize(750, 620)

        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # 图片转 Base64
        self.btn_img = QPushButton("选择图片 → 转 Base64")
        self.btn_copy = QPushButton("一键复制 Base64")
        self.output = QTextEdit()
        self.output.setPlaceholderText("Base64 结果在这里")

        # Base64 转图片
        self.btn_save = QPushButton("Base64 → 生成图片")
        self.input = QTextEdit()
        self.input.setPlaceholderText("粘贴 Base64 在这里（超快不卡）")

        # 布局
        layout.addWidget(self.btn_img)
        layout.addWidget(self.output)
        layout.addWidget(self.btn_copy)
        layout.addWidget(self.btn_save)
        layout.addWidget(self.input)

        # 绑定功能
        self.btn_img.clicked.connect(self.image_to_base64)
        self.btn_copy.clicked.connect(self.copy_base64)
        self.btn_save.clicked.connect(self.base64_to_image)

    # 图片 → Base64
    def image_to_base64(self):
        path, _ = QFileDialog.getOpenFileName(
            filter="图片文件 (*.png *.jpg *.jpeg *.bmp *.gif)"
        )
        if not path:
            return

        with open(path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()

        self.output.setPlainText(b64)

    # 一键复制
    def copy_base64(self):
        text = self.output.toPlainText().strip()
        if text:
            QApplication.clipboard().setText(text)
            QMessageBox.information(self, "成功", "Base64 已复制到剪贴板！")

    # ======================
    # 🔥 优化在这里：自动后缀选择框
    # ======================
    def base64_to_image(self):
        text = self.input.toPlainText().strip()
        if not text:
            QMessageBox.warning(self, "提示", "请输入 Base64")
            return

        try:
            data = base64.b64decode(text)
            img = Image.open(BytesIO(data)).convert("RGB")

            # 🔥 保存时直接选格式，不用自己输后缀
            save_path, selected_filter = QFileDialog.getSaveFileName(
                self,
                "保存图片",
                "",
                "PNG (*.png);;JPG (*.jpg);;JPEG (*.jpeg);;BMP (*.bmp)"
            )

            if not save_path:
                return

            # 🔥 自动根据选择的格式保存，不用手写后缀
            img.save(save_path)
            QMessageBox.information(self, "成功", "图片已保存！")

        except Exception as e:
            QMessageBox.critical(self, "错误", f"失败：{str(e)}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = Window()
    win.show()
    sys.exit(app.exec())

