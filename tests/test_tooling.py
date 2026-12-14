import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_template_and_drift(tmp_path: Path) -> None:
    check = [sys.executable, str(ROOT / "scripts/check_plugins.py")]
    subprocess.run([*check, str(ROOT)], check=True)
    (tmp_path / "setup.py").write_text("raise RuntimeError('must not execute')")
    result = subprocess.run([*check, str(tmp_path)], capture_output=True, text=True)
    assert result.returncode == 1
    assert "hook dependency missing" in result.stdout
    assert "missing pytest testpaths" in result.stdout
    assert "missing Make targets" in result.stdout
    assert "missing ci.yml" in result.stdout
