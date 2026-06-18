"""Сервис для валидации"""

from PyQt6.QtWidgets import QMessageBox
from typing import Any


class ValidationService:
    """Сервис для проверки различных условий"""

    @staticmethod
    def validate_image_exists(parent: Any, image: Any) -> bool:
        """
        Проверка существования изображения

        Args:
            parent: родительское окно для отображения сообщения
            image: изображение для проверки

        Returns:
            bool: True если изображение существует
        """
        if image is None:
            QMessageBox.warning(
                parent,
                "Предупреждение",
                "Сначала загрузите изображение или сделайте снимок",
            )
            return False
        return True

    @staticmethod
    def validate_coordinates(
        parent: Any, x: int, y: int, max_x: int, max_y: int
    ) -> bool:
        """
        Проверка координат

        Args:
            parent: родительское окно
            x, y: проверяемые координаты
            max_x, max_y: максимальные значения

        Returns:
            bool: True если координаты в пределах
        """
        if x < 0 or x >= max_x or y < 0 or y >= max_y:
            QMessageBox.warning(
                parent,
                "Предупреждение",
                f"Координаты ({x}, {y}) выходят за пределы изображения ({max_x}, {max_y})",
            )
            return False
        return True
