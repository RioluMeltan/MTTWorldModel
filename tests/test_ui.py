import json
import math
from pathlib import Path

import pytest

from bbx.cli import main
from bbx.contracts import EpisodeTrace, ProbeSpace

FIXTURE = Path(__file__).parent / "fixtures" / "trace_mini.json"


def test_fixture():
    trace = EpisodeTrace.from_json(FIXTURE.read_text())
    n = trace.meta["n_worlds"]
    assert n == 1320 and len(trace.steps) == 5
    previous = math.log2(n)
    for step, row in zip(trace.steps, trace.meta["posteriors"], strict=True):
        assert step.probe in ProbeSpace().probes()
        assert all(0 <= int(k) < n for k in row)
        assert sum(row.values()) == pytest.approx(1)
        assert step.entropy_after == pytest.approx(-sum(p * math.log2(p) for p in row.values()))
        assert step.entropy_after < previous
        previous = step.entropy_after


def test_serve_trace(monkeypatch):
    def check(app, host, port):
        assert (host, port) == ("127.0.0.1", 8000)
        routes = {r.path: r.endpoint for r in app.routes}
        assert set(routes) == {"/", "/trace"}
        assert "<canvas" in routes["/"]().path.read_text(encoding="utf8")
        assert json.loads(routes["/trace"]().body) == json.loads(FIXTURE.read_text())

    monkeypatch.setattr("uvicorn.run", check)
    assert main(["demo", "--serve", "--trace", str(FIXTURE)]) == 0
