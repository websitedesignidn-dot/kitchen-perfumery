import os, subprocess, sys, tempfile
from pathlib import Path
import main

def test_recipe():
    text = main.build_recipe()
    main.validate(text)
    assert len(text) <= 1000
    assert sum(g for _, _, g, _ in main.NOTES) == 6.0
    assert main.CARRIER_GRAMS == 24.0

def test_writes_output():
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "entry.txt"
        env = dict(os.environ, OUTPUT_PATH=str(out))
        subprocess.run([sys.executable, "main.py"], check=True, env=env)
        written = out.read_text(encoding="utf-8")
        assert written.strip() == main.build_recipe()

if __name__ == "__main__":
    test_recipe(); test_writes_output(); print("2/2 tests passed")
