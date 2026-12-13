import pandas as pd
def flag_anomalies(df,metrics=('active_visitors','purchase_events'),window=7,z_threshold=2.5):
 x=df.sort_values('activity_date').copy()
 for metric in metrics:
  base=x[metric].shift(1).rolling(window,min_periods=max(3,window//2)); sd=base.std().replace(0,float('nan'))
  x[metric+'_zscore']=(x[metric]-base.mean())/sd; x[metric+'_alert']=x[metric+'_zscore'].abs()>=z_threshold
 return x
