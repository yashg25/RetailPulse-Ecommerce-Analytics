import os
from pathlib import Path
from dotenv import load_dotenv
ROOT=Path(__file__).resolve().parents[1]
load_dotenv(ROOT/'.env')
DATABASE_URL=os.getenv('DATABASE_URL')
DATA_DIR=ROOT/os.getenv('DATA_DIR','data/raw')
if not DATABASE_URL: raise RuntimeError('Set DATABASE_URL in .env (copy .env.example).')
