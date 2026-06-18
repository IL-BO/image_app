"""Процессор преобразования в оттенки серого"""

import cv2
from typing import Tuple, Optional, Any


class GrayscaleProcessor:
    """Класс для преобразования изображения в оттенки серого"""

    @staticmethod
    def process(image: Any) -> Tuple[bool, Optional[Any], str]:
        """
        Преобразование изображения в оттенки серого

        Args:
            image: исходное изображение

        Returns:
            Tuple[bool, Optional, str]: (успех, изображение, сообщение)
        """
        try:
            if image is None:
                return False, None, "Изображение не загружено"

            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            result = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

            return True, result, "OK"

        except Exception as e:
            return False, None, f"Ошибка преобразования: {str(e)}"
