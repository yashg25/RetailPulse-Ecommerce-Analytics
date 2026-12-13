from pathlib import Path
import pandas as pd
from .analytics import daily_kpis
from .monitoring import flag_anomalies
from .config import ROOT
def create_report():
 df=flag_anomalies(daily_kpis()); out=ROOT/'data/reports/retailpulse_weekly_report.xlsx'; out.parent.mkdir(parents=True,exist_ok=True)
 with pd.ExcelWriter(out,engine='openpyxl') as w: df.tail(7).to_excel(w,sheet_name='Last 7 Days',index=False); df.to_excel(w,sheet_name='History',index=False)
 return out
if __name__=='__main__': print(create_report())
