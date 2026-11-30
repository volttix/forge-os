#!/usr/bin/python3

import sys
import os
import shutil
import subprocess
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QFrame, QLabel,
    QPushButton, QVBoxLayout, QHBoxLayout, QStackedWidget,
    QMessageBox, QSizePolicy
)

APP_NAME = "Forge Welcome"
CONFIG_DIR = Path.home() / ".config" / "forge"
COMPLETION_FILE = CONFIG_DIR / "welcome-complete"

APPS = {
    "Steam": "com.valvesoftware.Steam",
    "Heroic Games Launcher": "com.heroicgameslauncher.hgl",
    "Lutris": "net.lutris.Lutris",
    "OBS Studio": "com.obsproject.Studio",
    "VSCodium": "com.vscodium.codium",
    "LibreOffice": "org.libreoffice.LibreOffice",
    "Kdenlive": "org.kde.kdenlive",
    "Firefox": "org.mozilla.firefox",
}

STYLE = """
QWidget {
    background: #101317;
    color: #F1F3F5;
    font-family: "Noto Sans";
    font-size: 13px;
}
QFrame#Sidebar {
    background: #171C22;
    border-right: 1px solid #343D48;
}
QFrame#Card {
    background: #1B2027;
    border: 1px solid #343D48;
    border-radius: 12px;
}
QLabel#Brand {
    color: #F1F3F5;
    font-size: 22px;
    font-weight: 800;
}
QLabel#Muted {
    color: #A3ADB9;
}
QLabel#Heading {
    font-size: 29px;
    font-weight: 750;
}
QLabel#Subheading {
    color: #A3ADB9;
    font-size: 14px;
}
QPushButton {
    background: #242B34;
    border: 1px solid #343D48;
    border-radius: 8px;
    padding: 10px 14px;
    text-align: left;
}
QPushButton:hover {
    background: #303A46;
    border-color: #91A9C2;
}
QPushButton:pressed {
    background: #394654;
}
QPushButton#Nav {
    background: transparent;
    border: none;
    color: #A3ADB9;
    padding: 12px;
}
QPushButton#Nav:hover, QPushButton#Nav[selected="true"] {
    background: #242B34;
    color: #F1F3F5;
    border-radius: 8px;
}
QPushButton#Primary {
    background: #91A9C2;
    color: #101317;
    font-weight: 700;
    border: none;
}
QPushButton#Primary:hover {
    background: #B0C3D6;
}
QPushButton#Small {
    padding: 7px 12px;
}
"""

