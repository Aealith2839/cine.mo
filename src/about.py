# about.py
#
# Copyright 2026 Eric B.
#
# SPDX-License-Identifier: GPL-3.0-or-later

from gettext import gettext as _

from gi.repository import Adw, Gtk

APP_NAME = "cine.mo"
AUTHOR = "Eric B."
APP_ICON = "local.ericb.CineMo"
WINDOW_SIZE = 370

# Set this once the fork is on GitHub, e.g. "https://github.com/<user>/cine.mo".
# While empty, the two rows pointing to it are greyed out.
FORK_URL = ""
UPSTREAM_URL = "https://github.com/diegopvlk/Cine"
LICENSE_URL = "https://www.gnu.org/licenses/gpl-3.0.html"


class AboutWindow(Adw.Window):
    __gtype_name__ = "CineMoAboutWindow"

    def __init__(self, parent: Gtk.Window | None, version: str):
        super().__init__(
            title=APP_NAME,
            default_width=WINDOW_SIZE,
            default_height=WINDOW_SIZE,
            resizable=False,
            modal=True,
            destroy_with_parent=True,
        )
        self.add_css_class("cine-about")

        if parent:
            parent.get_group().add_window(self)
            self.set_transient_for(parent)

        self._navigation = Adw.NavigationView()
        self._navigation.add(self._build_main_page(version))
        self.set_content(self._navigation)

        shortcuts = Gtk.ShortcutController()
        shortcuts.add_shortcut(
            Gtk.Shortcut.new(
                Gtk.ShortcutTrigger.parse_string("Escape|<Control>w"),
                Gtk.NamedAction.new("window.close"),
            )
        )
        self.add_controller(shortcuts)

    def _page(self, title, content, show_title):
        toolbar = Adw.ToolbarView()
        toolbar.add_top_bar(Adw.HeaderBar(show_title=show_title))
        toolbar.set_content(content)
        return Adw.NavigationPage(title=title, child=toolbar)

    def _box(self):
        return Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            margin_start=12,
            margin_end=12,
            margin_bottom=12,
        )

    def _build_main_page(self, version):
        box = self._box()

        box.append(Gtk.Image(icon_name=APP_ICON, pixel_size=112))

        name = Gtk.Label(label=APP_NAME, margin_top=10)
        name.add_css_class("app-name")
        box.append(name)

        box.append(Gtk.Label(label=AUTHOR, margin_top=2))

        pill = Gtk.Label(label=version, halign=Gtk.Align.CENTER, margin_top=10)
        pill.add_css_class("version-pill")
        box.append(pill)

        row = Adw.ActionRow(title=_("Details"), activatable=True)
        row.add_suffix(Gtk.Image(icon_name="go-next-symbolic"))
        row.connect(
            "activated", lambda *a: self._navigation.push(self._build_details_page())
        )
        box.append(self._list([row], vexpand=True))

        return self._page(APP_NAME, box, show_title=False)

    def _build_details_page(self):
        box = self._box()

        for text, css in (
            ("Cine.mo aka Cine Minus One", "heading"),
            ("A fork of Cine by Diego Povliuk", "dim-label"),
        ):
            label = Gtk.Label(
                label=text, wrap=True, justify=Gtk.Justification.CENTER, margin_top=8
            )
            label.add_css_class(css)
            box.append(label)

        legal = Gtk.Label(
            label="© Diego Povliuk, Eric B. · "
            f'<a href="{LICENSE_URL}">GPL-3.0</a> · ' + _("no warranty"),
            use_markup=True,
            wrap=True,
            justify=Gtk.Justification.CENTER,
            margin_top=14,
        )
        legal.add_css_class("caption")
        legal.add_css_class("dim-label")
        box.append(legal)

        issues_url = f"{FORK_URL}/issues" if FORK_URL else ""
        rows = [
            self._link_row(_("Report an Issue"), issues_url),
            self._link_row("Cine.mo on github", FORK_URL),
            self._link_row("Cine on github", UPSTREAM_URL),
        ]
        box.append(self._list(rows, vexpand=True))

        return self._page(_("Details"), box, show_title=True)

    def _list(self, rows, vexpand=False):
        listbox = Gtk.ListBox(
            selection_mode=Gtk.SelectionMode.NONE,
            valign=Gtk.Align.END,
            vexpand=vexpand,
        )
        listbox.add_css_class("boxed-list")
        for row in rows:
            listbox.append(row)
        return listbox

    def _link_row(self, title, url):
        row = Adw.ActionRow(title=title, activatable=True, sensitive=bool(url))
        row.add_suffix(Gtk.Image(icon_name="adw-external-link-symbolic"))
        if url:
            row.connect(
                "activated",
                lambda *a: Gtk.UriLauncher(uri=url).launch(self, None, None),
            )
        else:
            row.set_tooltip_text(_("Repository not published yet"))
        return row
