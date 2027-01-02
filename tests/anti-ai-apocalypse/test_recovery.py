# Author: Adrian Dunkley
"""Fresh release verification, 2026-12-03. Inputs are constructed, not human data."""
from pathlib import Path
import copy, importlib.util, itertools, json, random, subprocess, sys, tempfile, unittest

ROOT=Path(__file__).resolve().parents[2]
SCRIPT=ROOT/'skills/anti-ai-apocalypse/scripts/apocalypse_meter.py'
spec=importlib.util.spec_from_file_location('apocalypse_meter',SCRIPT)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
EXAMPLE=ROOT/'examples/anti-ai-apocalypse/decision-review.json'

class MeterVerification(unittest.TestCase):
 def setUp(self):
  self.p=json.loads(EXAMPLE.read_text())
  for d in self.p['dimensions'].values():d['rating']=0
 def test_constructed_article_case(self):
  r=m.score_review(json.loads(EXAMPLE.read_text()))
  self.assertEqual(r['score'],42.5);self.assertEqual(r['severe_dimensions'],['challenge']);self.assertEqual(r['recommended_action'],'Review flagged dimensions before reliance')
 def test_all_15625_complete_integer_profiles(self):
  names=list(m.WEIGHTS)
  for ratings in itertools.product(range(5),repeat=6):
   for k,v in zip(names,ratings):self.p['dimensions'][k]['rating']=v
   r=m.score_review(self.p);expected=sum(v*m.WEIGHTS[k] for k,v in zip(names,ratings))/4
   self.assertEqual(r['score'],expected);self.assertGreaterEqual(r['score'],0);self.assertLessEqual(r['score'],100);self.assertEqual(r['possibility_range'],[expected,expected])
 def test_100_seeded_monotonic_transitions(self):
  rng=random.Random(20261203);names=list(m.WEIGHTS)
  for _ in range(100):
   for d in self.p['dimensions'].values():d['rating']=rng.randrange(5)
   k=rng.choice(names);self.p['dimensions'][k]['rating']=rng.randrange(4)
   before=m.score_review(self.p)['score'];self.p['dimensions'][k]['rating']+=1
   self.assertEqual(m.score_review(self.p)['score']-before,m.WEIGHTS[k]/4)
 def test_unknown_withholds_headline_and_reports_bounds(self):
  self.p['dimensions']['understanding']={'status':'unknown','reason':'No transfer check supplied'}
  r=m.score_review(self.p);self.assertIsNone(r['score']);self.assertEqual(r['evidence_coverage_percent'],80);self.assertEqual(r['possibility_range'],[0,20]);self.assertEqual(r['score_status'],'withheld_missing_evidence')
 def test_all_unknown(self):
  for k in m.WEIGHTS:self.p['dimensions'][k]={'status':'unknown','reason':'Not supplied'}
  r=m.score_review(self.p);self.assertEqual(r['possibility_range'],[0,100]);self.assertEqual(r['evidence_coverage_percent'],0);self.assertIsNone(r['score'])
 def test_disputed_interval_is_labelled(self):
  self.p['dimensions']['evidence']['rating']=[1,3];r=m.score_review(self.p)
  self.assertEqual(r['possibility_range'],[6.25,18.75]);self.assertEqual(r['score'],12.5);self.assertEqual(r['score_status'],'provisional_interval_midpoint');self.assertEqual(r['possibly_severe_dimensions'],['evidence'])
 def test_interval_narrowing_stays_inside_old_bounds(self):
  self.p['dimensions']['evidence']['rating']=[0,4];outer=m.score_review(self.p)['possibility_range']
  for lo in range(5):
   for hi in range(lo,5):
    self.p['dimensions']['evidence']['rating']=[lo,hi];inner=m.score_review(self.p)['possibility_range']
    self.assertGreaterEqual(inner[0],outer[0]);self.assertLessEqual(inner[1],outer[1])
 def test_critical_findings_override_good_score(self):
  self.p['critical_findings']=[{'code':'material_falsehood','summary':'Constructed false material claim','evidence':['Constructed contradictory source']}]
  r=m.score_review(self.p);self.assertEqual(r['score'],0);self.assertTrue(r['review_required']);self.assertEqual(r['recommended_action'],'Pause affected use and resolve critical findings')
 def test_critical_findings_override_high_score(self):
  for d in self.p['dimensions'].values():d['rating']=4
  self.p['critical_findings']=[{'code':'unauthorised_action','summary':'Constructed action lacked authority','evidence':['Constructed authorisation log']}]
  r=m.score_review(self.p);self.assertEqual(r['score'],100);self.assertEqual(r['recommended_action'],'Pause affected use and resolve critical findings')
 def test_severe_single_dimension_not_averaged_away(self):
  self.p['dimensions']['goal']['rating']=3;r=m.score_review(self.p)
  self.assertEqual(r['score'],7.5);self.assertTrue(r['review_required']);self.assertIn('Review flagged',r['recommended_action'])
 def test_severe_dimension_does_not_soften_stop(self):
  for d in self.p['dimensions'].values():d['rating']=4
  self.assertEqual(m.score_review(self.p)['recommended_action'],'Stop and rebuild review')
 def test_benefits_do_not_reduce_score_or_clear_harm(self):
  self.p['dimensions']['evidence']['rating']=3;a=m.score_review(self.p)
  self.p['benefits']=['Constructed time saving','Constructed access benefit'];b=m.score_review(self.p)
  self.assertEqual((a['score'],a['recommended_action']),(b['score'],b['recommended_action']));self.assertEqual(len(b['benefits']),2)
 def test_mechanical_exclusions_renormalise(self):
  self.p['scope']['purpose']='mechanical'
  for k in ['understanding','challenge']:self.p['dimensions'][k]={'status':'not_applicable','reason':'Exact mechanical transformation in this constructed scope'}
  self.p['dimensions']['evidence']['rating']=4;r=m.score_review(self.p)
  self.assertEqual(r['applicable_weight'],65);self.assertEqual(r['score'],round(100/65*25,2));self.assertEqual(r['evidence_coverage_percent'],100)
 def test_inappropriate_exclusions_rejected(self):
  for purpose,key in [('decide','understanding'),('mechanical','evidence')]:
   p=copy.deepcopy(self.p);p['scope']['purpose']=purpose;p['dimensions'][key]={'status':'not_applicable','reason':'Unsupported exclusion'}
   with self.assertRaises(m.ValidationError):m.score_review(p)
 def test_invalid_rating_types_and_ranges(self):
  for bad in [True,None,'2',2.0,-1,5,[3,1],[0,5],[1],[1,2,3],[False,2]]:
   self.p['dimensions']['evidence']['rating']=bad
   with self.subTest(bad=bad),self.assertRaises(m.ValidationError):m.score_review(self.p)
 def test_missing_extra_dimension_and_empty_evidence(self):
  for mutation in ['missing','extra','empty']:
   p=copy.deepcopy(self.p)
   if mutation=='missing':del p['dimensions']['goal']
   elif mutation=='extra':p['dimensions']['new']=p['dimensions']['goal']
   else:p['dimensions']['goal']['evidence']=[]
   with self.assertRaises(m.ValidationError):m.score_review(p)
 def test_unknown_fields_and_invalid_scope_rejected(self):
  for path,key,value in [('root','person_iq',100),('scope','mode','all_account_history'),('scope','purpose','diagnose')]:
   p=copy.deepcopy(self.p);target=p if path=='root' else p['scope'];target[key]=value
   with self.assertRaises(m.ValidationError):m.score_review(p)
 def test_invalid_critical_record_rejected(self):
  for finding in [{'code':'bad','summary':'x','evidence':['x']},{'code':'privacy_exposure','summary':'x','evidence':[]}]:
   self.p['critical_findings']=[finding]
   with self.assertRaises(m.ValidationError):m.score_review(self.p)
 def test_duplicate_and_nonfinite_json_rejected(self):
  for raw in ['{"x":0,"x":1}','{"x":NaN}','{"x":Infinity}']:
   with self.assertRaises(m.ValidationError):m.load_json(raw)
 def test_history_preserves_episode_scope_without_global_score(self):
  p=json.loads((EXAMPLE.parent/'supplied-history.json').read_text());r=m.score_collection(p)
  self.assertEqual(r['reviewed_episodes'],2);self.assertIsNone(r['headline_score']);self.assertIsNone(r['sampling_fraction']);self.assertEqual(len(r['results']),2)
 def test_duplicate_history_episode_rejected(self):
  p=json.loads((EXAMPLE.parent/'supplied-history.json').read_text());p['reviews']=[self.p,self.p]
  with self.assertRaises(m.ValidationError):m.score_collection(p)
 def test_history_totals_and_empty_selection_rejected(self):
  for total in [True,0,-1,'2',1.5]:
   p=json.loads((EXAMPLE.parent/'supplied-history.json').read_text());p['known_total_episodes']=total
   with self.assertRaises(m.ValidationError):m.score_collection(p)
  p=json.loads((EXAMPLE.parent/'supplied-history.json').read_text());p['reviews']=[]
  with self.assertRaises(m.ValidationError):m.score_collection(p)
 def test_history_known_fraction(self):
  p=json.loads((EXAMPLE.parent/'supplied-history.json').read_text());p['known_total_episodes']=10
  self.assertEqual(m.score_collection(p)['sampling_fraction'],0.2)
 def test_result_scope_is_snapshot(self):
  r=m.score_review(self.p);self.p['scope']['items_reviewed'].append('later');self.p['benefits'].append('later')
  self.assertNotIn('later',r['scope']['items_reviewed']);self.assertNotIn('later',r['benefits'])
 def test_hash_is_order_independent_but_evidence_sensitive(self):
  a=m.score_review(self.p)['input_sha256'];p=dict(reversed(list(self.p.items())))
  self.assertEqual(a,m.score_review(p)['input_sha256']);p=copy.deepcopy(self.p);p['dimensions']['evidence']['evidence'].append('new evidence')
  self.assertNotEqual(a,m.score_review(p)['input_sha256'])
 def test_actual_cli_stdin(self):
  r=subprocess.run([sys.executable,str(SCRIPT),'-'],input=json.dumps(self.p),capture_output=True,text=True,check=True)
  self.assertEqual(json.loads(r.stdout),m.score_review(self.p))
 def test_actual_cli_file_output(self):
  with tempfile.TemporaryDirectory() as td:
   out=Path(td)/'score.json';r=subprocess.run([sys.executable,str(SCRIPT),str(EXAMPLE),'--output',str(out)],capture_output=True,text=True,check=True)
   self.assertEqual(r.stdout,'');self.assertEqual(json.loads(out.read_text())['score'],42.5)
 def test_actual_cli_collection(self):
  p=EXAMPLE.parent/'supplied-history.json';r=subprocess.run([sys.executable,str(SCRIPT),str(p),'--collection'],capture_output=True,text=True,check=True)
  self.assertEqual(json.loads(r.stdout),m.score_collection(json.loads(p.read_text())))
 def test_actual_cli_failure_has_no_plausible_score(self):
  r=subprocess.run([sys.executable,str(SCRIPT),'-'],input='{"x":NaN}',capture_output=True,text=True)
  self.assertEqual(r.returncode,2);self.assertEqual(r.stdout,'');self.assertIn('Cannot score',r.stderr)
 def test_band_boundaries(self):
  self.assertEqual([m.band(v) for v in [0,24.99,25,49.99,50,74.99,75,100]],['Maintain checks','Maintain checks','Strengthen review','Strengthen review','Rework before reliance','Rework before reliance','Stop and rebuild review','Stop and rebuild review'])

if __name__=='__main__':unittest.main()
