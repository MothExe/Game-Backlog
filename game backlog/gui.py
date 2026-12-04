# Copyright (C) 2026 Hominis
# SPDX-License-Identifier: GPL-3.0-or-later

import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QPushButton
from PySide6.QtCore import Qt, QTimer

def start_gui():
    app = QApplication(sys.argv)
    window = QWidget()

    window.setWindowTitle("Game Backlog")
    window.resize(900, 600)

    layout = QVBoxLayout(window)
    layout.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
    layout.setContentsMargins(20, 20, 20, 20)

    label = QLabel("Welcome to your backlog!")
    layout.addWidget(label)

    button = QPushButton("Add game")
    button.setFixedSize(150, 35)
    layout.addWidget(button)

    def button_clicked():
        print("Button clicked")
        button.setText("Button clicked")
        button.setEnabled(False)

        QTimer.singleShot(2000, reset_button)

    def reset_button():
        button.setText("Add game")
        button.setEnabled(True)

    button.clicked.connect(button_clicked)

    window.show()

    sys.exit(app.exec())