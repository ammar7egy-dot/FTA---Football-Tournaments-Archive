from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout


class PlaceholderPage(QFrame):
    def __init__(self, title="", parent=None):
        super().__init__(parent)

        self.setObjectName("placeholderPage")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 36, 40, 36)

        title_label = QLabel(title)
        title_label.setObjectName("pageTitle")

        layout.addWidget(title_label)
        layout.addStretch()