import tkinter


def test_simulation_infra_001_1_s1_runtime_has_tkinter():
    # GIVEN
    # The shared Python runtime is available.

    # WHEN
    # Tkinter is imported.

    # THEN
    if tkinter.TkVersion < 8.6:
        raise RuntimeError("Tkinter 8.6 or newer is required")
