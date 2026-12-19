"""Dependency-free CSV and HTML exports for evaluation results."""
import csv
import html
import io
import json
from typing import Any

from .validation import DIMENSIONS


def render_csv(annotations: list[dict[str, Any]]) -> str:
    output = io.StringIO(newline="")
    fields = ["sample_id", "response_id", "reviewer", "review_date", *DIMENSIONS, "error_tags", "rationale"]
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()
    for record in annotations:
        row = {key: record.get(key, "") for key in ("sample_id", "response_id", "reviewer", "review_date", "rationale")}
        row.update(record["scores"])
        row["error_tags"] = ";".join(record.get("error_tags", []))
        writer.writerow(row)
    return output.getvalue()


def render_html(report: dict[str, Any]) -> str:
    """Render an escaped, self-contained report without external assets."""
    payload = html.escape(json.dumps(report, indent=2, ensure_ascii=False))
    title = "LLM Response Evaluation Report"
    return (
        "<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
        f"<title>{title}</title><style>body{{font:16px system-ui;max-width:960px;"
        "margin:3rem auto;padding:0 1rem;line-height:1.5}}pre{white-space:pre-wrap;"
        "overflow-wrap:anywhere;background:#f4f4f4;padding:1rem;border-radius:8px}"
        "</style></head><body><h1>"
        f"{title}</h1><p>Descriptive reviewer-provided results. Not an automated quality judgment.</p>"
        f"<pre>{payload}</pre></body></html>"
    )
