"""Сервис для работы с изображениями"""

import cv2
import os
from typing import Tuple, Optional, Any


class ImageService:
    """Сервис для загрузки и сохранения изображений"""

    SUPPORTED_FORMATS = (".png", ".jpg", ".jpeg", ".bmp", ".tiff")

    @staticmethod
    def load_image(file_path: str) -> Tuple[bool, Optional[Any], str]:
        """
        Загрузка изображения с диска

        Args:
            file_path: путь к файлу

        Returns:
            Tuple[bool, Optional, str]: (успех, изображение, сообщение об ошибке)
        """
        try:
            if not os.path.exists(file_path):
                return False, None, f"Файл не найден: {file_path}"

            if not file_path.lower().endswith(ImageService.SUPPORTED_FORMATS):
                return (
                    False,
                    None,
                    f"Неподдерживаемый формат. Используйте: {', '.join(ImageService.SUPPORTED_FORMATS)}",
                )

            image = cv2.imread(file_path)
            if image is None:
                return (
                    False,
                    None,
                    "Не удалось прочитать файл. Возможно, файл поврежден.",
                )

            return True, image, "OK"

        except Exception as e:
            return False, None, f"Ошибка загрузки: {str(e)}"

    @staticmethod
    def save_image(image: Any, file_path: str) -> Tuple[bool, str]:
        """
        Сохранение изображения на диск

        Args:
            image: изображение OpenCV
            file_path: путь для сохранения

        Returns:
            Tuple[bool, str]: (успех, сообщение об ошибке)
        """
        try:
            success = cv2.imwrite(file_path, image)
            if not success:
                return (
                    False,
                    "Не удалось сохранить изображение. Проверьте права доступа.",
                )
            return True, "OK"
        except Exception as e:
            return False, f"Ошибка сохранения: {str(e)}"
