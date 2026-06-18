"""Процессор добавления границ"""

import cv2
from typing import Tuple, Optional, Any


class BorderProcessor:
    """Класс для добавления границ к изображению"""

    COLOR_MAP = {
        "red": (0, 0, 255),
        "green": (0, 255, 0),
        "blue": (255, 0, 0),
        "white": (255, 255, 255),
        "black": (0, 0, 0),
    }

    @staticmethod
    def process(
        image: Any, border_size: int, color: str
    ) -> Tuple[bool, Optional[Any], str]:
        """
        Добавление границы к изображению

        Args:
            image: исходное изображение
            border_size: размер границы в пикселях
            color: цвет границы

        Returns:
            Tuple[bool, Optional, str]: (успех, изображение, сообщение)
        """
        try:
            if image is None:
                return False, None, "Изображение не загружено"

            if border_size < 1 or border_size > 100:
                return False, None, "Размер границы должен быть от 1 до 100 пикселей"

            border_color = BorderProcessor.COLOR_MAP.get(color.lower(), (255, 255, 255))

            bordered = cv2.copyMakeBorder(
                image,
                border_size,
                border_size,
                border_size,
                border_size,
                cv2.BORDER_CONSTANT,
                value=border_color,
            )

            return True, bordered, "OK"

        except Exception as e:
            return False, None, f"Ошибка добавления границы: {str(e)}"
