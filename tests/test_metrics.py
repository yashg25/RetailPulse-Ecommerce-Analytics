import pandas as pd
from src.monitoring import flag_anomalies
def test_monitoring_columns():
 d=pd.DataFrame({'activity_date':pd.date_range('2024-01-01',periods=10),'active_visitors':[100]*9+[300],'purchase_events':[10]*10})
 r=flag_anomalies(d,window=5); assert 'active_visitors_alert' in r and len(r)==10
