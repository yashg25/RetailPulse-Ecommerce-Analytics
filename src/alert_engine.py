"""Business-friendly alert generation from daily KPI history."""
import pandas as pd
from .monitoring import flag_anomalies

DEFAULT_METRICS = ("active_visitors", "active_sessions", "product_views",
                   "add_to_cart_events", "purchase_events", "purchasers")

def build_alerts(daily_kpis: pd.DataFrame, window: int = 7,
                 z_threshold: float = 2.5, min_history: int = 5) -> pd.DataFrame:
    if daily_kpis.empty:
        return pd.DataFrame(columns=["activity_date", "metric", "value", "baseline",
                                     "zscore", "severity", "message"])
    available = [m for m in DEFAULT_METRICS if m in daily_kpis.columns]
    scored = flag_anomalies(daily_kpis, metrics=available, window=window,
                            z_threshold=z_threshold)
    alerts = []
    for _, row in scored.iterrows():
        for metric in available:
            z = row.get(metric + "_zscore")
            if pd.isna(z) or abs(z) < z_threshold:
                continue
            history = scored.loc[scored["activity_date"] < row["activity_date"]]
            if len(history) < min_history:
                continue
            value = row[metric]
            baseline = history[metric].tail(window).mean()
            direction = "below" if value < baseline else "above"
            severity = "high" if abs(z) >= 3.5 else "medium"
            alerts.append({
                "activity_date": row["activity_date"], "metric": metric,
                "value": value, "baseline": round(float(baseline), 2),
                "zscore": round(float(z), 2), "severity": severity,
                "message": f"{metric.replace('_',' ').title()} is {direction} its recent baseline."
            })
    return pd.DataFrame(alerts)
