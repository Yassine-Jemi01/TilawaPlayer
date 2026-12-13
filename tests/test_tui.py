from tilawa_player.tui import TilawaTUI


def test_tui_initializes_without_starting_a_terminal_session():
    app = TilawaTUI()

    assert app.page == "home"
    assert app.application.layout is not None
    assert app.search_area.text == ""
    assert len(app._visible_reciters()) == 30
