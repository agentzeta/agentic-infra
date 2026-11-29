import unittest
from workflow_diagnostic import diagnose
from evidence_review import assess
from compute_measurement import measure
class Tests(unittest.TestCase):
 def test_clean(self):
  w={'id':'x','agents':[{'id':'a'}],'tools':[{'consequential':True,'gateway_enforced':True}],'controls':{k:True for k in ('exact_intent','unknown_outcome_reservation','rolling_limits','independent_checkpoint')}};self.assertEqual(diagnose(w)['finding_count'],0)
 def test_shared_cap(self):
  w={'agents':[{'id':'a'},{'id':'b'}],'tools':[],'controls':{k:True for k in ('exact_intent','unknown_outcome_reservation','rolling_limits','independent_checkpoint')}};self.assertIn('NO_SHARED_CAP',[x['code'] for x in diagnose(w)['findings']])
 def test_bypass(self):
  w={'agents':[{'id':'a','holds_bearer_credentials':True}],'tools':[{'consequential':True,'gateway_enforced':False}],'controls':{}};codes=[x['code'] for x in diagnose(w)['findings']];self.assertIn('AMBIENT_CREDENTIAL',codes);self.assertIn('BYPASS_PATH',codes)
 def test_evidence_missing(self):self.assertFalse(assess({'records':[{}]})['complete_for_rubric'])
 def test_human_review(self):self.assertEqual(assess({'records':[]})['decision'],'HUMAN_REVIEW_REQUIRED')
 def test_failed_cost(self):self.assertEqual(measure([{'configuration':'x','task_id':'1','provider_cost':1,'accepted':True},{'configuration':'x','task_id':'2','provider_cost':1,'accepted':False}])['configurations']['x']['cost_per_accepted_task'],2)
 def test_zero_acceptance(self):self.assertIsNone(measure([{'configuration':'x','task_id':'1','provider_cost':1,'accepted':False}])['configurations']['x']['cost_per_accepted_task'])
if __name__=='__main__':unittest.main()
