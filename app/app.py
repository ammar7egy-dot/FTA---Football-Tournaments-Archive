import sys

from PySide6.QtCore import QTimer, Qt
from PySide6.QtGui import QColor, QFont, QPainter, QPixmap
from PySide6.QtWidgets import QApplication, QSplashScreen

from ui.main_window import MainWindow
from ui.styles.stylesheet import STYLESHEET


def create_splash_pixmap():
    width = 1280
    height = 800

    pixmap = QPixmap(width, height)
    pixmap.fill(QColor("#0F172A"))

    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)

    # =========================
    # Title
    # =========================

    title_font = QFont()
    title_font.setPointSize(36)
    title_font.setWeight(QFont.Weight.Bold)

    painter.setFont(title_font)
    painter.setPen(QColor("#F8FAFC"))

    painter.drawText(
        pixmap.rect().adjusted(40, 180, -40, -280),
        Qt.AlignmentFlag.AlignCenter,
        "Football Tournaments Archive",
    )

    # =========================
    # Subtitle
    # =========================

    subtitle_font = QFont()
    subtitle_font.setPointSize(16)

    painter.setFont(subtitle_font)
    painter.setPen(QColor("#94A3B8"))

    painter.drawText(
        pixmap.rect().adjusted(40, 290, -40, -230),
        Qt.AlignmentFlag.AlignCenter,
        "Preserving football history.",
    )

    # =========================
    # Version
    # =========================

    version_font = QFont()
    version_font.setPointSize(11)
    version_font.setWeight(QFont.Weight.DemiBold)

    painter.setFont(version_font)
    painter.setPen(QColor("#64748B"))

    painter.drawText(
        pixmap.rect().adjusted(40, 390, -40, -130),
        Qt.AlignmentFlag.AlignCenter,
        "FTA • v0.1.0",
    )

    painter.end()

    return pixmap


def run():
    app = QApplication(sys.argv)
    app.setStyleSheet(STYLESHEET)

    splash = QSplashScreen(
        create_splash_pixmap(),
        Qt.WindowType.FramelessWindowHint,
    )

    splash.show()
    app.processEvents()

    window = MainWindow()

    def show_main_window():
        splash.close()
        window.show()
        window.raise_()
        window.activateWindow()

    QTimer.singleShot(1800, show_main_window)

    sys.exit(app.exec())