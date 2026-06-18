#!/usr/bin/env python3
"""
Image Processing Application
"""

import sys
import os

# Добавляем путь к проекту
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Импортируем PyQt6
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt

# Импортируем главное окно
from ui.main_window import MainWindow


def main():
    """Главная функция запуска приложения"""
    # Включение масштабирования для высоких DPI
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    app = QApplication(sys.argv)
    app.setApplicationName("Image Processor")
    app.setOrganizationName("ImageApp")

    # Установка стиля (опционально)
    app.setStyle("Fusion")

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
