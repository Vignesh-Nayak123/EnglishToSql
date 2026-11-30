"""Start the English2SQL web demo:  python run_demo.py   then open http://localhost:8000"""
import os
from pathlib import Path

import torch
import uvicorn

ROOT = Path(__file__).resolve().parent

# Defaults for running locally: the 5 example databases live in demo_dbs/.
# 4-bit loading needs a CUDA GPU; with CPU-only PyTorch, load in full precision.
os.environ.setdefault("ENGLISH2SQL_DB_DIR", str(ROOT / "demo_dbs"))
os.environ.setdefault("ENGLISH2SQL_4BIT", "1" if torch.cuda.is_available() else "0")

if __name__ == "__main__":
    from app.server import app

    uvicorn.run(app, host="127.0.0.1", port=int(os.environ.get("PORT", "8000")))
