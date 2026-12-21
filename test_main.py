import os, subprocess, sys, tempfile
from pathlib import Path
import main

def test_recipe():
    text = main.recipe_text()
    main.check(text)
    assert len(text) <= 1000, len(text)
    assert round(sum(g for _, g in main.INGREDIENTS), 1) == 6.0
    assert main.ALCOHOL_G == 24.0

def test_writes_output():
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "entry.txt"
        env = dict(os.environ, OUTPUT_PATH=str(out))
        subprocess.run([sys.executable, "main.py"], check=True, env=env)
        assert out.read_text(encoding="utf-8").strip() == main.recipe_text()

if __name__ == "__main__":
    test_recipe(); test_writes_output(); print("2/2 tests passed")
