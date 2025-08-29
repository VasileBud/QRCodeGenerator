from __future__ import annotations

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QLabel, QMessageBox, QSizePolicy, QFileDialog
)

from src.core.qr_service import generate_qr_png


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("QR Code Generator")

        self._last_bytes: bytes

        self._build_ui()

    def _build_ui(self):
        central = QWidget(self)
        self.setCentralWidget(central)

        root = QVBoxLayout(central)
        root.setContentsMargins(16, 16, 16, 16)
        root.setSpacing(12)

        row = QHBoxLayout()
        row.setSpacing(8)
        root.addLayout(row)

        self.linkInput = QLineEdit(self)
        self.linkInput.setObjectName("linkInput")
        self.linkInput.setPlaceholderText("Enter URL or text…")
        self.linkInput.returnPressed.connect(self.on_generate_clicked)
        row.addWidget(self.linkInput, 1)

        self.generateButton = QPushButton("Generate", self)
        self.generateButton.setObjectName("generateButton")
        self.generateButton.clicked.connect(self.on_generate_clicked)
        row.addWidget(self.generateButton)

        self.saveButton = QPushButton("Save", self)
        self.saveButton.setObjectName("saveButton")
        self.saveButton.clicked.connect(self.on_save_clicked)
        self.saveButton.setEnabled(False)
        row.addWidget(self.saveButton)

        self.previewLabel = QLabel("(preview)", self)
        self.previewLabel.setObjectName("previewLabel")
        self.previewLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.previewLabel.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.previewLabel.setMinimumHeight(320)
        self.previewLabel.setStyleSheet("border: 1px solid rgba(0,0,0,0.15);")
        self.previewLabel.setScaledContents(True)
        root.addWidget(self.previewLabel, 1)

        self.resize(520, 520)

    def on_generate_clicked(self):
        text = self.linkInput.text().strip()
        if not text:
            QMessageBox.information(self, "Input required", "Please enter a URL or some text.")
            return
        try:
            png_bytes = generate_qr_png(text)
            self._last_bytes = png_bytes

            pix = QPixmap()
            if not pix.loadFromData(png_bytes, "PNG"):
                raise RuntimeError("Cannot load QR image from bytes.")
            self.previewLabel.setPixmap(pix)
            self.previewLabel.setText("")

            self.saveButton.setEnabled(True)
        except Exception as exc:
            QMessageBox.critical(self, "Error", f"Failed to generate QR code:\n{exc}")

    def on_save_clicked(self):
        if not self._last_bytes:
            QMessageBox.information(self, "Nothing to save", "Generate a QR first.")
            return

        path, _ = QFileDialog.getSaveFileName(
            self,
            "Save QR Code",
            "qrcode.png",
            "PNG Files (*.png)"
        )
        if not path:
            return

        try:
            with open(path, "wb") as f:
                f.write(self._last_bytes)
        except Exception as exc:
            QMessageBox.critical(self, "Error", f"Failed to save QR code:\n{exc}")
