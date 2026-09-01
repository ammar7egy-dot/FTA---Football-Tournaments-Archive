# ⚽ Football Tournaments Archive (FTA)

**Football Tournaments Archive (FTA)** is a desktop application designed to organize, preserve, and explore the history of football tournaments.

The project aims to provide a structured archive for tournaments, seasons, teams, matches, results, winners, countries, organizations, statistics, and historical football data.

---

## 🎯 Project Goals

* 🏆 Archive football tournaments
* 📅 Preserve tournament seasons
* ⚽ Organize teams and matches
* 🌍 Connect tournaments with countries and organizations
* 📊 Store statistics and records
* 🔎 Provide powerful archive search
* 🗂️ Maintain structured and reliable historical data
* 🌐 Support multilingual content in the future

---

## ✨ Planned Features

* 🏆 Tournament archive
* 📅 Season archive
* ⚽ Teams
* 🌍 Countries
* 🏛️ Football organizations
* 🏟️ Matches and results
* 📊 Statistics and records
* 🔎 Search system
* 🗃️ Data management
* 📚 Historical football information

---

## 🛠️ Technology

* **Python**
* **PySide6**
* **SQLite / Database System**
* **Git**
* **GitHub**

---

## 📌 Current Version

**v0.1.0 — UI Foundation**

The first version establishes the core application structure, user interface foundation, navigation system, and initial visual design.

### v0.1.0 Includes

* Application foundation
* Main Window
* Splash Screen
* Top Bar
* Sidebar navigation
* Active navigation states
* Home Page
* Statistics cards
* Quick Access buttons
* Placeholder pages
* Dark UI theme
* Basic navigation system
* Initial responsive window sizing

The archive database and actual football data will be developed in future versions.

---

## 🧩 Archive Structure

The planned data relationship is:

```text
Tournament
    ↓
Season
    ↓
Teams
    ↓
Matches
    ↓
Results
    ↓
Winners
    ↓
Countries
    ↓
Organizations
    ↓
Statistics
```

---

## 📁 Project Structure

```text
Football-Tournaments-Archive/
│
├── app/
│   ├── __init__.py
│   └── app.py
│
├── ui/
│   ├── __init__.py
│   ├── main_window.py
│   │
│   ├── components/
│   │   ├── __init__.py
│   │   ├── base_button.py
│   │   ├── quick_access_button.py
│   │   ├── quick_access_card.py
│   │   ├── sidebar.py
│   │   ├── stat_card.py
│   │   └── top_bar.py
│   │
│   ├── pages/
│   │   ├── __init__.py
│   │   ├── about_page.py
│   │   ├── countries_page.py
│   │   ├── home_page.py
│   │   ├── organizations_page.py
│   │   ├── placeholder_page.py
│   │   ├── search_page.py
│   │   ├── settings_page.py
│   │   ├── splash_page.py
│   │   └── tournaments_page.py
│   │
│   └── styles/
│       ├── __init__.py
│       ├── stylesheet.py
│       └── stylesheet2.py
│
├── assets/
│   ├── images/
│   ├── icons/
│   ├── fonts/
│   └── audio/
│
├── main.py
├── README.md
├── ROADMAP.md
├── requirements.txt
└── .gitignore
```

---

## 🚀 Development Status

| Component              | Status     |
| ---------------------- | ---------- |
| Project Structure      | ✅ Complete |
| Application Foundation | ✅ Complete |
| Splash Screen          | ✅ Complete |
| Main Window            | ✅ Complete |
| Top Bar                | ✅ Complete |
| Sidebar                | ✅ Complete |
| Navigation             | ✅ Complete |
| Home Page              | ✅ Complete |
| UI Styling             | ✅ Complete |
| Database               | ⏳ Planned  |
| Tournament Data        | ⏳ Planned  |
| Search System          | ⏳ Planned  |
| Statistics             | ⏳ Planned  |

---

## 📜 License

License information will be added in a future version.

---

**FTA — Preserving football history. ⚽**
