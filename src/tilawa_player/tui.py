"""Keyboard-first full-screen interface for TilawaPlayer."""

from __future__ import annotations

from prompt_toolkit.application import Application
from prompt_toolkit.filters import Condition
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.layout.containers import DynamicContainer, HSplit, VSplit, Window
from prompt_toolkit.layout.controls import FormattedTextControl
from prompt_toolkit.layout.dimension import D
from prompt_toolkit.layout.layout import Layout
from prompt_toolkit.styles import Style
from prompt_toolkit.widgets import Frame, TextArea

from .catalog import RECITERS, Reciter, parse_surah_number, search_reciters


STYLE = Style.from_dict(
    {
        "header": "bg:#101720 #e6edf3",
        "brand": "bg:#101720 #7dd3fc bold",
        "brand.sub": "bg:#101720 #8c9bab",
        "frame": "bg:#111a24 #cbd5e1",
        "frame.border": "#283746",
        "frame.label": "bg:#111a24 #91a4b8 bold",
        "nav": "bg:#111a24 #a9b6c5",
        "nav.selected": "bg:#1b3448 #8ed8ff bold",
        "title": "#eaf2fa bold",
        "subtitle": "#a8b6c5",
        "muted": "#77899b",
        "accent": "#7dd3fc bold",
        "success": "#83d6a0 bold",
        "error": "#ff7b72 bold",
        "search": "bg:#1a2836 #eaf2fa",
        "item": "#cbd5e1",
        "item.selected": "bg:#1b3b52 #eaf7ff bold",
        "status": "bg:#111a24 #a9b6c5",
        "help": "bg:#0a0f15 #77899b",
        "divider": "#263545",
    }
)


