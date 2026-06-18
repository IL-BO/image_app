"""Утилиты для отображения сообщений"""

from PyQt6.QtWidgets import QMessageBox
from typing import Optional


class MessageUtils:
    """Класс для отображения стандартных сообщений"""

    @staticmethod
    def show_info(parent, title: str, message: str) -> None:
        """
        Отображение информационного сообщения

        Args:
            parent: родительское окно
            title: заголовок окна
            message: текст сообщения
        """
        QMessageBox.information(parent, title, message)

    @staticmethod
    def show_warning(parent, title: str, message: str) -> None:
        """
        Отображение предупреждения

        Args:
            parent: родительское окно
            title: заголовок окна
            message: текст сообщения
        """
        QMessageBox.warning(parent, title, message)

    @staticmethod
    def show_error(parent, title: str, message: str) -> None:
        """
        Отображение сообщения об ошибке

        Args:
            parent: родительское окно
            title: заголовок окна
            message: текст сообщения
        """
        QMessageBox.critical(parent, title, message)

    @staticmethod
    def show_question(parent, title: str, message: str) -> bool:
        """
        Отображение вопроса с кнопками Да/Нет

        Args:
            parent: родительское окно
            title: заголовок окна
            message: текст вопроса

        Returns:
            bool: True если пользователь выбрал Да, иначе False
        """
        reply = QMessageBox.question(
            parent,
            title,
            message,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        return reply == QMessageBox.StandardButton.Yes

    @staticmethod
    def get_about_text() -> str:
        """
        Получение текста для окна "О программе"

        Returns:
            str: HTML текст для отображения
        """
        return """
        <h2>Image Processing Application</h2>
        <p><b>Приложение для обработки изображений</b></p>
        <br>
        <h3>Функционал:</h3>
        <ul>
            <li>📁 Загрузка изображений (PNG, JPG, JPEG, BMP, TIFF)</li>
            <li>📷 Захват с веб-камеры с предпросмотром</li>
            <li>🎨 Отображение цветовых каналов (красный, зеленый, синий)</li>
            <li>🖼️ Добавление границ с настраиваемым размером и цветом</li>
            <li>⚫ Преобразование в оттенки серого</li>
            <li>📏 Рисование зеленой линии с заданными координатами</li>
            <li>💾 Сохранение обработанных изображений</li>
        </ul>
        <br>
        <h3>Используемые технологии:</h3>
        <ul>
            <li> Python 3.11+</li>
            <li> PyQt6 6.5.2 - графический интерфейс</li>
            <li> OpenCV 4.8.1 - обработка изображений</li>
            <li> NumPy 1.24.3 - числовые операции</li>
        </ul>
        <br>
        <p><b>Архитектура:</b> Модульная структура</p>
        <p><b>© 2024</b> Учебная практика</p>
        """

    @staticmethod
    def get_webcam_error_message() -> str:
        """
        Получение сообщения об ошибке веб-камеры с путями решения

        Returns:
            str: Текст ошибки с решениями
        """
        return (
            "Не удалось подключиться к веб-камере.\n\n"
            "Возможные пути решения:\n"
            "1. Проверьте физическое подключение веб-камеры\n"
            "2. Закройте другие приложения, использующие камеру (Zoom, Skype, Telegram)\n"
            "3. Установите или обновите драйверы для веб-камеры\n"
            "4. Проверьте разрешения на доступ к камере в настройках системы\n"
            "5. Перезагрузите компьютер\n"
            "6. Проверьте, что камера не заблокирована аппаратно (кнопка на ноутбуке)"
        )
