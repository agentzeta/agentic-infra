import json,sys
from . import diagnose
if __name__=='__main__':
 if len(sys.argv)!=2:raise SystemExit('usage: python -m workflow_diagnostic.cli workflow.json')
 with open(sys.argv[1],encoding='utf-8') as f:data=json.load(f)
 print(json.dumps(diagnose(data),indent=2))
