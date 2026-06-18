"""Утилиты для конвертации изображений"""

import cv2
import numpy as np
from PyQt6.QtGui import QPixmap, QImage
from PyQt6.QtCore import Qt
from typing import Optional, Any


class ImageConverter:
    """Класс для конвертации изображений между форматами"""

    @staticmethod
    def cv2_to_pixmap(image: Any, max_size: tuple = (600, 600)) -> Optional[QPixmap]:
        """
        Конвертация изображения OpenCV в QPixmap для отображения в PyQt6

        Args:
            image: изображение в формате OpenCV (numpy array)
            max_size: максимальный размер для масштабирования (width, height)

        Returns:
            QPixmap или None если изображение пустое
        """
        if image is None:
            return None

        try:
            # Конвертация цветового пространства
            if len(image.shape) == 3:
                # BGR (OpenCV) to RGB (Qt)
                image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            else:
                # Grayscale to RGB
                image_rgb = cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)

            # Получение размеров
            height, width, channel = image_rgb.shape
            bytes_per_line = 3 * width

            # Создание QImage
            qimage = QImage(
                image_rgb.data,
                width,
                height,
                bytes_per_line,
                QImage.Format.Format_RGB888,
            )

            # Конвертация в QPixmap и масштабирование
            pixmap = QPixmap.fromImage(qimage)
            pixmap = pixmap.scaled(
                max_size[0],
                max_size[1],
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )

            return pixmap

        except Exception as e:
            print(f"Ошибка конвертации изображения: {str(e)}")
            return None

    @staticmethod
    def pixmap_to_cv2(pixmap: QPixmap) -> Optional[np.ndarray]:
        """
        Конвертация QPixmap в изображение OpenCV

        Args:
            pixmap: QPixmap для конвертации

        Returns:
            numpy array в формате BGR (OpenCV)
        """
        if pixmap is None or pixmap.isNull():
            return None

        try:
            # Конвертация в QImage
            qimage = pixmap.toImage()

            # Получение данных
            width = qimage.width()
            height = qimage.height()

            # Конвертация в numpy array
            ptr = qimage.bits()
            ptr.setsize(qimage.sizeInBytes())

            # В зависимости от формата изображения
            if qimage.format() == QImage.Format.Format_RGB888:
                arr = np.array(ptr).reshape(height, width, 3)
                # RGB to BGR
                arr = cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)
            else:
                # Для других форматов
                arr = np.array(ptr).reshape(height, width, 4)
                arr = cv2.cvtColor(arr, cv2.COLOR_RGBA2BGR)

            return arr

        except Exception as e:
            print(f"Ошибка конвертации QPixmap: {str(e)}")
            return None

    @staticmethod
    def resize_image(image: Any, max_width: int = 800, max_height: int = 600) -> Any:
        """
        Изменение размера изображения с сохранением пропорций

        Args:
            image: исходное изображение
            max_width: максимальная ширина
            max_height: максимальная высота

        Returns:
            Измененное изображение
        """
        if image is None:
            return None

        height, width = image.shape[:2]

        # Вычисление коэффициента масштабирования
        scale = min(max_width / width, max_height / height)

        if scale < 1:
            new_width = int(width * scale)
            new_height = int(height * scale)
            return cv2.resize(image, (new_width, new_height))

        return image
