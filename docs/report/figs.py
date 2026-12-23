import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
plt.rcParams.update({'font.family':'serif','font.serif':['STIXGeneral'],'mathtext.fontset':'stix','font.size':9,'axes.spines.top':False,'axes.spines.right':False,
 'axes.edgecolor':'#666666','axes.labelcolor':'#191919','xtick.color':'#666666','ytick.color':'#666666','axes.grid':True,'grid.color':'#e6e6e6','grid.linewidth':0.6,'axes.axisbelow':True})
BLUE,ORANGE,INK='#257de0','#f47230','#191919'
fig,axs=plt.subplots(1,2,figsize=(4.4,2.3))
x=np.arange(3); w=0.36
data={'mAP50':([0.940,0.940,0.941],[0.758,0.718,0.729]),'Tray verdict agreement':([1.000,0.975,0.988],[0.968,0.944,0.952])}
for ax,(k,(orig,grp)) in zip(axs,data.items()):
    b1=ax.bar(x-w/2-0.01,orig,w,color=ORANGE,label='original (leaky) split, 81 test trays')
    b2=ax.bar(x+w/2+0.01,grp,w,color=BLUE,label='grouped split (ours), 125 test trays')
    ax.set_xticks(x,['seed 0','seed 1','seed 2']); ax.set_title(k,fontsize=9,color=INK); ax.set_ylim(0,1.1); ax.grid(axis='x',visible=False)
h,l=axs[0].get_legend_handles_labels(); fig.tight_layout(rect=(0,0.17,1,1)); fig.legend(h,l,loc='lower center',ncol=1,frameon=False,fontsize=8); fig.savefig('leak.pdf',bbox_inches='tight')
names=['baseline','+ augmentation','+ wider scale','+ external photos']
mAP=[0.735,0.776,0.694,0.701]; mAPsd=[0.021,0.011,0.037,0.031]
ff=[0.100,0.138,0.138,0.333]; ffsd=[0.022,0.022,0.093,0.039]
fig,axs=plt.subplots(1,2,figsize=(5.5,2.2),sharey=True)
y=np.arange(4)[::-1]
for ax,vals,sds,t,lim in ((axs[0],mAP,mAPsd,'Test mAP50 (higher is better)',(0.6,0.82)),(axs[1],ff,ffsd,'Test wrong-FAIL rate (lower is better)',(0,0.42))):
    ax.errorbar(vals,y,xerr=sds,fmt='o',color=BLUE,ecolor='#9dc8f7',elinewidth=2,capsize=0,ms=5)
    ax.axvline(vals[0],color='#bbbbbb',lw=0.8,ls='--',zorder=0)
    for v,yy in zip(vals,y): ax.text(v,yy+0.22,f'{v:.3f}',ha='center',fontsize=7,color=INK)
    ax.set_xlim(*lim); ax.set_title(t,fontsize=9,color=INK); ax.grid(axis='y',visible=False)
axs[0].set_yticks(y,names); axs[0].set_ylim(-0.6,3.7)
fig.tight_layout(); fig.savefig('variants.pdf',bbox_inches='tight')
