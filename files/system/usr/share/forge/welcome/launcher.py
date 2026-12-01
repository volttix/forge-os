#!/usr/bin/python3
"""Native Qt Quick launcher for Forge Welcome."""

from pathlib import Path
import subprocess
import sys

from PySide6.QtCore import QObject, QUrl, Slot
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine


class ForgeBackend(QObject):
    """Small, unprivileged bridge between QML and desktop applications."""

    APP_IDS = {
        "steam": "com.valvesoftware.Steam",
        "heroic": "com.heroicgameslauncher.hgl",
        "lutris": "net.lutris.Lutris",
        "protonup": "net.davidotek.pupgui2",
        "obs": "com.obsproject.Studio",
        "kdenlive": "org.kde.kdenlive",
        "codium": "com.vscodium.codium",
        "libreoffice": "org.libreoffice.LibreOffice",
        "firefox": "org.mozilla.firefox",
    }

    def __init__(self):
        super().__init__()
        self.config_dir = Path.home() / ".config" / "forge"

    @Slot(str, result=bool)
    def isInstalled(self, app_id):
        if not app_id:
            return False
        return subprocess.run(
            ["flatpak", "info", app_id],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        ).returncode == 0

    @Slot(str, result=bool)
    def launchFlatpak(self, app_id):
        if not self.isInstalled(app_id):
            return False
        return subprocess.Popen(
            ["flatpak", "run", app_id],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        ) is not None

    @Slot(str, result=bool)
    def openApplication(self, command):
        allowed = {
            "systemsettings": ["systemsettings"],
            "discover": ["plasma-discover"],
            "dolphin": ["dolphin"],
            "konsole": ["konsole"],
        }
        args = allowed.get(command)
        if not args:
            return False
        try:
            subprocess.Popen(args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True
        except OSError:
            return False

    @Slot(result=str)
    def version(self):
        identity = Path("/usr/share/forge/identity.conf")
        if identity.exists():
            for line in identity.read_text(encoding="utf-8").splitlines():
                if line.startswith("VERSION="):
                    return line.partition("=")[2].strip().strip('"')
        return "0.1.0"

    @Slot(result=bool)
    def setupComplete(self):
        return (self.config_dir / "welcome-complete").exists()

    @Slot(result=bool)
    def completeSetup(self):
        try:
            self.config_dir.mkdir(parents=True, exist_ok=True)
            (self.config_dir / "welcome-complete").touch()
            return True
        except OSError:
            return False


def main():
    app = QGuiApplication(sys.argv)
    app.setApplicationName("Forge Welcome")
    app.setOrganizationName("Forge")

    engine = QQmlApplicationEngine()
    backend = ForgeBackend()
    engine.rootContext().setContextProperty("backend", backend)

    qml_path = Path("/usr/share/forge/welcome/main.qml")
    if not qml_path.is_file():
        print(f"Forge Welcome: QML interface not found: {qml_path}", file=sys.stderr)
        return 1

    engine.load(QUrl.fromLocalFile(str(qml_path)))
    if not engine.rootObjects():
        print("Forge Welcome: failed to load the QML interface", file=sys.stderr)
        return 1

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
