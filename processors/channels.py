"""Процессор цветовых каналов"""

import numpy as np
from typing import Tuple, Optional, Any


class ChannelProcessor:
    """Класс для обработки цветовых каналов"""

    @staticmethod
    def process(image: Any, channel: str) -> Tuple[bool, Optional[Any], str]:
        """
        Получение указанного цветового канала

        Args:
            image: исходное изображение
            channel: 'red', 'green' или 'blue'

        Returns:
            Tuple[bool, Optional, str]: (успех, изображение, сообщение)
        """
        try:
            if image is None:
                return False, None, "Изображение не загружено"

            result = np.zeros_like(image)
            channel_map = {"red": 2, "green": 1, "blue": 0}

            if channel not in channel_map:
                return False, None, f"Неизвестный канал: {channel}"

            result[:, :, channel_map[channel]] = image[:, :, channel_map[channel]]
            return True, result, "OK"

        except Exception as e:
            return False, None, f"Ошибка обработки канала: {str(e)}"
