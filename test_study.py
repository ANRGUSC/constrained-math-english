"""Synthetic I/O smoke test only. No human observations."""
from study import items, mode_for, pilot
from unittest.mock import patch
from score import score
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import redirect_stdout
import io

with TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
    files = []
    for i in range(2):
        files.append(Path(tmp)/str(i))
        with patch('builtins.input', side_effect=['']+['?', '3']*12):
            pilot(i,files[-1])
        assert sum(r[4] for j,r in enumerate(items) if mode_for(j,i)) == 3
        assert sum(mode_for(j,i) for j in range(len(items))) == 6
    score(files)
