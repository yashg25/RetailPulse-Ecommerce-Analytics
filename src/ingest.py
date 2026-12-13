import pandas as pd
from sqlalchemy import text
from .config import DATA_DIR
from .db import engine
REQ={'timestamp','visitorid','event','itemid','transactionid'}
def load_events(chunksize=200000):
 p=DATA_DIR/'events.csv'
 if not p.exists(): raise FileNotFoundError(p)
 with engine.begin() as c: c.execute(text('TRUNCATE stg_events'))
 offset=0
 for df in pd.read_csv(p,chunksize=chunksize):
  missing=REQ-set(df.columns)
  if missing: raise ValueError(f'Missing columns: {sorted(missing)}')
  df=df[['timestamp','visitorid','event','itemid','transactionid']].copy()
  df.insert(0,'source_row_id',range(offset,offset+len(df)))
  df['timestamp']=pd.to_numeric(df.timestamp,errors='raise').astype('int64')
  df['visitorid']=pd.to_numeric(df.visitorid,errors='raise').astype('int64')
  if not set(df.event.dropna().unique()).issubset({'view','addtocart','transaction'}): raise ValueError('Unexpected event type')
  df.rename(columns={'timestamp':'timestamp_ms'},inplace=True)
  df.to_sql('stg_events',engine,if_exists='append',index=False,chunksize=5000,method='multi'); offset+=len(df)
 return offset
def load_categories():
 p=DATA_DIR/'category_tree.csv'
 if not p.exists(): return 0
 df=pd.read_csv(p)
 with engine.begin() as c: c.execute(text('TRUNCATE stg_category_tree'))
 df.to_sql('stg_category_tree',engine,if_exists='append',index=False,method='multi'); return len(df)
