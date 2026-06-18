"""Процессоры обработки изображений"""

from processors.channels import ChannelProcessor
from processors.borders import BorderProcessor
from processors.grayscale import GrayscaleProcessor
from processors.draw_line import LineDrawer

__all__ = ["ChannelProcessor", "BorderProcessor", "GrayscaleProcessor", "LineDrawer"]
