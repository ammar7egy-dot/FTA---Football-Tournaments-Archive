from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout


class SplashPage(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("splashPage")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(12)
        layout.setAlignment(Qt.AlignCenter)

        title = QLabel("Football Tournaments Archive")
        title.setObjectName("splashTitle")
        title.setAlignment(Qt.AlignCenter)

        subtitle = QLabel("Preserving football history.")
        subtitle.setObjectName("splashSubtitle")
        subtitle.setAlignment(Qt.AlignCenter)

        version = QLabel("FTA • v0.1.0")
        version.setObjectName("splashVersion")
        version.setAlignment(Qt.AlignCenter)

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(10)
        layout.addWidget(version)