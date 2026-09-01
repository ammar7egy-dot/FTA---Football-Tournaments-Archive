from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel

from ui.components.base_button import BaseButton


class Sidebar(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("sidebar")
        self.setFixedWidth(240)

        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 20, 16, 20)
        layout.setSpacing(8)

        title = QLabel("Navigation")
        title.setObjectName("sidebarTitle")

        layout.addWidget(title)

        self.home_button = BaseButton("Home")
        self.tournaments_button = BaseButton("Tournaments")
        self.countries_button = BaseButton("Countries")
        self.organizations_button = BaseButton("Organizations")
        self.search_button = BaseButton("Search")
        self.settings_button = BaseButton("Settings")
        self.about_button = BaseButton("About")

        layout.addWidget(self.home_button)
        layout.addWidget(self.tournaments_button)
        layout.addWidget(self.countries_button)
        layout.addWidget(self.organizations_button)
        layout.addWidget(self.search_button)

        separator = QFrame()
        separator.setObjectName("sidebarSeparator")
        separator.setFrameShape(QFrame.HLine)
        separator.setFixedHeight(1)

        layout.addWidget(separator)
        layout.addStretch()

        layout.addWidget(self.settings_button)
        layout.addWidget(self.about_button)