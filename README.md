# Forge OS

<p align="left">
  <img src="https://github.com/volttix/forge-os/blob/main/files/system/usr/share/icons/hicolor/scalable/apps/forge-os.svg" alt="Forge OS mark" width="76">
</p>

**A gaming-focused, immutable Linux desktop built on Fedora Atomic KDE.**

Forge OS combines a KDE Plasma desktop with a curated gaming stack, creator tools and a restrained dark visual identity. The project uses BlueBuild to compose and publish bootable OCI-based system images.

## Project status

Forge OS is under active development. Images and installer media are experimental until a release is explicitly marked stable. Hardware compatibility, installation and recovery must be validated before production use.

## Current direction

- **Base:** Fedora Atomic KDE (Kinoite)
- **Desktop:** KDE Plasma
- **Image tooling:** BlueBuild
- **Application delivery:** Flatpak
- **Gaming:** Steam, Heroic, Lutris, ProtonUp-Qt, Gamescope, MangoHud and GameMode
- **Creator tools:** OBS Studio and Kdenlive
- **Development:** VSCodium
- **Identity:** Forge Dark, blue-grey accent and a geometric Forge mark

## Repository layout

```text
.
├── .github/workflows/   # Automated image builds
├── files/system/        # Files installed into the OS image
├── modules/             # Custom BlueBuild modules
├── recipes/             # BlueBuild image recipes
├── cosign.pub           # Public image-signing key
└── README.md
```

## Building

The recommended build path is the repository's GitHub Actions workflow.

1. Fork or clone this repository.
2. Configure the repository secret `SIGNING_SECRET` with the private Cosign key corresponding to `cosign.pub`.
3. Open **Actions → bluebuild** and run the workflow, or push a change to trigger the configured build.
4. Review the workflow logs and published package/image output before using an image.

The private signing key must never be committed to Git. Only the public key belongs in this repository.

### Local development

Use a Linux environment with Podman or Docker and the BlueBuild CLI installed. Build against the recipe in `recipes/recipe.yml`, following the current [BlueBuild documentation](https://blue-build.org/). Do not assume a successful container build proves the image boots on every GPU or machine.

## Forge Welcome

Forge Welcome is a PySide6 Qt Quick application using KDE Kirigami. It provides:

- An overview of the Forge desktop
- Appearance guidance
- Shortcuts to gaming platforms and creator applications
- Links to KDE system tools
- A per-user first-run completion marker

The application runs as the logged-in user and does not request administrator privileges. Application launch actions are allow-listed in its Python backend.

## Desktop identity

The base palette is defined in `files/system/usr/share/forge/identity.conf` and the KDE colour scheme is in `files/system/usr/share/color-schemes/ForgeDark.colors`.

| Token | Value |
|---|---|
| Background | `#101317` |
| Surface | `#1B2027` |
| Accent | `#91A9C2` |
| Primary text | `#F1F3F5` |
| Secondary text | `#A3ADB9` |
| Branding font | Roboto |
| System font | Noto Sans |
| Monospace font | Noto Sans Mono |

## Updating and rollback

Forge OS is based on an image-based Fedora Atomic system. System updates should be delivered as new signed images through the configured image-update mechanism. Keep a known-good deployment available and use the bootloader's previous deployment/rollback functionality if an update causes problems.

Application updates delivered through Flatpak are managed separately from the base operating-system image.

## Security

- Never publish `cosign.key`, tokens, passwords or other credentials.
- Verify image signatures using the project's public key before deploying images.
- Review workflow changes and third-party build actions.
- Treat experimental images as disposable until backups and rollback have been verified.

## Contributing

1. Create a focused feature branch.
2. Keep changes reproducible and document new system packages.
3. Run formatting and static checks relevant to the files changed.
4. Open a pull request describing the user-visible change and its validation status.

## License

See [LICENSE](LICENSE) for the project's license terms.
