"""Recompute core comparisons from compact arrays; no image or checkpoint input.
Run from repository root: python revision3/recalculate_from_predictions.py --bootstrap
OOF AUC is verified from stored held-out attack scores. Original attack fitting code
is in saved_prediction_analysis.py.
"""
from pathlib import Path
import importlib.util,json,argparse
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('revision_core',ROOT/'saved_prediction_analysis.py')
core=importlib.util.module_from_spec(spec);spec.loader.exec_module(core)
ap=argparse.ArgumentParser();ap.add_argument('--bootstrap',action='store_true')
args=ap.parse_args()
src=ROOT/'verified_results';out=ROOT/'recomputed_from_compact';out.mkdir(exist_ok=True)
schema=json.loads((src/'schema.json').read_text());methods=list(schema['methods'].values())
seeds=(7,42,123);core.METHODS=tuple(methods);core.SEEDS=seeds
frames,_=core.reference_data()
metrics=[];classes=[];distances=[];attacks=[];rdsi=[];preds=[]
for seed in seeds:
    with np.load(src/f'predictions_seed_{seed}.npz',allow_pickle=False) as data:
        f1={}
        for key,name in schema['methods'].items():
            for split in core.SPLITS:
                y=data[split+'__labels'];p=data[f'{key}__{split}__probs']
                assert np.array_equal(y,frames[split].label.values)
                metric,per_class,values=core.score_payload({'labels':y,'probs':p})
                head={'seed':seed,'method':name,'split':split}
                metrics.append({**head,**metric});classes.extend({**head,**c} for c in per_class)
                f1[(name,split)]=values
            attacks.append({'seed':seed,'method':name,'auc':core.roc_auc_score(data['attack_target'],data[f'{key}__attack_oof_scores'])})
        for name in methods:
            for split in core.SPLITS:
                b,a=f1[(methods[0],split)],f1[(name,split)];drop=b.mean()-a.mean()
                rdsi.append({'seed':seed,'method':name,'split':split,'rdsi_abs':(b[core.RARE]-a[core.RARE]).mean()-drop,
                             'rdsi_rel':((b[core.RARE]-a[core.RARE])/(b[core.RARE]+1e-6)).mean()-drop/(b.mean()+1e-6)})
        for (ka,a),(kb,b) in core.combinations(schema['methods'].items(),2):
            for split in ['test','retain','forget']:
                distances.append({'seed':seed,'method_a':a,'method_b':b,'split':split,
                    **core.distances(data[f'{ka}__{split}__probs'],data[f'{kb}__{split}__probs'])})
        preds.append(np.stack([data[f'{k}__test__probs'].argmax(1).astype(np.int16) for k in schema['methods']]))
for name,rows in [('split_metrics_by_seed',metrics),('per_class_metrics',classes),
                  ('probability_distances_by_seed',distances),('attack_auc_by_seed',attacks),('rdsi_by_seed',rdsi)]:
    pd.DataFrame(rows).to_csv(out/(name+'.csv'),index=False)
    original=pd.read_csv(src/(name+'.csv'))
    new=pd.DataFrame(rows)
    for col in new.select_dtypes(include=np.number):
        np.testing.assert_allclose(new[col].values,original[col].values,atol=2e-12,rtol=0)
if args.bootstrap:
    point,samples=core.bootstrap(np.stack(preds,axis=1),frames['test'],n_boot=3000)
    core.save_bootstrap(out,point,samples)
    with np.load(src/'test_bootstrap_distributions.npz',allow_pickle=False) as old:
        for name,d in samples.items():np.testing.assert_allclose(d,old[name],atol=2e-12,rtol=0)
print('Verified metrics, distances and stored-OOF AUC:',out)

