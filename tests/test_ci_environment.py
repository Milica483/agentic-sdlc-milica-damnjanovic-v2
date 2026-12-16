import tkinter
from pathlib import Path


def test_grid_story_002_s1_wait_for_xvfb_before_starting_x11vnc():
    # GIVEN
    startup_path = Path("/usr/local/bin/start-local.sh")
    if not startup_path.exists():
        startup_path = Path("scripts/start-local.sh")
    startup_script = startup_path.read_text()

    # WHEN
    wait_position = startup_script.index("wait_for_xvfb")
    x11vnc_position = startup_script.index("x11vnc \\")

    # THEN
    assert wait_position < x11vnc_position
    assert "wait_for_xvfb" in startup_script


def test_simulation_infra_001_1_s1_runtime_has_tkinter():
    # GIVEN
    # The shared Python runtime is available.

    # WHEN
    # Tkinter is imported.

    # THEN
    if tkinter.TkVersion < 8.6:
        raise RuntimeError("Tkinter 8.6 or newer is required")
