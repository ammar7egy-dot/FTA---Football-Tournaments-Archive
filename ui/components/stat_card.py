from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout


class StatCard(QFrame):
    def __init__(self, title="", value="0", parent=None):
        super().__init__(parent)

        self.setObjectName("statCard")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(6)

        value_label = QLabel(value)
        value_label.setObjectName("statValue")

        title_label = QLabel(title)
        title_label.setObjectName("statTitle")

        layout.addWidget(value_label)
        layout.addWidget(title_label)