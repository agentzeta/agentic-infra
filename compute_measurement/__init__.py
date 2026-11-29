"""Cost per accepted task, keeping failures and review cost in the numerator."""
from collections import defaultdict
def measure(attempts,human_cost_per_hour=0.0):
 groups=defaultdict(list)
 for row in attempts:groups[row['configuration']].append(row)
 result={}
 for name,rows in groups.items():
  tasks=set(r['task_id'] for r in rows);accepted=set(r['task_id'] for r in rows if r.get('accepted'));provider=sum(float(r.get('provider_cost',0)) for r in rows);review=sum(float(r.get('review_minutes',0)) for r in rows)*human_cost_per_hour/60;energy=sum(float(r.get('energy_kwh',0)) for r in rows if r.get('energy_kwh') is not None)
  result[name]={'tasks':len(tasks),'accepted_tasks':len(accepted),'acceptance_rate':len(accepted)/len(tasks) if tasks else 0,'provider_cost':provider,'review_cost':review,'recorded_energy_kwh':energy,'cost_per_accepted_task':(provider+review)/len(accepted) if accepted else None}
 return {'schema_version':'0.1','configurations':result,'boundary':'Only recorded workload costs; omitted infrastructure, quality and externalities remain omitted.'}