def launch_flatpak(app_id):
    if not shutil.which("flatpak"):
        QMessageBox.warning(None, "Flatpak unavailable",
                            "Flatpak could not be found on this system.")
        return

    subprocess.Popen(
        ["flatpak", "run", app_id],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

def launch_command(command):
    if not shutil.which(command):
        QMessageBox.information(
            None, "Not available",
            f"{command} is not currently installed."
        )
        return
    subprocess.Popen([command])

class WelcomeWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(APP_NAME)
        self.resize(1080, 720)
        self.setMinimumSize(850, 600)

        self.pages = QStackedWidget()
        self.nav_buttons = []

        root = QWidget()
        root_layout = QHBoxLayout(root)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(225)
        side_layout = QVBoxLayout(sidebar)
        side_layout.setContentsMargins(18, 28, 18, 22)
        side_layout.setSpacing(10)

        brand = QLabel("FORGE")
        brand.setObjectName("Brand")
        side_layout.addWidget(brand)

        tagline = QLabel("YOUR SYSTEM. YOUR WAY.")
        tagline.setObjectName("Muted")
        tagline.setStyleSheet("font-size: 9px; letter-spacing: 2px;")
        side_layout.addWidget(tagline)
        side_layout.addSpacing(32)

        for index, name in enumerate(
            ["Overview", "Gaming", "Productivity", "System"]
        ):
            button = QPushButton(name)
            button.setObjectName("Nav")
            button.setCursor(Qt.PointingHandCursor)
            button.clicked.connect(
                lambda checked=False, i=index: self.navigate(i)
            )
            side_layout.addWidget(button)
            self.nav_buttons.append(button)

        side_layout.addStretch()

        version = QLabel("FORGE OS  ·  0.1.0")
        version.setObjectName("Muted")
        version.setStyleSheet("font-size: 10px;")
        side_layout.addWidget(version)

        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(38, 30, 38, 26)
        content_layout.addWidget(self.pages)

        root_layout.addWidget(sidebar)
        root_layout.addWidget(content, 1)
        self.setCentralWidget(root)

        self.pages.addWidget(self.create_overview())
        self.pages.addWidget(self.create_gaming())
        self.pages.addWidget(self.create_productivity())
        self.pages.addWidget(self.create_system())

        self.navigate(0)

    def card(self, title, description, buttons=None):
        frame = QFrame()
        frame.setObjectName("Card")
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(9)

        heading = QLabel(title)
        heading.setStyleSheet("font-size: 16px; font-weight: 700;")
        layout.addWidget(heading)

        text = QLabel(description)
        text.setObjectName("Muted")
        text.setWordWrap(True)
        layout.addWidget(text)

        if buttons:
            row = QHBoxLayout()
            row.setSpacing(8)
            for button in buttons:
                row.addWidget(button)
            row.addStretch()
            layout.addLayout(row)

        return frame

    def make_button(self, text, callback, primary=False):
        button = QPushButton(text)
        button.setCursor(Qt.PointingHandCursor)
        button.setObjectName("Primary" if primary else "Small")
        button.clicked.connect(callback)
        return button

    def page_layout(self, heading, subtitle):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(18)

        title = QLabel(heading)
        title.setObjectName("Heading")
        layout.addWidget(title)

        sub = QLabel(subtitle)
        sub.setObjectName("Subheading")
        sub.setWordWrap(True)
        layout.addWidget(sub)
        layout.addSpacing(8)
        return page, layout

    def create_overview(self):
        page, layout = self.page_layout(
            "Welcome to Forge.",
            "A gaming-first desktop, built for everything you do."
        )

        hero = QFrame()
        hero.setObjectName("Card")
        hero_layout = QVBoxLayout(hero)
        hero_layout.setContentsMargins(26, 25, 26, 25)
        hero_layout.setSpacing(12)

        label = QLabel("BUILT FOR PLAY. READY FOR WORK.")
        label.setObjectName("Muted")
        label.setStyleSheet("letter-spacing: 2px; font-size: 10px;")
        hero_layout.addWidget(label)

        title = QLabel("This is your Forge.")
        title.setStyleSheet("font-size: 30px; font-weight: 800;")
        hero_layout.addWidget(title)

        description = QLabel(
            "Your system is ready for gaming, development, "
            "content creation and everyday productivity."
        )
        description.setObjectName("Muted")
        description.setWordWrap(True)
        hero_layout.addWidget(description)

        finish = self.make_button(
            "Finish setup  →", self.finish_setup, primary=True
        )
        finish.setMaximumWidth(180)
        hero_layout.addWidget(finish)
        layout.addWidget(hero)

        layout.addWidget(self.card(
            "🎮  Gaming",
            "Your gaming hub: Steam, Heroic, Lutris and performance tools.",
            [self.make_button(
                "Explore gaming", lambda: self.navigate(1)
            )]
        ))

        layout.addWidget(self.card(
            "🛠  Productivity",
            "Tools for coding, documents, streaming and video editing.",
            [self.make_button(
                "Explore apps", lambda: self.navigate(2)
            )]
        ))

        layout.addStretch()
        return page

    def create_app_page(self, heading, subtitle, app_names):
        page, layout = self.page_layout(heading, subtitle)

        for name in app_names:
            app_id = APPS[name]
            button = self.make_button(
                f"Open  →",
                lambda checked=False, aid=app_id: launch_flatpak(aid)
            )
            layout.addWidget(self.card(
                name,
                "Launch this application from Forge Welcome.",
                [button]
            ))

        layout.addStretch()
        return page

    def create_gaming(self):
        return self.create_app_page(
            "Gaming",
            "Your games and gaming applications, all in one place.",
            ["Steam", "Heroic Games Launcher", "Lutris"]
        )

    def create_productivity(self):
        return self.create_app_page(
            "Productivity",
            "Create, code, stream and get things done.",
            ["VSCodium", "LibreOffice", "OBS Studio", "Kdenlive", "Firefox"]
        )

    def create_system(self):
        page, layout = self.page_layout(
            "System",
            "Manage your desktop and performance."
        )

        layout.addWidget(self.card(
            "Performance profiles",
            "Switch between the power profiles supported by your hardware.",
            [
                self.make_button(
                    "Power saver",
                    lambda: self.set_profile("power-saver")
                ),
                self.make_button(
                    "Balanced",
                    lambda: self.set_profile("balanced")
                ),
                self.make_button(
                    "Performance",
                    lambda: self.set_profile("performance")
                )
            ]
        ))

        layout.addWidget(self.card(
            "System settings",
            "Configure your KDE Plasma desktop.",
            [self.make_button(
                "Open settings", lambda: launch_command("systemsettings")
            )]
        ))

        layout.addWidget(self.card(
            "Software updates",
            "Open Discover to manage applications and updates.",
            [self.make_button(
                "Open Discover",
                lambda: launch_command("plasma-discover")
            )]
        ))

        layout.addStretch()
        return page

    def set_profile(self, profile):
        if not shutil.which("powerprofilesctl"):
            QMessageBox.information(
                self, "Unavailable",
                "Power Profiles Daemon is not available on this system."
            )
            return

        result = subprocess.run(
            ["powerprofilesctl", "set", profile],
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            QMessageBox.information(
                self, "Profile changed",
                f"Power profile set to {profile.replace('-', ' ').title()}."
            )
        else:
            QMessageBox.warning(
                self, "Could not change profile",
                result.stderr.strip() or "The profile change failed."
            )

    def navigate(self, index):
        self.pages.setCurrentIndex(index)
        for i, button in enumerate(self.nav_buttons):
            button.setProperty("selected", i == index)
            button.style().unpolish(button)
            button.style().polish(button)

    def finish_setup(self):
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        COMPLETION_FILE.write_text("completed\n")
        QMessageBox.information(
            self, "You're all set!",
            "Forge Welcome setup is complete. "
            "You can reopen Forge Welcome from your application menu."
        )
        self.close()

def main():
    if "--first-run" in sys.argv and COMPLETION_FILE.exists():
        return

    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setStyleSheet(STYLE)

    window = WelcomeWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
