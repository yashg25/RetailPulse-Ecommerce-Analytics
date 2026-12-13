import json
from pathlib import Path
import pandas as pd
from src.config import EVENTS_CSV

REQUIRED = {"timestamp", "visitorid", "event", "itemid", "transactionid"}

def profile_events(path=EVENTS_CSV, chunksize=200_000):
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Missing {p}. Download and extract Retailrocket events.csv into data/raw/.")
    rows = 0
    events, visitors, items = {}, set(), set()
    missing = {c: 0 for c in REQUIRED}
    min_ts, max_ts = None, None
    for chunk in pd.read_csv(p, chunksize=chunksize):
        absent = REQUIRED - set(chunk.columns)
        if absent:
            raise ValueError(f"events.csv is missing columns: {sorted(absent)}")
        rows += len(chunk)
        events.update(chunk["event"].value_counts(dropna=False).to_dict())
        visitors.update(chunk["visitorid"].dropna().astype("int64").unique().tolist())
        items.update(chunk["itemid"].dropna().astype("int64").unique().tolist())
        for c in REQUIRED:
            missing[c] += int(chunk[c].isna().sum())
        ts = pd.to_numeric(chunk["timestamp"], errors="coerce")
        if ts.notna().any():
            lo, hi = int(ts.min()), int(ts.max())
            min_ts = lo if min_ts is None else min(min_ts, lo)
            max_ts = hi if max_ts is None else max(max_ts, hi)
    result = {"rows": rows, "event_counts": {str(k): int(v) for k,v in events.items()},
              "unique_visitors": len(visitors), "unique_items": len(items),
              "missing_values": missing, "min_timestamp_ms": min_ts, "max_timestamp_ms": max_ts}
    Path("data/processed").mkdir(parents=True, exist_ok=True)
    Path("data/processed/event_profile.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result

if __name__ == "__main__":
    print(json.dumps(profile_events(), indent=2))
