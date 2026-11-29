"""Decision-usefulness rubric; never an insurance or certification decision."""
REQUIRED=('obligation_id','intent_digest','policy_epoch_at_dispatch','declared_version','observation_source','finality_basis','unresolved_exposure','evidence_gaps','export_recipient')
def assess(packet):
 records=packet.get('records',[]);missing=[]
 for n,row in enumerate(records):
  for field in REQUIRED:
   if field not in row:missing.append({'record':n,'field':field})
 flags=[]
 if not records:flags.append('NO_RECORDS')
 if packet.get('retention_enforced') is not True:flags.append('RETENTION_NOT_ENFORCED')
 if any(r.get('measured_identity_assurance') in (None,'NOT_MEASURED') for r in records):flags.append('IDENTITY_NOT_MEASURED')
 if any(r.get('outcome')=='UNKNOWN' for r in records):flags.append('UNRESOLVED_OUTCOME')
 return {'schema_version':'0.1','complete_for_rubric':not missing,'missing':missing,'review_flags':sorted(set(flags)),'decision':'HUMAN_REVIEW_REQUIRED','boundary':'Does not determine loss, causation, liability, coverage, control effectiveness or certification.'}
