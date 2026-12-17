"""Local, read-only replay of a single public episode."""

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, Response

from ..contracts import EpisodeTrace


def create_app(trace: EpisodeTrace) -> FastAPI:
    app = FastAPI(openapi_url=None)
    payload = trace.to_json()

    @app.get("/")
    def index():
        return FileResponse(Path(__file__).with_name("index.html"))

    @app.get("/trace")
    def episode():
        return Response(payload, media_type="application/json")

    return app
