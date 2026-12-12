from pathlib import Path
import pandas as pd, json
ROOT=Path(__file__).resolve().parents[1]
def test_labels():
  df=pd.read_csv(ROOT/'data'/'sensor.csv', usecols=['machine_status'])
  assert {'NORMAL','RECOVERING','BROKEN'} <= set(df['machine_status'])
def test_results():
  r=json.load(open(ROOT/'results'/'results.json'))
  assert r['trl_claim'].startswith('TRL5')
  assert 'TRL4' not in r['trl_claim']
