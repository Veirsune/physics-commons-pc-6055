"""Render vector masters from calculated CSV files. All labels in DejaVu Sans."""
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import CubicSpline
from matplotlib.ticker import MultipleLocator, AutoMinorLocator
mpl.rcParams.update({
    'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','font.size':9,
    'axes.labelsize':9,'axes.titlesize':9.5,'axes.linewidth':.65,
    'axes.edgecolor':'#363a40','text.color':'#22262a','axes.labelcolor':'#22262a',
    'axes.unicode_minus':True,'axes.titlepad':8,
    'xtick.labelsize':8,'ytick.labelsize':8,'xtick.direction':'in','ytick.direction':'in',
    'xtick.top':True,'ytick.right':True,'xtick.major.size':3.2,'ytick.major.size':3.2,
    'xtick.minor.size':1.8,'ytick.minor.size':1.8,'legend.frameon':False,
    'legend.fontsize':8,'legend.handlelength':2.3,'legend.handletextpad':.65,
    'lines.linewidth':1.45,'pdf.fonttype':42,'ps.fonttype':42,'svg.hashsalt':'pc116',
    'savefig.dpi':450,'savefig.facecolor':'white'})
blue,orange,grey='#0072B2','#D55E00','#5E6870'
def read(f):return np.genfromtxt('results/'+f+'.csv',delimiter=',',names=True)
def make():
    fig,axs=plt.subplots(1,2,figsize=(7.24,2.91))
    fig.subplots_adjust(left=.087,right=.986,bottom=.19,top=.865,wspace=.29)
    return fig,axs
def save(fig,stem):
    for fmt in ('pdf','png','svg'):
        fig.savefig('results/'+stem+'.'+fmt,metadata={'Creator':'PC-116'} if fmt!='png' else None)
    plt.close(fig)
def title(ax,letter,label):
    ax.set_title(r'$\mathbf{('+letter+')}$  '+label,loc='left')
def curves():
    fig,(left,right)=make()
    title(left,'a','Resonant power')
    title(right,'b','Finite resolution')
    spec=read('spectrum');bins=read('logbins')
    N=326*np.pi
    for ax in [left,right]:
        ax.axhline(0,ls='-',c='#b2bac0',lw=.75,zorder=0)
        ax.set_ylim(-12,13)
        ax.yaxis.set_major_locator(MultipleLocator(5))
        ax.yaxis.set_minor_locator(AutoMinorLocator(2))
        ax.xaxis.set_minor_locator(AutoMinorLocator(2))
    for sgn,name,c,style in [(1,'Tplus',blue,'-'),(-1,'Tminus',orange,(0,(4,2)))]:
        s=spec['s'];T=spec[name]
        left.plot(s,(T-1)*100,color=c,ls=style,label=r'$+$' if sgn>0 else r'$-$')
        # Integrate a spline in ln k only for the connecting curves.
        F=CubicSpline(np.log1p(s/N)/.01,100*(T-1)).antiderivative()
        W=np.linspace(.0001,1,501)
        right.plot(W,(F(W/2)-F(-W/2))/W,color=c,ls=style)
        sub=bins[(bins['n']==326)&(bins['A']*sgn>0)]
        right.plot(sub['width_logk'],100*(sub['mean_T']-1),ls='none',marker='o' if sgn>0 else 's',
                   mec=c,mfc='white',ms=3.8,mew=1.)
    left.set(xlim=(-6.5,6.5),xlabel=r'Detuning  $\lambda-N$',ylabel=r'Power shift  $T-1$  (%)')
    left.legend(loc='upper left',borderaxespad=.55)
    right.set(xlim=(-.025,1.04),xlabel=r'Bin width  $\Delta\ln k$',ylabel=r'Mean shift  $\overline{T}-1$  (%)')
    save(fig,'resolution')
def budget():
    fig,(left,right)=make()
    title(left,'a','Peak height')
    title(right,'b','Excitation cost')
    c=read('centers');c=c[c['A']>0]
    s=read('scaled')
    left.loglog(c['N'],100*(c['T']-1),'s--',color=orange,ms=3.7,mfc='white',label=r'Fixed amplitude')
    left.loglog(s['N'],100*(s['T']-1),'o-',color=blue,ms=4,mfc='white',label=r'$N^{-1/2}$ amplitude')
    left.set_ylim(.019,30)
    left.set_ylabel(r'Peak shift  $T(N)-1$  (%)')
    left.legend(loc='center right',borderaxespad=.65)
    right.axhspan(.10,.125,fc='#EEEEEE')
    right.axhline(.10,color=grey,ls='-',lw=.8)
    right.axhline(.08,color=grey,ls=(0,(4,2)),lw=.9)
    right.semilogx(s['N'],s['cost'],'o-',ms=4,mfc='white',color=blue)
    right.text(27,.109,'Budget  0.10',color=grey,fontsize=8)
    right.text(27,.0825,'Limit  0.08',color=grey,fontsize=8)
    right.set_ylim(0,.125)
    right.set_ylabel(r'$\rho_{\mathrm{occ}}/(\epsilon M_{\mathrm{Pl}}^2 H^2)$')
    right.yaxis.set_major_locator(MultipleLocator(.02))
    right.yaxis.set_minor_locator(MultipleLocator(.01))
    for ax in (left,right):
        ax.set_xlim(20,12500)
        ax.set_xlabel(r'Central scale ratio  $N$')
    save(fig,'energy')
curves()
budget()

def slices():
    fig,(left,right)=make()
    title(left,'a','Energy across time')
    title(right,'b','Largest cost in the scan')
    u=read('timeline')
    import csv
    with open('results/slices.csv') as f:
        rows=list(csv.DictReader(f))
    for key,c,style,m,label in [('single',orange,'--','s','Single-slice tuning'),
                                ('moving',blue,'-','o','Moving-slice tuning')]:
        sub=[r for r in rows if r['family']==key]
        left.plot(u['Y_minus_N'],u[key],color=c,ls=style,label=label)
        right.semilogx([float(r['N']) for r in sub],[float(r['scan_max']) for r in sub],
                     color=c,ls=style,marker=m,ms=3.8,mfc='white')
    for ax in [left,right]:
        ax.axhline(.10,ls=':',lw=1,color=grey,zorder=0)
        ax.set_ylabel(r'Occupation cost  $\mathcal{B}$')
        ax.yaxis.set_minor_locator(AutoMinorLocator(2))
    left.set(xlabel=r'Slice offset  $Y-N$',xlim=(-4,12),ylim=(0,.32))
    left.xaxis.set_major_locator(MultipleLocator(4))
    left.xaxis.set_minor_locator(AutoMinorLocator(4))
    left.legend(loc='upper right',borderaxespad=.4)
    left.text(-3.75,.107,'Budget',fontsize=7.5,color=grey)
    right.set(xlabel=r'Central scale ratio  $N$',xlim=(171,12000),ylim=(0,.55))
    right.text(3900,.116,'Budget',fontsize=7.5,color=grey)
    save(fig,'slices')
slices()
