"""FastAPI application exposing the LLM evaluation framework."""
from __future__ import annotations

from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, PlainTextResponse
from pydantic import BaseModel, Field

from src.evaluate import build_report
from src.evaluation.reporting import render_csv, render_html
from src.evaluation.validation import validate_annotation

app = FastAPI(
    title="LLM Response Evaluation API",
    version="0.1.0",
    description=(
        "Validate human reviewer annotations and generate descriptive LLM "
        "evaluation analytics. Results are not automated quality judgments."
    ),
)


class AnnotationBatch(BaseModel):
    annotations: list[dict[str, Any]] = Field(
        ..., description="Reviewer annotations matching the project annotation schema."
    )


def _validate_batch(annotations: list[dict[str, Any]]) -> None:
    for index, annotation in enumerate(annotations, start=1):
        try:
            validate_annotation(annotation, index)
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc


@app.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    """Return service health status."""
    return {"status": "ok"}


@app.post("/validate", tags=["evaluation"])
def validate_batch(batch: AnnotationBatch) -> dict[str, Any]:
    """Validate a batch of reviewer annotations."""
    _validate_batch(batch.annotations)
    return {"valid": True, "annotation_count": len(batch.annotations)}


@app.post("/evaluate", tags=["evaluation"])
def evaluate_batch(batch: AnnotationBatch) -> dict[str, Any]:
    """Generate descriptive metrics and analysis for reviewer annotations."""
    _validate_batch(batch.annotations)
    return build_report(batch.annotations)


@app.post("/reports/csv", tags=["reports"], response_class=PlainTextResponse)
def export_csv(batch: AnnotationBatch) -> PlainTextResponse:
    """Export validated annotations as CSV."""
    _validate_batch(batch.annotations)
    return PlainTextResponse(
        render_csv(batch.annotations),
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="annotations.csv"'},
    )


@app.post("/reports/html", tags=["reports"], response_class=HTMLResponse)
def export_html(batch: AnnotationBatch) -> HTMLResponse:
    """Export evaluation analytics as a self-contained HTML report."""
    _validate_batch(batch.annotations)
    report = build_report(batch.annotations)
    return HTMLResponse(
        render_html(report),
        headers={"Content-Disposition": 'attachment; filename="evaluation_report.html"'},
    )
