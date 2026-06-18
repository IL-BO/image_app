"""Сервис для работы с веб-камерой"""

import cv2
from typing import Tuple, Optional, Any


class CameraService:
    """Сервис для захвата изображений с веб-камеры"""

    @staticmethod
    def capture_from_webcam() -> Tuple[bool, Optional[Any], str]:
        cap = None
        try:
            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                solutions = (
                    "Возможные пути решения:\n"
                    "1. Проверьте подключение веб-камеры\n"
                    "2. Закройте другие приложения, использующие камеру\n"
                    "3. Установите драйверы для веб-камеры\n"
                    "4. Проверьте разрешения на доступ к камере\n"
                    "5. Перезагрузите компьютер"
                )
                return (
                    False,
                    None,
                    f"Не удалось подключиться к веб-камере.\n\n{solutions}",
                )
            # Показываем предпросмотр
            while True:
                ret, frame = cap.read()
                if not ret:
                    return False, None, "Не удается получить изображение с камеры"

                cv2.imshow("Press SPACE to make foto, ESC for cancel", frame)

                key = cv2.waitKey(1) & 0xFF
                if key == 32:  # SPACE
                    return True, frame, "OK"
                elif key == 27:  # ESC
                    return False, None, "Съемка отменена пользователем"

        except Exception as e:
            return False, None, f"Ошибка при работе с веб-камерой: {str(e)}"
        finally:
            if cap:
                cap.release()
            cv2.destroyAllWindows()
