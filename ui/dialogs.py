"""Диалоговые окна приложения"""

from PyQt6.QtWidgets import (
    QDialog,
    QFormLayout,
    QSpinBox,
    QComboBox,
    QDialogButtonBox,
    QLabel,
    QVBoxLayout,
)
from PyQt6.QtCore import Qt


class BorderDialog(QDialog):
    """Диалог для добавления границы"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Добавление границы")
        self.setModal(True)
        self.setFixedSize(350, 200)

        layout = QVBoxLayout()

        # Информационная метка
        info_label = QLabel("Настройте параметры границы:")
        info_label.setStyleSheet("font-weight: bold; margin-bottom: 10px;")
        layout.addWidget(info_label)

        # Форма
        form_layout = QFormLayout()

        self.border_size = QSpinBox()
        self.border_size.setRange(1, 100)
        self.border_size.setValue(10)
        self.border_size.setToolTip("Размер границы в пикселях (1-100)")

        self.color = QComboBox()
        self.color.addItems(["white", "black", "red", "green", "blue"])
        self.color.setToolTip("Выберите цвет границы")

        form_layout.addRow("Размер границы (px):", self.border_size)
        form_layout.addRow("Цвет:", self.color)

        layout.addLayout(form_layout)

        # Кнопки
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

        self.setLayout(layout)

    def get_values(self):
        """Получить значения параметров"""
        return self.border_size.value(), self.color.currentText()


class DrawLineDialog(QDialog):
    """Диалог для рисования линии"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Рисование линии")
        self.setModal(True)
        self.setFixedSize(350, 300)

        layout = QVBoxLayout()

        # Информационная метка
        info_label = QLabel("Введите параметры линии:")
        info_label.setStyleSheet("font-weight: bold; margin-bottom: 10px;")
        layout.addWidget(info_label)

        # Форма
        form_layout = QFormLayout()

        self.start_x = QSpinBox()
        self.start_x.setRange(0, 9999)
        self.start_x.setValue(100)
        self.start_x.setToolTip("X координата начала линии")

        self.start_y = QSpinBox()
        self.start_y.setRange(0, 9999)
        self.start_y.setValue(100)
        self.start_y.setToolTip("Y координата начала линии")

        self.end_x = QSpinBox()
        self.end_x.setRange(0, 9999)
        self.end_x.setValue(200)
        self.end_x.setToolTip("X координата конца линии")

        self.end_y = QSpinBox()
        self.end_y.setRange(0, 9999)
        self.end_y.setValue(200)
        self.end_y.setToolTip("Y координата конца линии")

        self.thickness = QSpinBox()
        self.thickness.setRange(1, 10)
        self.thickness.setValue(2)
        self.thickness.setToolTip("Толщина линии (1-10 пикселей)")

        form_layout.addRow("Начальная точка X:", self.start_x)
        form_layout.addRow("Начальная точка Y:", self.start_y)
        form_layout.addRow("Конечная точка X:", self.end_x)
        form_layout.addRow("Конечная точка Y:", self.end_y)
        form_layout.addRow("Толщина линии:", self.thickness)

        layout.addLayout(form_layout)

        # Кнопки
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

        self.setLayout(layout)

    def get_values(self):
        """Получить значения параметров"""
        start = (self.start_x.value(), self.start_y.value())
        end = (self.end_x.value(), self.end_y.value())
        thickness = self.thickness.value()
        return start, end, thickness
