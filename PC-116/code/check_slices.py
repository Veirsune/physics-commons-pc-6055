"""Numerical regression tests of the moving-slice extension."""
import csv
import json
import numpy as np
from model import eps
from slices import new,old,D

def table(path):
    with open('results/'+path+'.csv') as f:
        return [{k:(v if k=='family' else float(v)) for k,v in row.items()} for row in csv.DictReader(f)]

rows=table('slices')
ref=table('scaled')
series={(r['n'],r['family']):r for r in rows}
if len(series)!=13 or not all(np.isfinite(x) for r in rows for x in r.values() if isinstance(x,float)):
    raise ValueError('incomplete or nonfinite slice data')
report={}
def check(name,value,limit):
    report[name]=dict(value=float(value),threshold=float(limit),passed=bool(abs(value)<limit))
check('slices_flux',max(x['max_flux_defect'] for x in rows),1e-9)
check('slices_nested_mesh',max(x['coarse_delta'] for x in rows),3e-6)
check('slices_reintegrated_log_p',max(abs(x['scan_max']-x['log_mesh']) for x in rows),4e-7)
check('slices_fresh_modes_last_1p5',max(abs(x['scan_max']-x['last_1p5']) for x in rows),5e-5)
check('slices_center_match',max(abs(series[(r['n'],'single')]['center_T']-r['T']) for r in ref if r['n']>=80),1e-10)
check('slices_cost_scaling',max(abs(series[(n,'single')]['scan_max']/series[(n,'moving')]['scan_max']-np.exp(2-eps)) for n in (80,160,326,652,1304,2608)),1e-4)
check('slices_prefactor',max(abs(np.pi*.375*a*a/(4*D)-val) for a,val in ((new,.08),(old,.08*np.exp(2-eps)))),1e-12)
r=series[(652,'single')]
base=next(row['cost'] for row in ref if row['n']==652)
# Same log width, same model, different observation time.
check('slices_fixed_width_budget_counterexample',int(not (base<.1 and r['rolling_unit']>.32 and r['efolds']<.5)),.5)
with open('results/slice_checks.json','w') as f:
    json.dump(report,f,indent=2)
for k,t in report.items():print(k,'PASS' if t['passed'] else 'FAIL',t['value'])
if not all(r['passed'] for r in report.values()):raise SystemExit(1)
