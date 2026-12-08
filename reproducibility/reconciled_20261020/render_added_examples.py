"""Exact analytic model curves, not hardware observations or MATLAB output.

Run verify_added_examples.py first. Vector PDF and editable-text SVG are
provisional master-survey figures, not journal-format certification.
"""
from pathlib import Path
import csv
import hashlib
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
checks = json.loads((ROOT/'added_examples_checks.json').read_text())
assert checks['status'] == 'PASS'
eta = np.linspace(0., 1., 101)
n = np.arange(41)
theta = np.pi/20
coherent = np.sin(n*theta/2)**2
stochastic = (1-np.cos(theta)**n)/2

def table(name, header, data):
    with (ROOT/name).open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f); w.writerow(header); w.writerows(data)

table('joint_state_curves.csv', ['eta','XX','ZZ','Bell_overlap','min_partial_transpose_eigenvalue'],
      zip(eta,eta,np.ones_like(eta),(1+eta)/2,-eta/2))
table('composition_curves.csv', ['uses_n','theta_rad','coherent_minus_probability','stochastic_minus_probability'],
      zip(n,np.full_like(n,theta,dtype=float),coherent,stochastic))
files=[]
def export(fig, name):
    for ext in ['pdf','svg','png']:
        path=ROOT/f'{name}.{ext}'
        fig.savefig(path, dpi=300, facecolor='white')
        files.append({'name':path.name,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
    plt.close(fig)

with plt.rc_context({'font.family':'DejaVu Sans','font.size':8,
                     'axes.titlesize':9,'axes.labelsize':8,
                     'legend.fontsize':7,'pdf.fonttype':42,'svg.fonttype':'none'}):
    fig, ax=plt.subplots(1,2,figsize=(6.7,2.9),layout='constrained')
    ax[0].plot(eta,eta,color='#0072B2',label=r'$\langle XX\rangle=\eta$',lw=1.8)
    ax[0].plot(eta,np.ones_like(eta),'--',color='#D55E00',label=r'$\langle ZZ\rangle=1$',lw=1.8)
    ax[0].set(xlim=(0,1),ylim=(-.05,1.12),xlabel=r'Coherence multiplier $\eta$',
              ylabel='Joint expectation (dimensionless)',title='a  Correlation is basis-dependent')
    ax[0].legend(loc='lower right',frameon=False)
    ax[1].plot(eta,-eta/2,color='#0072B2',lw=1.8,label=r'$\lambda_{\min}(\omega^{T_B})=-\eta/2$')
    ax[1].axhline(0,color='black',lw=.8,linestyle='--')
    ax[1].set(xlim=(0,1),ylim=(-.55,.06),xlabel=r'Coherence multiplier $\eta$',
              ylabel='Eigenvalue (dimensionless)',title='b  Joint entanglement witness')
    ax[1].legend(loc='lower left',frameon=False)
    for a in ax:
        a.spines[['top','right']].set_visible(False)
    export(fig,'fig_joint_state_preview')

    fig,ax=plt.subplots(figsize=(6.7,2.8),layout='constrained')
    ax.plot(n,coherent,'o-',color='#0072B2',lw=1.6,markersize=3,markevery=4,label='Fixed coherent rotation')
    ax.plot(n,stochastic,'s--',color='#D55E00',lw=1.6,markersize=3,markevery=4,label='Independent phase flips')
    ax.set(xlim=(0,40),ylim=(-.04,1.08),xlabel='Number of identical uses n',
           ylabel='X-minus outcome probability',title=r'Matched one-use probability, different composition: $\theta=\pi/20$')
    ax.legend(loc='upper right',frameon=False)
    ax.spines[['top','right']].set_visible(False)
    export(fig,'fig_composition_preview')

manifest={'status':'GENERATED_REQUIRES_VISUAL_REVIEW','matplotlib':matplotlib.__version__,
          'numpy':np.__version__,'model':'analytic finite-dimensional examples',
          'sampling':'none; uncertainty bars not applicable to deterministic curves',
          'matlab':'NOT_EXECUTED; these exported figures are Python previews',
          'dimensions_inches':{'joint_state':[6.7,2.9],'composition':[6.7,2.8]},
          'files':files,
          'accessible_description':{
              'joint_state':'Local states stay maximally mixed. ZZ correlation stays one even at the separable endpoint. XX increases with coherence; the minimum partial-transpose eigenvalue becomes negative.',
              'composition':'Both channels give the same X-minus probability after one use. At twenty uses the coherent probability reaches one while the stochastic probability is about 0.1097; the coherent curve returns to zero at forty uses.'}}
(ROOT/'added_figures_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print(json.dumps(manifest,indent=2))
