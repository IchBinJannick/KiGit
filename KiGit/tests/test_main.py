import os.path

from typer.testing import CliRunner
from main import app


runner = CliRunner()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def test_missing_diff_file():
    result = runner.invoke(app, [""])
    assert result.exit_code != 0

def test_added_wire():
    path = os.path.join(BASE_DIR, "fixtures", "added_wire.txt")
    result = runner.invoke(app, ["diff", path])

    assert result.exit_code == 0

    #Oberflächlicher Check, ob im Output ein Wire ge-added wurde
    assert "wire" in result.output
    assert "1" in result.output    # -> später mit Strategie optimieren
