import sqlite3
from pathlib import Path
from fastapi import FastAPI
from pydantic import BaseModel

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR.parent / "db" / "budget.db"

app = FastAPI(title="Landscape Budget Agent API")


def get_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


class EstimateRequest(BaseModel):
    project_name: str
    items: list[dict]


@app.get("/")
def health():
    return {"ok": True, "service": "landscape-budget-agent"}


@app.get("/catalog/materials")
def get_materials():
    with get_conn() as conn:
        rows = conn.execute("SELECT id, category, name, unit, cost_min, cost_max FROM materials ORDER BY category, name").fetchall()
    return [dict(r) for r in rows]


@app.post("/estimate")
def estimate(payload: EstimateRequest):
    subtotal_min = 0.0
    subtotal_max = 0.0
    output_items = []

    with get_conn() as conn:
        for item in payload.items:
            material_id = int(item.get("material_id", 0))
            qty = float(item.get("qty", 0))
            row = conn.execute(
                "SELECT id, name, unit, cost_min, cost_max FROM materials WHERE id = ?",
                (material_id,),
            ).fetchone()
            if not row:
                continue

            item_min = qty * float(row["cost_min"])
            item_max = qty * float(row["cost_max"])
            subtotal_min += item_min
            subtotal_max += item_max

            output_items.append(
                {
                    "material_id": row["id"],
                    "name": row["name"],
                    "unit": row["unit"],
                    "qty": qty,
                    "item_min": round(item_min, 2),
                    "item_max": round(item_max, 2),
                }
            )

    return {
        "project_name": payload.project_name,
        "items": output_items,
        "total_min": round(subtotal_min, 2),
        "total_max": round(subtotal_max, 2),
    }
