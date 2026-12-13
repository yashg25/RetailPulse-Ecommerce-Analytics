import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")
DATABASE_URL = os.getenv("DATABASE_URL")
DATA_DIR = ROOT / os.getenv("DATA_DIR", "data/raw")
EVENTS_CSV = DATA_DIR / "events.csv"
CATEGORY_TREE_CSV = DATA_DIR / "category_tree.csv"

if not DATABASE_URL:
    raise RuntimeError("Set DATABASE_URL in .env (copy .env.example).")
