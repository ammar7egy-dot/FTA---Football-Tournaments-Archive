from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel


class TopBar(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("topBar")
        self.setFixedHeight(64)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(0)

        title = QLabel("Football Tournaments Archive")
        title.setObjectName("appTitle")

        layout.addWidget(title)
        layout.addStretch()