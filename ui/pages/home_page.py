from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout

from ui.components.quick_access_button import QuickAccessButton
from ui.components.stat_card import StatCard


class HomePage(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setObjectName("homePage")

        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 36, 40, 36)
        layout.setSpacing(20)

        # =========================
        # Welcome
        # =========================

        title = QLabel("Welcome to Football Tournaments Archive")
        title.setObjectName("homeTitle")

        subtitle = QLabel(
            "Explore, organize, and preserve football tournament history."
        )
        subtitle.setObjectName("homeSubtitle")

        layout.addWidget(title)
        layout.addWidget(subtitle)

        # =========================
        # Statistics
        # =========================

        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(16)

        tournaments_card = StatCard("Tournaments", "0")
        seasons_card = StatCard("Seasons", "0")
        teams_card = StatCard("Teams", "0")
        matches_card = StatCard("Matches", "0")

        stats_layout.addWidget(tournaments_card)
        stats_layout.addWidget(seasons_card)
        stats_layout.addWidget(teams_card)
        stats_layout.addWidget(matches_card)

        layout.addLayout(stats_layout)

        # =========================
        # Quick Access
        # =========================

        quick_access_title = QLabel("Quick Access")
        quick_access_title.setObjectName("sectionTitle")

        layout.addWidget(quick_access_title)

        quick_access_layout = QHBoxLayout()
        quick_access_layout.setSpacing(16)

        tournaments_access = QuickAccessButton(
            "Browse Tournaments",
            "Explore football tournaments and their historical seasons."
        )

        countries_access = QuickAccessButton(
            "Explore Countries",
            "Discover tournaments and football history by country."
        )

        search_access = QuickAccessButton(
            "Search Archive",
            "Quickly find tournaments, teams, matches, and records."
        )

        quick_access_layout.addWidget(tournaments_access)
        quick_access_layout.addWidget(countries_access)
        quick_access_layout.addWidget(search_access)

        layout.addLayout(quick_access_layout)

        layout.addStretch()