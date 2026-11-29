"""Read-only diagnostics for declared agent workflows."""
def diagnose(workflow):
 findings=[];agents=workflow.get('agents',[]);tools=workflow.get('tools',[]);controls=workflow.get('controls',{})
 if not agents:findings.append(('ERROR','NO_AGENTS','No agents declared.'))
 for a in agents:
  if a.get('holds_bearer_credentials'):findings.append(('HIGH','AMBIENT_CREDENTIAL',a.get('id','unknown')+' holds a bearer credential.'))
  if a.get('can_approve_self'):findings.append(('HIGH','SELF_APPROVAL',a.get('id','unknown')+' can approve its own action.'))
 if any(t.get('consequential') and not t.get('gateway_enforced') for t in tools):findings.append(('HIGH','BYPASS_PATH','A consequential tool is reachable outside the declared gateway.'))
 for field,code,msg in [('exact_intent','NO_EXACT_INTENT','Approvals are not bound to exact intent.'),('unknown_outcome_reservation','NO_UNKNOWN_RESERVATION','Unknown outcomes do not retain exposure.'),('rolling_limits','NO_ROLLING_LIMIT','No rolling exposure limit declared.'),('independent_checkpoint','NO_CHECKPOINT','No independent checkpoint declared.')]:
  if not controls.get(field):findings.append(('MEDIUM',code,msg))
 if len(agents)>1 and not controls.get('shared_authority_cap'):findings.append(('HIGH','NO_SHARED_CAP','Multiple agents have no shared authority cap.'))
 return {'schema_version':'0.1','workflow_id':workflow.get('id','unidentified'),'finding_count':len(findings),'findings':[{'severity':s,'code':c,'message':m} for s,c,m in findings],'boundary':'Analysis of supplied declarations only; no runtime observation or non-bypass proof.'}
