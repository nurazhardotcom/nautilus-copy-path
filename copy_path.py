"""Nautilus extension to copy file/folder paths to the Wayland clipboard."""

import subprocess
import gi

gi.require_version("Gdk", "4.0")
gi.require_version("Nautilus", "4.0")

from gi.repository import Gdk, GObject, Nautilus


class CopyPathExtension(GObject.GObject, Nautilus.MenuProvider):
    """Provides a 'Copy Path' context menu item in GNOME Files (Nautilus)."""

    def _copy_to_clipboard(self, text: str) -> None:
        """Copy text to the clipboard natively via Gdk, falling back to wl-copy."""
        display = Gdk.Display.get_default()
        if display is not None:
            value = GObject.Value(GObject.TYPE_STRING, text)
            provider = Gdk.ContentProvider.new_for_value(value)
            display.get_clipboard().set_content(provider)
            return

        proc = subprocess.Popen(
            ["wl-copy"],
            stdin=subprocess.PIPE,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        if proc.stdin is not None:
            proc.stdin.write(text.encode("utf-8"))
            proc.stdin.close()

    def _get_file_path(self, file_info: Nautilus.FileInfo) -> str | None:
        """Return the local filesystem path, or URI if non-local."""
        location = file_info.get_location()
        if location is None:
            return None
        return location.get_path() or location.get_uri()

    def _on_copy_paths(
        self, _menu: Nautilus.MenuItem, files: list[Nautilus.FileInfo]
    ) -> None:
        paths = [p for f in files if (p := self._get_file_path(f)) is not None]
        if paths:
            self._copy_to_clipboard("\n".join(paths))

    def get_file_items(
        self, files: list[Nautilus.FileInfo]
    ) -> list[Nautilus.MenuItem]:
        """Add 'Copy Path' / 'Copy Paths' to the selection context menu."""
        if not files:
            return []

        label = "Copy Paths" if len(files) > 1 else "Copy Path"
        item = Nautilus.MenuItem(
            name="CopyPathExtension::CopyFilePaths",
            label=label,
            tip="Copy the selected path(s) to the clipboard",
        )
        item.connect("activate", self._on_copy_paths, files)
        return [item]

    def get_background_items(
        self, current_folder: Nautilus.FileInfo
    ) -> list[Nautilus.MenuItem]:
        """Add 'Copy Path' to the current folder background context menu."""
        item = Nautilus.MenuItem(
            name="CopyPathExtension::CopyFolderPath",
            label="Copy Path",
            tip="Copy the current folder path to the clipboard",
        )
        item.connect("activate", self._on_copy_paths, [current_folder])
        return [item]
