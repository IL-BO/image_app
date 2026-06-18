"""Процессор рисования линий"""

import cv2
from typing import Tuple, Optional, Any


class LineDrawer:
    """Класс для рисования линий на изображении"""

    @staticmethod
    def process(
        image: Any,
        start_point: Tuple[int, int],
        end_point: Tuple[int, int],
        thickness: int = 2,
    ) -> Tuple[bool, Optional[Any], str]:
        """
        Рисование линии на изображении

        Args:
            image: исходное изображение
            start_point: начальная точка (x, y)
            end_point: конечная точка (x, y)
            thickness: толщина линии

        Returns:
            Tuple[bool, Optional, str]: (успех, изображение, сообщение)
        """
        try:
            if image is None:
                return False, None, "Изображение не загружено"

            if thickness < 1 or thickness > 10:
                return False, None, "Толщина линии должна быть от 1 до 10"

            height, width = image.shape[:2]

            # Проверка координат
            for x, y in [start_point, end_point]:
                if x < 0 or x >= width or y < 0 or y >= height:
                    return (
                        False,
                        None,
                        f"Координаты ({x}, {y}) выходят за пределы изображения",
                    )

            result = image.copy()
            cv2.line(result, start_point, end_point, (0, 255, 0), thickness)

            return True, result, "OK"

        except Exception as e:
            return False, None, f"Ошибка рисования линии: {str(e)}"
