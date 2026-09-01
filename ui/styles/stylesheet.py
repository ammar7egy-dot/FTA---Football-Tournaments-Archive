from ui.styles.stylesheet2 import STYLESHEET_2


STYLESHEET = """
/* =========================
   Main Window
   ========================= */

QMainWindow {
    background-color: #0F172A;
}


/* =========================
   Top Bar
   ========================= */

QFrame#topBar {
    background-color: #1E293B;
    border-bottom: 1px solid #334155;
}

QLabel#appTitle {
    color: #F8FAFC;
    font-size: 20px;
    font-weight: 600;
}


/* =========================
   Sidebar
   ========================= */

QFrame#sidebar {
    background-color: #111827;
    border-right: 1px solid #1E293B;
}

QLabel#sidebarTitle {
    color: #64748B;
    font-size: 12px;
    font-weight: 700;
    padding-left: 4px;
}


/* =========================
   Sidebar Buttons
   ========================= */

QPushButton#baseButton {
    background-color: transparent;
    color: #94A3B8;
    border: 1px solid transparent;
    border-radius: 8px;
    padding: 10px 14px;
    text-align: left;
    font-size: 14px;
    font-weight: 500;
}

QPushButton#baseButton:hover {
    background-color: #1E293B;
    color: #F8FAFC;
    border: 1px solid #273449;
}

QPushButton#baseButton:pressed {
    background-color: #334155;
}

QPushButton#baseButton[active="true"] {
    background-color: #273449;
    color: #F8FAFC;
    border: 1px solid #334155;
    font-weight: 600;
}


/* =========================
   Sidebar Separator
   ========================= */

QFrame#sidebarSeparator {
    background-color: #1E293B;
    border: none;
}


/* =========================
   Content Area
   ========================= */

QFrame#contentArea {
    background-color: #0F172A;
}


/* =========================
   Home Page
   ========================= */

QFrame#homePage {
    background-color: #0F172A;
}

QLabel#homeTitle {
    color: #F8FAFC;
    font-size: 28px;
    font-weight: 700;
}

QLabel#homeSubtitle {
    color: #94A3B8;
    font-size: 15px;
}


/* =========================
   Statistics Cards
   ========================= */

QFrame#statCard {
    background-color: #1E293B;
    border: 1px solid #334155;
    border-radius: 12px;
}

QLabel#statValue {
    color: #F8FAFC;
    font-size: 26px;
    font-weight: 700;
}

QLabel#statTitle {
    color: #94A3B8;
    font-size: 13px;
}
""" + STYLESHEET_2