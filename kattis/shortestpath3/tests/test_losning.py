"""Tester for kattis/shortestpath3.

Kor losningen som subprocess mot exempelfiler (*.in / *.ans) och jamfor
utdata exakt, precis som Kattis gor. Innehaller aven ett enhetstest av
``solve`` for att verifiera att algoritmen ar separerad fran I/O.
"""

import subprocess
import sys
from pathlib import Path

import pytest

TESTS_DIR = Path(__file__).resolve().parent
LOSNING = TESTS_DIR.parent / "losning.py"

sys.path.insert(0, str(TESTS_DIR.parent))
from losning import NEG_INF, solve  # noqa: E402

IN_FILES = sorted(TESTS_DIR.glob("*.in"))


def kor_losning(stdin_text):
    """Kor losning.py som subprocess och returnera stdout."""
    result = subprocess.run(
        [sys.executable, str(LOSNING)],
        input=stdin_text,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, f"losning.py kraschade:\n{result.stderr}"
    return result.stdout


@pytest.mark.parametrize(
    "in_fil", IN_FILES, ids=[f.stem for f in IN_FILES]
)
def test_exempelfall(in_fil):
    """Utdata ska matcha .ans-filen exakt (inklusive tomrad per testfall)."""
    ans_fil = in_fil.with_suffix(".ans")
    forvantat = ans_fil.read_text()
    faktiskt = kor_losning(in_fil.read_text())
    assert faktiskt == forvantat


def test_tom_indata():
    """EOF direkt (ingen indata alls) ska ge tom utdata, ingen krasch."""
    assert kor_losning("") == ""


def test_solve_enhetstest():
    """solve() ska ga att anropa direkt, utan I/O."""
    edges = [(0, 1, 999), (1, 2, -2), (2, 1, 1), (0, 3, 2)]
    dist = solve((5, edges, 0))
    assert dist[0] == 0
    assert dist[1] == NEG_INF  # pa negativ cykel
    assert dist[2] == NEG_INF  # pa negativ cykel
    assert dist[3] == 2
    assert dist[4] is None  # onabar
