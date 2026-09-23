"""Reproduce current numerical Figures 2--4 from verified compact-result tables."""
from pathlib import Path
import json,re
import pandas as pd,numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
D=Path(__file__).resolve().parent/'verified_results'
split=pd.read_csv(D/'split_metrics_by_seed.csv');ci=pd.read_csv(D/'test_bootstrap_intervals.csv')
att=pd.read_csv(D/'attack_auc_by_seed.csv');feat=pd.read_csv(D/'feature_shift_by_seed.csv');rdsi=pd.read_csv(D/'rdsi_by_seed.csv')
names={'0_baseline':'Baseline','retain_retrain_oracle':'Retain-only retraining','1_retain_finetune':'Retain fine-tune','2_gradient_ascent':'Gradient ascent','3_neggrad':'NegGrad','4_salun_proxy':'SalUn proxy','5_sisa_proxy':'SISA proxy','anchor_lam5_b0p05':r'Anchor $\lambda=5,\beta=.05$'}
order=['0_baseline','retain_retrain_oracle','1_retain_finetune','2_gradient_ascent','3_neggrad','4_salun_proxy','5_sisa_proxy']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,default=Path(__file__).resolve().parent/'reproduced_figures');args=ap.parse_args()
F=args.out;F.mkdir(parents=True,exist_ok=True)
fig,ax=plt.subplots(figsize=(4.6,3.05))
for i,name in enumerate(order[1:]):
    c=ci[(ci.method==name)&(ci.metric=='rdsi_abs')&(ci.ci_scheme=='class_stratified_lesion_conditional_on_seeds')].iloc[0]
    ax.errorbar(c.estimate,i,xerr=[[c.estimate-c.ci_low],[c.ci_high-c.estimate]],fmt='o',capsize=3,markersize=4,color='#B5672A' if i==0 else '#256980')
ax.set_yticks(range(6),[names[x] for x in order[1:]],fontsize=8);ax.invert_yaxis();ax.axvline(0,ls='--',color='#8D99A6',lw=.8)
ax.set_xlabel('F1-RDSI (95% paired lesion-bootstrap interval)',fontsize=8);ax.grid(axis='x',alpha=.15)
fig.tight_layout();fig.savefig(F/'fig1_rdsi_bar.pdf',bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(figsize=(4.5,3.1))
offsets={'0_baseline':(5,-13),'retain_retrain_oracle':(-8,8),'1_retain_finetune':(8,3),'2_gradient_ascent':(9,-9),'4_salun_proxy':(8,1),'3_neggrad':(-46,-13),'5_sisa_proxy':(-43,8)}
for name in order:
    x=feat[feat.method==name].mean_feature_l2.mean();y=att[att.method==name].auc.mean()
    col='#B5672A' if name=='retain_retrain_oracle' else '#256980'
    ax.scatter([x],[y],c=col,s=27);ax.annotate(names[name],(x,y),xytext=offsets[name],textcoords='offset points',fontsize=6.5,color=col)
ax.axhline(att[att.method=='0_baseline'].auc.mean(),ls='--',lw=.8,color='#86929B')
ax.set_xlabel('Mean forget-set feature distance to baseline',fontsize=8);ax.set_ylabel('Retain-forget attack AUC',fontsize=8)
ax.set_ylim(.477,.645);ax.set_xlim(-3,73);ax.grid(alpha=.12);fig.tight_layout();fig.savefig(F/'fig4_mia_featureshift.pdf',bbox_inches='tight');plt.close(fig)
mit=['forget_only_b0p03','replay_only_b0p03','anchor_lam1_b0p03','anchor_lam5_b0p03','anchor_lam5_b0p05','anchor_lam10_b0p05']
labels=['No rare term\n0 / .03 / 0','RareCE\n0 / .03 / .25','Anchor\n1 / .03 / .25','Anchor\n5 / .03 / .25','Anchor\n5 / .05 / .25','Anchor\n10 / .05 / .25']
a=att.copy();a['auc_reduction']=a.seed.map(att[att.method=='0_baseline'].set_index('seed').auc)-a.auc
fig,axes=plt.subplots(1,3,figsize=(10,3.15))
for ax,frame,col,title in [(axes[0],rdsi[rdsi.split=='test'],'rdsi_abs','Test F1-RDSI'),(axes[1],split[split.split=='test'],'rare_macro_f1','Test rare macro-F1'),(axes[2],a,'auc_reduction','Attack AUC reduction')]:
    g=frame.groupby('method')[col].agg(['mean','std']).loc[mit]
    ax.errorbar(range(6),g['mean'],yerr=g['std'],fmt='o-',color='#256980',capsize=3,markersize=3.5,lw=1.1)
    ax.plot(4,g['mean'].iloc[4],'*',color='#B5672A',ms=12,label='Illustrative point')
    ax.set_xticks(range(6),labels,fontsize=6.2,rotation=34,ha='right');ax.set_title(title,fontsize=10);ax.grid(axis='y',alpha=.15)
    if col!='rare_macro_f1':ax.axhline(0,color='#8795A3',ls='--',lw=.8)
axes[1].legend(frameon=False,fontsize=7,loc='lower right')
fig.text(.5,.015,r'Labels: $\lambda$ / $\beta$ / $w_R$; error bars show seed SD ($n=3$).',ha='center',fontsize=8)
fig.tight_layout(rect=(0,.04,1,1));fig.savefig(F/'fig2_lambda_tradeoff.pdf',bbox_inches='tight');plt.close(fig)
print('Reproduced Figures 2, 3 and 4:',F)

