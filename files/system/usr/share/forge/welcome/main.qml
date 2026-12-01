import QtQuick
import QtQuick.Controls as Controls
import QtQuick.Layouts
import org.kde.kirigami as Kirigami

Kirigami.ApplicationWindow {
    id: window
    width: 1120
    height: 760
    minimumWidth: 820
    minimumHeight: 620
    visible: true
    title: "Forge Welcome"
    pageStack.initialPage: overviewPage

    property color forgeBackground: "#101317"
    property color forgeSurface: "#1B2027"
    property color forgeElevated: "#242B34"
    property color forgeBorder: "#343D48"
    property color forgeText: "#F1F3F5"
    property color forgeMuted: "#A3ADB9"
    property color forgeAccent: "#91A9C2"

    globalDrawer: Kirigami.GlobalDrawer {
        title: "Forge OS"
        titleIcon: "forge-os"
        modal: true
        actions: [
            Kirigami.Action {
                text: "Overview"
                icon.name: "go-home"
                onTriggered: pageStack.replace(overviewPage)
            },
            Kirigami.Action {
                text: "Appearance"
                icon.name: "preferences-desktop-theme"
                onTriggered: pageStack.replace(appearancePage)
            },
            Kirigami.Action {
                text: "Gaming"
                icon.name: "applications-games"
                onTriggered: pageStack.replace(gamingPage)
            },
            Kirigami.Action {
                text: "Applications"
                icon.name: "applications-all"
                onTriggered: pageStack.replace(applicationsPage)
            },
            Kirigami.Action {
                text: "System"
                icon.name: "computer"
                onTriggered: pageStack.replace(systemPage)
            }
        ]
    }

    Component {
        id: overviewPage
        Kirigami.ScrollablePage {
            title: "Overview"
            ColumnLayout {
                width: parent.width
                spacing: Kirigami.Units.largeSpacing

                Kirigami.Heading {
                    text: "Welcome to Forge."
                    level: 1
                    Layout.fillWidth: true
                }
                Controls.Label {
                    text: "A gaming-focused Linux desktop, built for play, creation and everyday work."
                    color: forgeMuted
                    wrapMode: Text.WordWrap
                    Layout.fillWidth: true
                }

                Rectangle {
                    Layout.fillWidth: true
                    Layout.preferredHeight: 190
                    radius: 16
                    color: forgeSurface
                    border.color: forgeBorder
                    ColumnLayout {
                        anchors.fill: parent
                        anchors.margins: 24
                        spacing: 10
                        Kirigami.Heading { text: "This is your Forge."; level: 2 }
                        Controls.Label {
                            text: "Forge OS " + backend.version()
                            color: forgeAccent
                        }
                        Controls.Label {
                            text: "Your desktop is ready for gaming, development, content creation and everyday productivity."
                            color: forgeMuted
                            wrapMode: Text.WordWrap
                            Layout.fillWidth: true
                        }
                    }
                }

                Kirigami.Heading { text: "Get started"; level: 2 }
                GridLayout {
                    Layout.fillWidth: true
                    columns: width > 760 ? 3 : 1
                    rowSpacing: 12
                    columnSpacing: 12
                    Repeater {
                        model: [
                            {label: "Personalise your desktop", detail: "Choose your Forge appearance", page: 1, icon: "preferences-desktop-theme"},
                            {label: "Set up your games", detail: "Open your gaming tools", page: 2, icon: "applications-games"},
                            {label: "Explore applications", detail: "Find the apps included with Forge", page: 3, icon: "applications-all"}
                        ]
                        delegate: Rectangle {
                            Layout.fillWidth: true
                            Layout.preferredHeight: 116
                            radius: 12
                            color: forgeSurface
                            border.color: forgeBorder
                            ColumnLayout {
                                anchors.fill: parent
                                anchors.margins: 14
                                Controls.Label { text: modelData.label; font.bold: true; color: forgeText; wrapMode: Text.WordWrap }
                                Controls.Label { text: modelData.detail; color: forgeMuted; wrapMode: Text.WordWrap; Layout.fillWidth: true }
                                Controls.Button {
                                    text: "Open"
                                    onClicked: {
                                        if (modelData.page === 1) pageStack.push(appearancePage)
                                        else if (modelData.page === 2) pageStack.push(gamingPage)
                                        else pageStack.push(applicationsPage)
                                    }
                                }
                            }
                        }
                    }
                }

                Controls.Button {
                    text: backend.setupComplete() ? "Setup completed" : "Finish setup"
                    enabled: !backend.setupComplete()
                    highlighted: true
                    onClicked: {
                        if (backend.completeSetup())
                            finishDialog.open()
                    }
                }
            }
        }
    }

    Component {
        id: appearancePage
        Kirigami.ScrollablePage {
            title: "Appearance"
            ColumnLayout {
                width: parent.width
                spacing: Kirigami.Units.largeSpacing
                Kirigami.Heading { text: "Make Forge yours"; level: 1 }
                Controls.Label {
                    text: "Forge Dark, the Forge icon theme, cursor and wallpapers are configured as the desktop defaults."
                    color: forgeMuted
                    wrapMode: Text.WordWrap
                    Layout.fillWidth: true
                }
                Repeater {
                    model: [
                        {name: "Forge Dark theme", detail: "Charcoal surfaces with the Forge blue-grey accent."},
                        {name: "Forge icon theme", detail: "Consistent application and system icons."},
                        {name: "Forge cursor", detail: "The matching Forge pointer theme."},
                        {name: "Forge wallpapers", detail: "Choose from the included Forge desktop wallpapers in System Settings."}
                    ]
                    delegate: Rectangle {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 76
                        radius: 10
                        color: forgeSurface
                        border.color: forgeBorder
                        Column {
                            anchors.fill: parent
                            anchors.margins: 14
                            spacing: 4
                            Controls.Label { text: modelData.name; font.bold: true; color: forgeText }
                            Controls.Label { text: modelData.detail; color: forgeMuted; wrapMode: Text.WordWrap }
                        }
                    }
                }
                Controls.Button {
                    text: "Open Forge Settings"
                    onClicked: backend.openApplication("systemsettings")
                }
            }
        }
    }

    Component {
        id: gamingPage
        Kirigami.ScrollablePage {
            title: "Gaming"
            ColumnLayout {
                width: parent.width
                spacing: Kirigami.Units.largeSpacing
                Kirigami.Heading { text: "Your games, in one place."; level: 1 }
                Controls.Label {
                    text: "Launch your installed gaming platforms. Additional compatibility tools can be managed from ProtonUp-Qt."
                    color: forgeMuted
                    wrapMode: Text.WordWrap
                    Layout.fillWidth: true
                }
                Repeater {
                    model: [
                        {name: "Steam", id: "com.valvesoftware.Steam"},
                        {name: "Heroic Games Launcher", id: "com.heroicgameslauncher.hgl"},
                        {name: "Lutris", id: "net.lutris.Lutris"},
                        {name: "ProtonUp-Qt", id: "net.davidotek.pupgui2"}
                    ]
                    delegate: Rectangle {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 78
                        radius: 10
                        color: forgeSurface
                        border.color: forgeBorder
                        RowLayout {
                            anchors.fill: parent
                            anchors.margins: 14
                            ColumnLayout {
                                Layout.fillWidth: true
                                Controls.Label { text: modelData.name; font.bold: true; color: forgeText }
                                Controls.Label {
                                    text: backend.isInstalled(modelData.id) ? "Installed" : "Not installed"
                                    color: forgeMuted
                                }
                            }
                            Controls.Button {
                                text: "Launch"
                                enabled: backend.isInstalled(modelData.id)
                                onClicked: backend.launchFlatpak(modelData.id)
                            }
                        }
                    }
                }
            }
        }
    }

    Component {
        id: applicationsPage
        Kirigami.ScrollablePage {
            title: "Applications"
            ColumnLayout {
                width: parent.width
                spacing: Kirigami.Units.largeSpacing
                Kirigami.Heading { text: "Ready for more than gaming."; level: 1 }
                Controls.Label {
                    text: "Your Forge installation includes tools for creating, developing and getting things done."
                    color: forgeMuted
                    wrapMode: Text.WordWrap
                    Layout.fillWidth: true
                }
                Repeater {
                    model: [
                        {name: "OBS Studio", id: "com.obsproject.Studio"},
                        {name: "Kdenlive", id: "org.kde.kdenlive"},
                        {name: "VSCodium", id: "com.vscodium.codium"},
                        {name: "LibreOffice", id: "org.libreoffice.LibreOffice"},
                        {name: "Firefox", id: "org.mozilla.firefox"}
                    ]
                    delegate: Rectangle {
                        Layout.fillWidth: true
                        Layout.preferredHeight: 72
                        radius: 10
                        color: forgeSurface
                        border.color: forgeBorder
                        RowLayout {
                            anchors.fill: parent
                            anchors.margins: 14
                            Controls.Label { text: modelData.name; color: forgeText; Layout.fillWidth: true }
                            Controls.Button {
                                text: "Launch"
                                enabled: backend.isInstalled(modelData.id)
                                onClicked: backend.launchFlatpak(modelData.id)
                            }
                        }
                    }
                }
            }
        }
    }

    Component {
        id: systemPage
        Kirigami.ScrollablePage {
            title: "System"
            ColumnLayout {
                width: parent.width
                spacing: Kirigami.Units.largeSpacing
                Kirigami.Heading { text: "Forge system"; level: 1 }
                Controls.Label { text: "Forge OS " + backend.version(); color: forgeAccent }
                Controls.Label {
                    text: "Forge is built on Fedora Atomic KDE. System updates and recovery are managed through the underlying image-based system."
                    color: forgeMuted
                    wrapMode: Text.WordWrap
                    Layout.fillWidth: true
                }
                Controls.Button { text: "Open System Settings"; onClicked: backend.openApplication("systemsettings") }
                Controls.Button { text: "Open Software"; onClicked: backend.openApplication("discover") }
                Controls.Button { text: "Open Files"; onClicked: backend.openApplication("dolphin") }
                Controls.Button { text: "Open Terminal"; onClicked: backend.openApplication("konsole") }
            }
        }
    }

    Controls.Dialog {
        id: finishDialog
        title: "Forge is ready"
        modal: true
        standardButtons: Controls.Dialog.Ok
        onAccepted: close()
        contentItem: Controls.Label {
            text: "Your initial setup is complete. You can reopen Forge Welcome any time from the application menu."
            wrapMode: Text.WordWrap
        }
    }
}
