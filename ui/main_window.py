from PySide6.QtWidgets import (
    QHBoxLayout,
    QMainWindow,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from ui.components.sidebar import Sidebar
from ui.components.top_bar import TopBar

from ui.pages.about_page import AboutPage
from ui.pages.countries_page import CountriesPage
from ui.pages.home_page import HomePage
from ui.pages.organizations_page import OrganizationsPage
from ui.pages.search_page import SearchPage
from ui.pages.settings_page import SettingsPage
from ui.pages.tournaments_page import TournamentsPage


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Football Tournaments Archive")
        self.resize(1280, 800)
        self.setMinimumSize(1100, 700)

        self.setup_ui()
        self.setup_navigation()

        self.navigate_to(
            self.home_page,
            self.sidebar.home_button,
        )

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        self.top_bar = TopBar()
        main_layout.addWidget(self.top_bar)

        content_layout = QHBoxLayout()
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        self.sidebar = Sidebar()
        content_layout.addWidget(self.sidebar)

        self.pages = QStackedWidget()
        self.pages.setObjectName("pages")

        self.home_page = HomePage()
        self.tournaments_page = TournamentsPage()
        self.countries_page = CountriesPage()
        self.organizations_page = OrganizationsPage()
        self.search_page = SearchPage()
        self.settings_page = SettingsPage()
        self.about_page = AboutPage()

        for page in (
            self.home_page,
            self.tournaments_page,
            self.countries_page,
            self.organizations_page,
            self.search_page,
            self.settings_page,
            self.about_page,
        ):
            self.pages.addWidget(page)

        content_layout.addWidget(self.pages, 1)
        main_layout.addLayout(content_layout)

    def setup_navigation(self):
        navigation = {
            self.sidebar.home_button: self.home_page,
            self.sidebar.tournaments_button: self.tournaments_page,
            self.sidebar.countries_button: self.countries_page,
            self.sidebar.organizations_button: self.organizations_page,
            self.sidebar.search_button: self.search_page,
            self.sidebar.settings_button: self.settings_page,
            self.sidebar.about_button: self.about_page,
        }

        self.navigation_buttons = list(navigation)

        for button, page in navigation.items():
            button.clicked.connect(
                lambda checked=False, p=page, b=button:
                self.navigate_to(p, b)
            )

    def navigate_to(self, page, button):
        self.pages.setCurrentWidget(page)

        for item in self.navigation_buttons:
            item.set_active(item is button)