from PySide6.QtCore import Qt
from PySide6.QtWidgets import QPushButton


class BaseButton(QPushButton):
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)

        self.setCursor(Qt.PointingHandCursor)
        self.setMinimumHeight(42)
        self.setObjectName("baseButton")

    def set_active(self, active=True):
        self.setProperty("active", active)

        style = self.style()
        style.unpolish(self)
        style.polish(self)
        self.update()