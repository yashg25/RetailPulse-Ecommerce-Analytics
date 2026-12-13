from .db import execute_schema,refresh_marts
from .ingest import load_events,load_categories
from .transform import build_warehouse
def main():
 execute_schema(); print('Events:',load_events()); print('Categories:',load_categories()); build_warehouse(); refresh_marts(); print('Pipeline completed')
if __name__=='__main__': main()
