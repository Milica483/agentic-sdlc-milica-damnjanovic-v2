import tkinter


def test_ci_environment_has_tkinter():
    if tkinter.TkVersion < 8.6:
        raise RuntimeError("Tkinter 8.6 or newer is required")
