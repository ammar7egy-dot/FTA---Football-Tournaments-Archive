from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout


class QuickAccessCard(QFrame):
    def __init__(self, title="", description="", parent=None):
        super().__init__(parent)

        self.setObjectName("quickAccessCard")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(6)

        title_label = QLabel(title)
        title_label.setObjectName("quickAccessTitle")

        description_label = QLabel(description)
        description_label.setObjectName("quickAccessDescription")
        description_label.setWordWrap(True)

        layout.addWidget(title_label)
        layout.addWidget(description_label)