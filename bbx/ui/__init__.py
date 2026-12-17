"""Local replay or a single live judge board."""

from pathlib import Path
from threading import Lock

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, Response
from pydantic import BaseModel, ConfigDict

from ..contracts import EpisodeTrace, ProbeSpace, SensorConfig
from ..family import enumerate_family
from ..loop import SharedEIG, _candidate_belief, run_episode
from ..sim import BoardSimulator


class Layout(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    peg: int
    wall: int
    friction: int


def create_app(trace: EpisodeTrace | None = None, *, seed: int = 0, budget: int = 6) -> FastAPI:
    app = FastAPI(openapi_url=None)
    payload = trace.to_json() if trace is not None else "null"

    @app.get("/")
    def index():
        return FileResponse(Path(__file__).with_name("index.html"))

    @app.get("/trace")
    def episode():
        return Response(payload, media_type="application/json", headers={"Cache-Control": "no-store"})

    if trace is not None:
        return app

    sim = BoardSimulator()
    family = enumerate_family()
    layouts = {frozenset((f.kind, f.slot) for f in w.features): w for w in family}
    probes = ProbeSpace().probes()
    prior = _candidate_belief(sim.simulate_grid(family, probes), probes)
    selector = SharedEIG(prior)
    # Warm only the public, uniform-prior decision before the judge starts.
    selector.select(prior, probes, SensorConfig(), prior.predictor)
    lock = Lock()
    hidden = None
    revision = 0

    @app.get("/world")
    def status():
        return {"sealed": hidden is not None, "revision": revision,
                "rows": sim.board.rows, "cols": sim.board.cols}

    @app.post("/world")
    def seal(layout: Layout):
        nonlocal hidden, payload, revision
        world = layouts.get(frozenset(layout.model_dump().items()))
        if world is None:
            raise HTTPException(422, "Choose distinct positions on the board.")
        with lock:
            result = run_episode(world, sim, selector, family=family, prior=prior,
                                 seed=seed, budget=budget, scenario="all")
            revision += 1
            result.meta["revision"] = revision
            payload = result.to_json()
            hidden = world
            return status()

    @app.get("/reveal")
    def reveal(response: Response, expected: int | None = None):
        with lock:
            if hidden is None or (expected is not None and expected != revision):
                raise HTTPException(409, "No matching sealed episode.")
            response.headers["Cache-Control"] = "no-store"
            return hidden.to_dict()

    return app
