#!/usr/bin/env python3
"""Plot revision figures from stored results. No model execution."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT=Path(__file__).resolve().parents[1]
ap=argparse.ArgumentParser()
ap.add_argument('--output',type=Path,default=ROOT/'revision3'/'figures')
out=ap.parse_args().output
out.mkdir(parents=True,exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'ps.fonttype':42,'savefig.facecolor':'white'})

def save(fig,name):
    fig.savefig(out/(name+'.pdf'),bbox_inches='tight',pad_inches=.05)
    fig.savefig(out/(name+'.png'),dpi=300,bbox_inches='tight',pad_inches=.05)
    plt.close(fig)

d=pd.read_csv(ROOT/'revision3'/'derived'/'table1_recalculated.csv').set_index('algorithm')
order=['retain_retrain','1_retain_finetune','2_gradient_ascent','3_neggrad','4_salun_proxy','5_sisa_proxy']
names=['Retain-only retraining','Retain fine-tune','Gradient ascent','NegGrad','SalUn proxy','SISA proxy']
s=d.loc[order]
fig,ax=plt.subplots(figsize=(4.0,2.8))
colors=['#B5672A']+['#256980']*5
for i,(_,r) in enumerate(s.iterrows()):
    ax.errorbar(r.rdsi_f1_mean,i,xerr=[[r.rdsi_f1_mean-r.rdsi_f1_ci_low],[r.rdsi_f1_ci_high-r.rdsi_f1_mean]],fmt='o',color=colors[i],capsize=3,markersize=4,linewidth=1.25)
ax.axvline(0,color='#8D99A6',ls='--',lw=.8)
ax.set_yticks(range(len(order)),names,fontsize=8)
ax.invert_yaxis();ax.set_xlabel('F1-RDSI (paired-seed bootstrap interval)',fontsize=8)
ax.set_xlim(-.05,.50);ax.grid(axis='x',alpha=.15);ax.tick_params(axis='x',labelsize=8)
fig.tight_layout();save(fig,'fig1_rdsi_bar')

mit=pd.read_csv(ROOT/'results'/'mitigation_lambda_summary.csv')
mia=pd.read_csv(ROOT/'results'/'mitigation_mia_summary.csv')
order=['forget_only_b0p03','replay_only_b0p03','anchor_lam1_b0p03','anchor_lam5_b0p03','anchor_lam5_b0p05','anchor_lam10_b0p05']
labels=['No rare term\n0 / .03 / 0','RareCE only\n0 / .03 / .25','Anchor\n1 / .03 / .25','Anchor\n5 / .03 / .25','Anchor\n5 / .05 / .25','Anchor\n10 / .05 / .25']
fig,axes=plt.subplots(1,3,figsize=(10,3.15))
for ax,col,title,frame,key in [(axes[0],'test_f1_rdsi','Test F1-RDSI',mit,'config_name'),(axes[1],'test_rare_macro_f1','Test rare macro-F1',mit,'config_name'),(axes[2],'mia_auc_reduction_vs_baseline','Attack AUC reduction',mia,'algorithm')]:
    agg=frame.groupby(key)[col].agg(['mean','std']).loc[order]
    ax.errorbar(np.arange(6),agg['mean'],yerr=agg['std'],fmt='o-',color='#256980',lw=1.1,capsize=3,markersize=3.5)
    ax.plot(4,agg['mean'].iloc[4],'*',color='#B5672A',ms=12,label='Illustrative point')
    ax.set_xticks(np.arange(6),labels,fontsize=6.2,rotation=34,ha='right')
    ax.set_title(title,fontsize=10);ax.grid(axis='y',alpha=.15)
    ax.tick_params(axis='y',labelsize=8)
    if col!='test_rare_macro_f1':ax.axhline(0,lw=.8,color='#8795A3',ls='--')
axes[1].legend(frameon=False,fontsize=7,loc='lower right')
fig.text(.5,.015,r'Configuration labels: $\lambda$ / $\beta$ / $w_R$; bars show seed SD ($n=3$).',ha='center',fontsize=8)
fig.tight_layout(rect=(0,.04,1,1),w_pad=1.8);save(fig,'fig2_lambda_tradeoff')

fig,ax=plt.subplots(figsize=(10,3.1));ax.set_xlim(0,10);ax.set_ylim(0,3.1);ax.axis('off')
def box(x,y,w,h,title,body,color='#EDF3F7'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.04,rounding_size=0.09',linewidth=.8,edgecolor='#7E929F',facecolor=color))
    ax.text(x+w/2,y+h-.25,title,ha='center',va='top',weight='bold',fontsize=9,color='#193C4A')
    ax.text(x+w/2,y+h-.64,body,ha='center',va='top',fontsize=8.1,linespacing=1.45,color='#273B45')
def arrow(a,b):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=11,linewidth=1,color='#607886'))
box(.08,1.05,1.8,1.9,'Starting point','Medical classifier\n+ deletion request\n\nResNet-50 baseline')
box(2.24,1.05,1.8,1.9,'Fixed partitions','Lesion-disjoint\ntrain / val / test\n\nTrain: retain + forget')
box(4.40,1.05,2.35,1.9,'Evaluated updates','Approximate procedures\nRareCE / prototype penalty\n\nRetraining comparator')
box(7.11,1.05,2.8,1.9,'Joint diagnostic report','Rare and overall utility; RDSI\nRetraining distances\nForget predictions / confidence\nRetain–forget separability')
arrow((1.92,2.0),(2.19,2.0));arrow((4.08,2.0),(4.35,2.0));arrow((6.79,2.0),(7.06,2.0))
ax.add_patch(FancyBboxPatch((.10,.10),9.8,.62,boxstyle='round,pad=0.02,rounding_size=.07',facecolor='#FAF2E8',edgecolor='#BD9974',linewidth=.8))
ax.text(5,.41,'Interpretation: utility preservation and near-chance attack AUC do not establish valid deletion.',ha='center',va='center',fontsize=9,color='#71461C')
save(fig,'fig1_framework')
print('Saved three revised vector figures and 300-dpi PNGs:',out)
