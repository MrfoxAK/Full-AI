"""Minimal application entry point; add routes as features are implemented."""

from fastapi import FastAPI

app = FastAPI(title="AI Application")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
