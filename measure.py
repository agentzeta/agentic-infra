import json,sys
from compute_measurement import measure
if len(sys.argv)!=2:raise SystemExit('usage: python measure.py attempts.json')
with open(sys.argv[1],encoding='utf-8') as f:data=json.load(f)
print(json.dumps(measure(data,human_cost_per_hour=60),indent=2))