class TilawaTUI:
    """Selection interface; playback is delegated to the existing backend."""

    def __init__(self) -> None:
        self.page = "home"
        self.selected_index = 0
        self.selected_reciter: Reciter | None = None
        self.selected_surah: int | None = None
        self.notice = ""

        self.search_area = TextArea(
            height=1, prompt="  /  ", multiline=False, style="class:search"
        )
        self.surah_area = TextArea(
            height=1, prompt="  >  ", multiline=False, style="class:search"
        )
        self.search_area.buffer.on_text_changed += self._on_search_changed

        self.reciter_control = FormattedTextControl(
            self._render_reciters, focusable=True
        )
        self.reciter_window = Window(
            content=self.reciter_control,
            height=D(weight=1),
            wrap_lines=False,
            always_hide_cursor=True,
        )
        self.nav_control = FormattedTextControl(
            self._render_navigation, focusable=True
        )
        self.nav_window = Window(
            content=self.nav_control,
            width=D.exact(22),
            wrap_lines=False,
            always_hide_cursor=True,
        )
        self.page_container = DynamicContainer(self._build_page)

        header = Window(
            content=FormattedTextControl(self._render_header),
            height=3,
            style="class:header",
        )
        status = Window(
            content=FormattedTextControl(self._render_status),
            height=1,
            style="class:status",
        )
        help_bar = Window(
            content=FormattedTextControl(self._render_help),
            height=1,
            style="class:help",
        )
        workspace = VSplit(
            [
                Frame(
                    self.nav_window,
                    title="LIBRARY",
                    width=D.exact(25),
                    style="class:frame",
                ),
                Window(width=1, char="│", style="class:divider"),
                Frame(
                    self.page_container,
                    title="TILAWA WORKSPACE",
                    style="class:frame",
                ),
            ],
            padding=1,
        )
        root = HSplit(
            [
                header,
                Window(height=1, char="─", style="class:divider"),
                workspace,
                Window(height=1, char="─", style="class:divider"),
                status,
                help_bar,
            ]
        )
        self.application = Application(
            layout=Layout(root, focused_element=self.nav_window),
            key_bindings=self._create_key_bindings(),
            style=STYLE,
            mouse_support=True,
            full_screen=True,
            refresh_interval=1.0,
        )

    def run(self) -> tuple[str, Reciter, int] | None:
        return self.application.run()

    def _visible_reciters(self) -> tuple[Reciter, ...]:
        return search_reciters(self.search_area.text)

    def _on_search_changed(self, _buffer) -> None:
        self.selected_index = 0
        self.application.invalidate()

    def _render_header(self):
        return [
            ("class:brand", "  TILAWA"),
            ("class:brand.sub", "   /   QURAN PLAYER"),
            ("class:brand.sub", "                                      A QUIET SPACE FOR RECITATION"),
        ]

    def _render_navigation(self):
        active_home = self.page == "home"
        return [
            ("class:muted", "\n  YOUR LIBRARY\n\n"),
            ("class:nav.selected" if active_home else "class:nav", "  1   Home\n"),
            ("class:nav.selected" if not active_home else "class:nav", "  2   Browse reciters\n"),
            ("class:muted", "\n\n  QUICK NOTE\n"),
            ("class:muted", "  Choose a reciter,\n  then enter a surah.\n"),
        ]

    def _render_status(self):
        if self.selected_reciter and self.selected_surah:
            label = f"  SELECTED  {self.selected_reciter.name}  ·  SURAH {self.selected_surah:03d}"
        elif self.selected_reciter:
            label = f"  RECITER  {self.selected_reciter.name}"
        else:
            label = "  READY  ·  Nothing is playing"
        return [("class:status", label)]

    def _render_help(self):
        if self.page == "reciters":
            hint = "  ↑/↓ Move   / Search   Tab Switch focus   Enter Select   Esc Back   F10 Quit"
        elif self.page == "surah":
            hint = "  Enter Continue   Esc Back   F10 Quit"
        elif self.page == "action":
            hint = "  S Stream   D Download   Esc Back   F10 Quit"
        else:
            hint = "  1 Home   2 Browse reciters   Enter Browse   F10 Quit"
        return [("class:help", hint)]

    def _build_page(self):
        if self.page == "reciters":
            return HSplit(
                [
                    Window(
                        content=FormattedTextControl(
                            [
                                ("class:accent", "  RECITER LIBRARY\n"),
                                ("class:title", "  Choose a voice for your listening session.\n"),
                                ("class:subtitle", f"  {len(RECITERS)} reciters available  ·  Search by name or number\n"),
                            ]
                        ),
                        height=4,
                        wrap_lines=True,
                    ),
                    self.search_area,
                    Window(
                        height=1,
                        content=FormattedTextControl([("class:muted", "  RESULTS")]),
                    ),
                    Frame(self.reciter_window, title="RECITERS", style="class:frame"),
                    Window(
                        height=1,
                        content=FormattedTextControl(
                            [("class:error" if self.notice else "class:muted", f"  {self.notice}")]
                        ),
                    ),
                ]
            )
        if self.page == "surah":
            name = self.selected_reciter.name if self.selected_reciter else "Unknown reciter"
            return HSplit(
                [
                    Window(
                        content=FormattedTextControl(
                            [
                                ("class:accent", "  SELECT A SURAH\n\n"),
                                ("class:title", f"  {name}\n"),
                                ("class:subtitle", "  Enter a chapter number from 1 to 114.\n\n"),
                                ("class:muted", "  This reciter will be used for streaming or downloading.\n"),
                            ]
                        ),
                        height=7,
                        wrap_lines=True,
                    ),
                    Frame(
                        HSplit(
                            [
                                Window(
                                    height=1,
                                    content=FormattedTextControl([("class:title", "  SURAH NUMBER")]),
                                ),
                                self.surah_area,
                                Window(
                                    height=2,
                                    content=FormattedTextControl(
                                        [("class:muted", "  Example: 1 for Al-Fatihah, 36 for Ya-Sin, 112 for Al-Ikhlas.")]
                                    ),
                                    wrap_lines=True,
                                ),
                            ]
                        ),
                        title="CHAPTER",
                        style="class:frame",
                    ),
                    Window(
                        height=1,
                        content=FormattedTextControl(
                            [("class:error" if self.notice else "class:muted", f"  {self.notice}")]
                        ),
                    ),
                ]
            )
        if self.page == "action":
            name = self.selected_reciter.name if self.selected_reciter else "Unknown reciter"
            number = f"{self.selected_surah:03d}" if self.selected_surah else "---"
            return HSplit(
                [
                    Window(
                        content=FormattedTextControl(
                            [
                                ("class:accent", "  READY TO LISTEN\n\n"),
                                ("class:title", f"  {name}\n"),
                                ("class:subtitle", f"  Surah {number}\n\n"),
                                ("class:muted", "  Choose how you want to use this recitation.\n"),
                            ]
                        ),
                        height=7,
                        wrap_lines=True,
                    ),
                    Frame(
                        Window(
                            content=FormattedTextControl(
                                [
                                    ("class:success", "  S   STREAM ONLINE\n"),
                                    ("class:subtitle", "      Listen directly without saving the audio file.\n\n"),
                                    ("class:accent", "  D   DOWNLOAD\n"),
                                    ("class:subtitle", "      Save an MP3 copy using the current downloader.\n"),
                                ]
                            ),
                            height=7,
                            wrap_lines=True,
                        ),
                        title="PLAYBACK OPTIONS",
                        style="class:frame",
                    ),
                ]
            )
        return HSplit(
            [
                Window(
                    content=FormattedTextControl(
                        [
                            ("class:accent", "  LISTEN WITH LESS DISTRACTION\n\n"),
                            ("class:title", "  Quran recitations, in your terminal.\n"),
                            ("class:subtitle", "  A focused place to browse reciters and choose the chapters you want to hear.\n\n"),
                        ]
                    ),
                    height=5,
                    wrap_lines=True,
                ),
                Frame(
                    Window(
                        content=FormattedTextControl(
                            [
                                ("class:muted", "  GET STARTED\n\n"),
                                ("class:title", "  Browse reciters\n"),
                                ("class:subtitle", "  Search the collection, choose a reciter, and select a surah.\n\n"),
                                ("class:accent", "  Press 2 or Enter to open the reciter library.\n"),
                            ]
                        ),
                        height=7,
                        wrap_lines=True,
                    ),
                    title="START HERE",
                    style="class:frame",
                ),
                Window(
                    content=FormattedTextControl(
                        [
                            ("class:muted", "\n  DESIGNED FOR THE TERMINAL\n"),
                            ("class:subtitle", "  Keyboard-first navigation  ·  No account required"),
                        ]
                    ),
                    height=3,
                    wrap_lines=True,
                ),
            ]
        )

    def _render_reciters(self):
        reciters = self._visible_reciters()
        if not reciters:
            return [("class:muted", "\n  No matching reciters. Try another search.\n")]
        try:
            screen_rows = self.application.output.get_size().rows
            visible_rows = max(6, min(18, screen_rows - 16))
        except Exception:
            visible_rows = 10
        start = max(
            0,
            min(self.selected_index - visible_rows // 2, len(reciters) - visible_rows),
        )
        end = min(len(reciters), start + visible_rows)
        output = [("class:muted", f"\n  Showing {start + 1}-{end} of {len(reciters)}\n\n")]
        for index in range(start, end):
            reciter = reciters[index]
            style = "class:item.selected" if index == self.selected_index else "class:item"
            marker = "  › " if index == self.selected_index else "    "
            output.append((style, f"{marker}{reciter.id:02d}   {reciter.name}\n"))
        return output

    def _open_reciters(self) -> None:
        self.page = "reciters"
        self.notice = ""
        self.selected_index = 0
        self.application.layout.focus(self.reciter_window)
        self.application.invalidate()

    def _select_reciter(self) -> None:
        visible = self._visible_reciters()
        if not visible:
            self.notice = "No reciter matches that search."
            self.application.invalidate()
            return
        self.selected_index = max(0, min(self.selected_index, len(visible) - 1))
        self.selected_reciter = visible[self.selected_index]
        self.selected_surah = None
        self.surah_area.text = ""
        self.notice = ""
        self.page = "surah"
        self.application.layout.focus(self.surah_area)
        self.application.invalidate()

    def _confirm_surah(self) -> None:
        number = parse_surah_number(self.surah_area.text)
        if number is None:
            self.notice = "Enter a valid surah number between 1 and 114."
            self.application.invalidate()
            return
        self.selected_surah = number
        self.notice = ""
        self.page = "action"
        self.application.layout.focus(self.nav_window)
        self.application.invalidate()

    def _choose_action(self, mode: str) -> None:
        if self.selected_reciter is not None and self.selected_surah is not None:
            self.application.exit(result=(mode, self.selected_reciter, self.selected_surah))

    def _go_back(self) -> None:
        if self.page == "action":
            self.page = "surah"
            self.application.layout.focus(self.surah_area)
        elif self.page == "surah":
            self.page = "reciters"
            self.application.layout.focus(self.reciter_window)
        elif self.page == "reciters":
            self.page = "home"
            self.application.layout.focus(self.nav_window)
        else:
            self.application.exit()
            return
        self.notice = ""
        self.application.invalidate()

    def _create_key_bindings(self) -> KeyBindings:
        bindings = KeyBindings()
        on_reciters = Condition(lambda: self.page == "reciters")
        list_focused = Condition(
            lambda: self.page == "reciters"
            and self.application.layout.current_control is self.reciter_control
        )
        search_focused = Condition(
            lambda: self.page == "reciters"
            and self.application.layout.current_control is self.search_area.control
        )

        @bindings.add("f10", eager=True)
        @bindings.add("c-c", eager=True)
        def _(event):
            event.app.exit()

        @bindings.add("1", filter=Condition(lambda: self.page == "home"))
        def _(event):
            self.page = "home"
            event.app.layout.focus(self.nav_window)
            event.app.invalidate()

        @bindings.add("2", filter=Condition(lambda: self.page == "home"))
        def _(event):
            self._open_reciters()

        @bindings.add("f1")
        def _(event):
            self.page = "home"
            event.app.layout.focus(self.nav_window)
            event.app.invalidate()

        @bindings.add("f2")
        def _(event):
            self._open_reciters()

        @bindings.add("enter", filter=Condition(lambda: self.page == "home"))
        def _(event):
            self._open_reciters()

        @bindings.add("enter", filter=list_focused)
        def _(event):
            self._select_reciter()

        @bindings.add("enter", filter=search_focused)
        def _(event):
            event.app.layout.focus(self.reciter_window)

        @bindings.add(
            "/",
            filter=Condition(
                lambda: self.page == "reciters"
                and self.application.layout.current_control is self.reciter_control
            ),
        )
        def _(event):
            event.app.layout.focus(self.search_area)

        @bindings.add("tab", filter=on_reciters)
        def _(event):
            if search_focused():
                event.app.layout.focus(self.reciter_window)
            else:
                event.app.layout.focus(self.search_area)

        @bindings.add("up", filter=list_focused)
        def _(event):
            self.selected_index = max(0, self.selected_index - 1)
            event.app.invalidate()

        @bindings.add("down", filter=list_focused)
        def _(event):
            self.selected_index = min(
                len(self._visible_reciters()) - 1, self.selected_index + 1
            )
            self.selected_index = max(0, self.selected_index)
            event.app.invalidate()

        @bindings.add("enter", filter=Condition(lambda: self.page == "surah"))
        def _(event):
            self._confirm_surah()

        @bindings.add("s", filter=Condition(lambda: self.page == "action"))
        def _(event):
            self._choose_action("stream")

        @bindings.add("d", filter=Condition(lambda: self.page == "action"))
        def _(event):
            self._choose_action("download")

        @bindings.add("escape", eager=True)
        def _(event):
            self._go_back()

        @bindings.add(
            "q",
            filter=Condition(
                lambda: self.page == "home"
                and self.application.layout.current_control is self.nav_control
            ),
        )
        def _(event):
            event.app.exit()

        return bindings
