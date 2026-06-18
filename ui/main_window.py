"""Главное окно приложения"""

import os
from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QGroupBox,
    QStatusBar,
    QMenuBar,
    QMenu,
    QSplitter,
    QMessageBox,
    QFileDialog,
    QScrollArea,
    QApplication,
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QKeySequence

from services.image_service import ImageService
from services.camera_service import CameraService
from services.validation_service import ValidationService
from processors.channels import ChannelProcessor
from processors.borders import BorderProcessor
from processors.grayscale import GrayscaleProcessor
from processors.draw_line import LineDrawer
from utils.converters import ImageConverter
from utils.messages import MessageUtils
from ui.dialogs import BorderDialog, DrawLineDialog


class MainWindow(QMainWindow):
    """Главное окно приложения"""

    def __init__(self):
        super().__init__()

        # Инициализация сервисов и процессоров
        self.image_service = ImageService()
        self.camera_service = CameraService()
        self.validation_service = ValidationService()
        self.channel_processor = ChannelProcessor()
        self.border_processor = BorderProcessor()
        self.grayscale_processor = GrayscaleProcessor()
        self.line_drawer = LineDrawer()
        self.image_converter = ImageConverter()
        self.message_utils = MessageUtils()

        # Переменные состояния
        self.current_image = None
        self.processed_image = None
        self.original_image = None

        # Настройка UI
        self.setup_ui()
        self.create_menu()
        self.setup_status_bar()

        # Применение стилей
        self.apply_styles()

        # Настройка размера окна
        self.setup_window_size()

    def setup_window_size(self):
        """Установка оптимального размера окна с учетом экрана"""
        # Получаем доступный размер экрана
        screen = QApplication.primaryScreen()
        if screen:
            screen_geometry = screen.availableGeometry()
            # Вычисляем оптимальный размер (85% от экрана, но не более 1400x900)
            screen_width = screen_geometry.width()
            screen_height = screen_geometry.height()

            window_width = min(int(screen_width * 0.85), 1400)
            window_height = min(int(screen_height * 0.85), 900)

            # Устанавливаем размер окна
            self.resize(window_width, window_height)

            # Центрируем окно
            self.center_window()
        else:
            # Значения по умолчанию, если не удалось получить экран
            self.resize(1200, 800)

    def center_window(self):
        """Центрирование окна на экране"""
        screen = QApplication.primaryScreen()
        if screen:
            frame_geometry = self.frameGeometry()
            center_point = screen.availableGeometry().center()
            frame_geometry.moveCenter(center_point)
            self.move(frame_geometry.topLeft())

    def setup_ui(self):
        """Создание основного интерфейса"""
        self.setWindowTitle("Image Processor - Обработка изображений")

        # Создаем центральный виджет
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Основной вертикальный макет
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)

        # Верхняя панель с кнопками
        top_panel = self.create_top_panel()
        main_layout.addWidget(top_panel)

        # Создаем область с прокруткой для изображений
        images_container = self.create_images_container()
        main_layout.addWidget(images_container, 1)  # 1 - растягивать

    def create_top_panel(self):
        """Создание верхней панели с кнопками"""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setSpacing(5)
        layout.setContentsMargins(0, 0, 0, 0)

        # Первая строка - загрузка и каналы
        row1 = QHBoxLayout()

        # Группа загрузки
        load_group = self.create_load_group()
        row1.addWidget(load_group)

        # Группа цветовых каналов
        channel_group = self.create_channel_group()
        row1.addWidget(channel_group)

        layout.addLayout(row1)

        # Вторая строка - обработка и сохранение
        row2 = QHBoxLayout()

        # Группа обработки
        process_group = self.create_process_group()
        row2.addWidget(process_group)

        # Группа сохранения
        save_group = self.create_save_group()
        row2.addWidget(save_group)

        layout.addLayout(row2)

        return panel

    def create_load_group(self):
        """Создание группы загрузки изображений"""
        group = QGroupBox("Загрузка")
        layout = QHBoxLayout()

        self.load_btn = QPushButton("📁 Загрузить изображение")
        self.load_btn.clicked.connect(self.load_image)
        self.load_btn.setMinimumHeight(35)

        self.webcam_btn = QPushButton("📷 Веб-камера")
        self.webcam_btn.clicked.connect(self.capture_from_webcam)
        self.webcam_btn.setMinimumHeight(35)

        layout.addWidget(self.load_btn)
        layout.addWidget(self.webcam_btn)
        group.setLayout(layout)

        return group

    def create_channel_group(self):
        """Создание группы цветовых каналов"""
        group = QGroupBox("Цветовые каналы")
        layout = QHBoxLayout()

        self.red_btn = QPushButton("🔴 Красный")
        self.red_btn.clicked.connect(lambda: self.show_channel("red"))
        self.red_btn.setMinimumHeight(35)

        self.green_btn = QPushButton("🟢 Зеленый")
        self.green_btn.clicked.connect(lambda: self.show_channel("green"))
        self.green_btn.setMinimumHeight(35)

        self.blue_btn = QPushButton("🔵 Синий")
        self.blue_btn.clicked.connect(lambda: self.show_channel("blue"))
        self.blue_btn.setMinimumHeight(35)

        layout.addWidget(self.red_btn)
        layout.addWidget(self.green_btn)
        layout.addWidget(self.blue_btn)
        group.setLayout(layout)

        return group

    def create_process_group(self):
        """Создание группы обработки"""
        group = QGroupBox("Обработка")
        layout = QHBoxLayout()

        self.border_btn = QPushButton("🖼️ Границы")
        self.border_btn.clicked.connect(self.add_border)
        self.border_btn.setMinimumHeight(35)

        self.gray_btn = QPushButton("⚫ Оттенки серого")
        self.gray_btn.clicked.connect(self.convert_to_grayscale)
        self.gray_btn.setMinimumHeight(35)

        self.line_btn = QPushButton("📏 Линия")
        self.line_btn.clicked.connect(self.draw_line)
        self.line_btn.setMinimumHeight(35)

        layout.addWidget(self.border_btn)
        layout.addWidget(self.gray_btn)
        layout.addWidget(self.line_btn)
        group.setLayout(layout)

        return group

    def create_save_group(self):
        """Создание группы сохранения"""
        group = QGroupBox("Сохранение")
        layout = QHBoxLayout()

        self.save_btn = QPushButton("💾 Сохранить")
        self.save_btn.clicked.connect(self.save_result)
        self.save_btn.setMinimumHeight(35)

        self.reset_btn = QPushButton("⟳ Сброс")
        self.reset_btn.clicked.connect(self.reset_display)
        self.reset_btn.setMinimumHeight(35)

        layout.addWidget(self.save_btn)
        layout.addWidget(self.reset_btn)
        group.setLayout(layout)

        return group

    def create_images_container(self):
        """Создание контейнера для изображений"""
        # Создаем сплиттер для двух изображений
        splitter = QSplitter(Qt.Orientation.Horizontal)

        # Левая панель - оригинал
        left_widget = self.create_image_panel("Оригинальное изображение")
        splitter.addWidget(left_widget)

        # Правая панель - результат
        right_widget = self.create_image_panel("Обработанное изображение")
        splitter.addWidget(right_widget)

        # Устанавливаем равные пропорции
        splitter.setSizes([500, 500])

        return splitter

    def create_image_panel(self, title):
        """Создание панели для отображения изображения"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setContentsMargins(5, 5, 5, 5)

        # Заголовок
        title_label = QLabel(f"<h3>{title}</h3>")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title_label)

        # Область прокрутки для изображения
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll_area.setMinimumHeight(400)

        # Метка для изображения
        image_label = QLabel("Загрузите изображение\nили сделайте снимок\nс веб-камеры")
        image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        image_label.setStyleSheet("border: 2px solid #ccc; background-color: #f5f5f5;")
        image_label.setMinimumSize(400, 300)

        scroll_area.setWidget(image_label)
        layout.addWidget(scroll_area)

        # Сохраняем ссылки
        if title == "Оригинальное изображение":
            self.original_label = image_label
            self.original_scroll = scroll_area
        else:
            self.processed_label = image_label
            self.processed_scroll = scroll_area

        return widget

    def create_menu(self):
        """Создание главного меню"""
        menubar = self.menuBar()

        # Меню Файл
        file_menu = menubar.addMenu("Файл")

        load_action = QAction("Загрузить изображение", self)
        load_action.setShortcut(QKeySequence.StandardKey.Open)
        load_action.triggered.connect(self.load_image)
        file_menu.addAction(load_action)

        webcam_action = QAction("Захват с веб-камеры", self)
        webcam_action.triggered.connect(self.capture_from_webcam)
        file_menu.addAction(webcam_action)

        file_menu.addSeparator()

        save_action = QAction("Сохранить результат", self)
        save_action.setShortcut(QKeySequence.StandardKey.Save)
        save_action.triggered.connect(self.save_result)
        file_menu.addAction(save_action)

        file_menu.addSeparator()

        exit_action = QAction("Выход", self)
        exit_action.setShortcut(QKeySequence.StandardKey.Quit)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Меню Вид
        view_menu = menubar.addMenu("Вид")

        fullscreen_action = QAction("Полный экран", self)
        fullscreen_action.setShortcut("F11")
        fullscreen_action.triggered.connect(self.toggle_fullscreen)
        view_menu.addAction(fullscreen_action)

        # Меню Обработка
        process_menu = menubar.addMenu("Обработка")

        red_action = QAction("Красный канал", self)
        red_action.triggered.connect(lambda: self.show_channel("red"))
        process_menu.addAction(red_action)

        green_action = QAction("Зеленый канал", self)
        green_action.triggered.connect(lambda: self.show_channel("green"))
        process_menu.addAction(green_action)

        blue_action = QAction("Синий канал", self)
        blue_action.triggered.connect(lambda: self.show_channel("blue"))
        process_menu.addAction(blue_action)

        process_menu.addSeparator()

        border_action = QAction("Добавить границы", self)
        border_action.triggered.connect(self.add_border)
        process_menu.addAction(border_action)

        gray_action = QAction("Оттенки серого", self)
        gray_action.triggered.connect(self.convert_to_grayscale)
        process_menu.addAction(gray_action)

        line_action = QAction("Нарисовать линию", self)
        line_action.triggered.connect(self.draw_line)
        process_menu.addAction(line_action)

        # Меню Справка
        help_menu = menubar.addMenu("Справка")

        about_action = QAction("О программе", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

    def setup_status_bar(self):
        """Создание статусной строки"""
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Готов к работе")

    def apply_styles(self):
        """Применение стилей к кнопкам"""
        button_style = """
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 5px 10px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        """

        buttons = [
            self.load_btn,
            self.webcam_btn,
            self.red_btn,
            self.green_btn,
            self.blue_btn,
            self.border_btn,
            self.gray_btn,
            self.line_btn,
            self.save_btn,
            self.reset_btn,
        ]

        for btn in buttons:
            if btn:  # Проверяем, что кнопка существует
                btn.setStyleSheet(button_style)

    def toggle_fullscreen(self):
        """Переключение полноэкранного режима"""
        if self.isFullScreen():
            self.showNormal()
            self.status_bar.showMessage("Обычный режим")
        else:
            self.showFullScreen()
            self.status_bar.showMessage("Полноэкранный режим (нажмите F11 для выхода)")

    def display_image(self, image, label):
        """Отображение изображения с адаптивным размером"""
        if image is None:
            label.clear()
            label.setText("Здесь будет результат обработки")
            return

        # Получаем размер области прокрутки
        if hasattr(label, "parent") and label.parent():
            parent = label.parent()
            if hasattr(parent, "width") and hasattr(parent, "height"):
                available_width = parent.width() - 20
                available_height = parent.height() - 20
            else:
                available_width = 500
                available_height = 400
        else:
            available_width = 500
            available_height = 400

        # Ограничиваем максимальный размер
        max_size = (min(available_width, 600), min(available_height, 500))

        pixmap = self.image_converter.cv2_to_pixmap(image, max_size)
        if pixmap:
            label.setPixmap(pixmap)
            label.setFixedSize(pixmap.size())
        else:
            label.clear()
            label.setText("Ошибка отображения изображения")

    def resizeEvent(self, event):
        """Обработка изменения размера окна"""
        super().resizeEvent(event)
        # Обновляем отображение изображений при изменении размера окна
        if hasattr(self, "original_image") and self.original_image is not None:
            self.display_image(self.original_image, self.original_label)
        if hasattr(self, "processed_image") and self.processed_image is not None:
            self.display_image(self.processed_image, self.processed_label)

    def load_image(self):
        """Загрузка изображения"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите изображение",
            "",
            "Image Files (*.png *.jpg *.jpeg *.bmp *.tiff)",
        )

        if file_path:
            result, image, error = self.image_service.load_image(file_path)
            if result:
                self.original_image = image
                self.current_image = image.copy()
                self.display_image(self.original_image, self.original_label)
                self.processed_image = None
                self.display_image(None, self.processed_label)
                self.processed_label.setText("Здесь будет результат обработки")
                self.status_bar.showMessage(f"Загружено: {os.path.basename(file_path)}")
            else:
                self.message_utils.show_error(self, "Ошибка загрузки", error)

    def capture_from_webcam(self):
        """Захват с веб-камеры"""
        result, image, error = self.camera_service.capture_from_webcam()
        if result:
            self.original_image = image
            self.current_image = image.copy()
            self.display_image(self.original_image, self.original_label)
            self.processed_image = None
            self.display_image(None, self.processed_label)
            self.processed_label.setText("Здесь будет результат обработки")
            self.status_bar.showMessage("Снимок сделан успешно")
        else:
            self.message_utils.show_error(self, "Ошибка веб-камеры", error)

    def show_channel(self, channel):
        """Отображение цветового канала"""
        if not self.validation_service.validate_image_exists(self, self.current_image):
            return

        result, image, error = self.channel_processor.process(
            self.current_image, channel
        )
        if result:
            self.processed_image = image
            self.display_image(self.processed_image, self.processed_label)
            self.status_bar.showMessage(f"Показан {channel} канал")
        else:
            self.message_utils.show_error(self, "Ошибка обработки", error)

    def add_border(self):
        """Добавление границы"""
        if not self.validation_service.validate_image_exists(self, self.current_image):
            return

        dialog = BorderDialog(self)
        if dialog.exec():
            size, color = dialog.get_values()
            result, image, error = self.border_processor.process(
                self.current_image, size, color
            )
            if result:
                self.processed_image = image
                self.display_image(self.processed_image, self.processed_label)
                self.status_bar.showMessage(f"Добавлена граница {size}px, цвет {color}")
            else:
                self.message_utils.show_error(self, "Ошибка", error)

    def convert_to_grayscale(self):
        """Преобразование в оттенки серого"""
        if not self.validation_service.validate_image_exists(self, self.current_image):
            return

        result, image, error = self.grayscale_processor.process(self.current_image)
        if result:
            self.processed_image = image
            self.display_image(self.processed_image, self.processed_label)
            self.status_bar.showMessage("Преобразовано в оттенки серого")
        else:
            self.message_utils.show_error(self, "Ошибка", error)

    def draw_line(self):
        """Рисование линии"""
        if not self.validation_service.validate_image_exists(self, self.current_image):
            return

        dialog = DrawLineDialog(self)
        if dialog.exec():
            start, end, thickness = dialog.get_values()
            result, image, error = self.line_drawer.process(
                self.current_image, start, end, thickness
            )
            if result:
                self.processed_image = image
                self.display_image(self.processed_image, self.processed_label)
                self.status_bar.showMessage("Нарисована линия")
            else:
                self.message_utils.show_error(self, "Ошибка", error)

    def save_result(self):
        """Сохранение результата"""
        if self.processed_image is None:
            self.message_utils.show_warning(
                self, "Предупреждение", "Нет обработанного изображения для сохранения"
            )
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self, "Сохранить изображение", "", "PNG Image (*.png);;JPEG Image (*.jpg)"
        )

        if file_path:
            result, error = self.image_service.save_image(
                self.processed_image, file_path
            )
            if result:
                self.status_bar.showMessage(f"Сохранено: {os.path.basename(file_path)}")
                self.message_utils.show_info(self, "Успех", "Изображение сохранено")
            else:
                self.message_utils.show_error(self, "Ошибка", error)

    def reset_display(self):
        """Сброс отображения"""
        if self.current_image is not None:
            self.display_image(self.current_image, self.processed_label)
            self.processed_image = self.current_image.copy()
            self.status_bar.showMessage("Отображение сброшено")

    def show_about(self):
        """Показать информацию о программе"""
        about_text = self.message_utils.get_about_text()
        QMessageBox.about(self, "О программе", about_text)
