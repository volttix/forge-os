#!/usr/bin/python3
"""Native Qt Quick launcher and safe desktop bridge for Forge Welcome."""

from pathlib import Path
import shutil
import subprocess
import sys

from PySide6.QtCore import QObject, QUrl, Slot
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine


class ForgeBackend(QObject):
    """Unprivileged, allow-listed bridge between QML and desktop applications."""

    APP_IDS = {
        "com.valvesoftware.Steam",
        "com.heroicgameslauncher.hgl",
        "net.lutris.Lutris",
        "net.davidotek.pupgui2",
        "com.obsproject.Studio",
        "org.kde.kdenlive",
        "com.vscodium.codium",
        "org.libreoffice.LibreOffice",
        "org.mozilla.firefox",
    }
    COMMANDS = {
        "systemsettings": "systemsettings",
        "discover": "plasma-discover",
        "dolphin": "dolphin",
        "konsole": "konsole",
    }

    def __init__(self):
        super().__init__()
        self.config_dir = Path.home() / ".config" / "forge"
        self._installed_cache = {}

    @Slot(str, result=bool)
    def isInstalled(self, app_id):
        if app_id not in self.APP_IDS:
            return False
        if app_id not in self._installed_cache:
            try:
                result = subprocess.run(
                    ["flatpak", "info", app_id],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    check=False,
                    timeout=5,
                )
                self._installed_cache[app_id] = result.returncode == 0
            except (OSError, subprocess.TimeoutExpired):
                self._installed_cache[app_id] = False
        return self._installed_cache[app_id]

    @Slot(str, result=bool)
    def launchFlatpak(self, app_id):
        if app_id not in self.APP_IDS or not self.isInstalled(app_id):
            return False
        try:
            subprocess.Popen(
                ["flatpak", "run", app_id],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
            return True
        except OSError:
            self._installed_cache[app_id] = False
            return False

    @Slot(str, result=bool)
    def openApplication(self, command):
        executable = self.COMMANDS.get(command)
        if not executable or not shutil.which(executable):
            return False
        try:
            subprocess.Popen(
                [executable],
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,
            )
            return True
        except OSError:
            return False

    @Slot(result=str)
    def version(self):
        identity = Path("/usr/share/forge/identity.conf")
        try:
            for line in identity.read_text(encoding="utf-8").splitlines():
                if line.startswith("VERSION="):
                    return line.partition("=")[2].strip().strip('"')
        except OSError:
            pass
        return "0.1.0"

    @Slot(result=bool)
    def setupComplete(self):
        return (self.config_dir / "welcome-complete").is_file()

    @Slot(result=bool)
    def completeSetup(self):
        try:
            self.config_dir.mkdir(parents=True, exist_ok=True)
            marker = self.config_dir / "welcome-complete"
            marker.write_text("completed\n", encoding="utf-8")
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
