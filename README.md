# nautilus-copy-path

One-click **Copy Path** context menu extension for GNOME Files (Nautilus) on Wayland (RHEL 10 / Fedora / GNOME 43+), without pulling in KDE/Qt dependencies.

## Features

- **File/Folder selection:** Adds **Copy Path** (or **Copy Paths** when multiple items are selected, newline-separated) to the right-click menu.
- **Folder background:** Adds **Copy Path** to copy the current directory's path.
- **Zero-lag in-process clipboard:** Uses GTK 4's native `Gdk.ContentProvider` (`Gdk.Display.get_default().get_clipboard().set_content(...)`) directly in-process—avoiding `wl-copy` subprocess/fork delays—with `wl-copy` as a fallback if no display is present.

## Requirements

- `nautilus-python` (4.0+)
- `wl-clipboard` (optional fallback)

On RHEL 10 / Fedora:
```bash
sudo dnf install nautilus-python wl-clipboard
```

## Installation

```bash
./install.sh
```

Or manually:
```bash
mkdir -p ~/.local/share/nautilus-python/extensions
cp copy_path.py ~/.local/share/nautilus-python/extensions/
nautilus -q
```
