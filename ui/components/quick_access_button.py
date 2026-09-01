from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout


class QuickAccessButton(QPushButton):
    def __init__(self, title="", description="", parent=None):
        super().__init__(parent)

        self.setObjectName("quickAccessButton")
        self.setCursor(Qt.PointingHandCursor)
        self.setMinimumHeight(100)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(6)

        title_label = QLabel(title)
        title_label.setObjectName("quickAccessButtonTitle")
        title_label.setAttribute(Qt.WA_TransparentForMouseEvents)

        description_label = QLabel(description)
        description_label.setObjectName("quickAccessButtonDescription")
        description_label.setWordWrap(True)
        description_label.setAttribute(Qt.WA_TransparentForMouseEvents)

        layout.addWidget(title_label)
        layout.addWidget(description_label)