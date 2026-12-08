"""Independent matrix checks and Python preview; not a MATLAB execution.
Run: python verify_state_channel.py
Outputs are written alongside this script. No downloads, hardware or sampling.
"""
from pathlib import Path
import csv
import json
import platform
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
TOL = 1e-12
I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1, -1]).astype(complex)
P0, P1 = np.diag([1., 0.]), np.diag([0., 1.])
PP, PM = (I + X)/2, (I - X)/2
metrics = {}
checks = 0

def near(name, actual, expected, tol=TOL):
    global checks
    err = float(np.max(np.abs(np.asarray(actual)-np.asarray(expected))))
    metrics[name] = max(metrics.get(name, 0.), err)
    checks += 1
    if not np.isfinite(err) or err > tol:
        raise AssertionError(f'{name}: {err} > {tol}')

def rho(r):
    return (I+r[0]*X+r[1]*Y+r[2]*Z)/2

def kraus(g):
    if not 0 <= g <= 1:
        raise ValueError('gamma must be in [0,1]')
    return (np.diag([1., np.sqrt(1-g)]),
            np.array([[0., np.sqrt(g)], [0., 0.]]))

def channel(a, g):
    return sum(k @ a @ k.conj().T for k in kraus(g))

def choi(fn):
    out = np.zeros((4,4), complex)
    for i in range(2):
        for j in range(2):
            e = np.zeros((2,2), complex)
            e[i,j] = 1
            out += np.kron(e, fn(e))
    return out

def distance(a,b):
    # Singular values, independent of the Bloch-vector analytic formula.
    return float(np.linalg.svd(a-b, compute_uv=False).sum()/2)

grid = np.linspace(0,1,101)
rng = np.random.default_rng(20261017)
raw = rng.normal(size=(200,3))
raw /= np.linalg.norm(raw, axis=1)[:,None]
states = np.vstack([np.zeros(3), np.eye(3), -np.eye(3), raw,
                    raw * rng.random((200,1))**(1/3)])
curves = []
for g in grid:
    ks = kraus(g)
    near('kraus_completeness', sum(k.conj().T@k for k in ks), I)
    J = choi(lambda a: channel(a,g))
    near('choi_hermitian',J,J.conj().T)
    near('choi_partial_trace',np.trace(J.reshape(2,2,2,2),axis1=1,axis2=3),I)
    near('choi_spectrum',np.linalg.eigvalsh(J/2),[0,0,g/2,1-g/2])
    vectors = [k.T.reshape(-1) for k in ks]  # input-first vectorization
    near('choi_kraus_factorization',J,sum(np.outer(v,v.conj()) for v in vectors))
    for r in states:
        a = rho(r)
        near('bloch_spectrum', np.linalg.eigvalsh(a),
             [(1-np.linalg.norm(r))/2,(1+np.linalg.norm(r))/2])
        b = channel(a,g)
        rp = [np.sqrt(1-g)*r[0],np.sqrt(1-g)*r[1],(1-g)*r[2]+g]
        near('bloch_channel_equivalence', b, rho(rp))
        near('state_trace',np.trace(b),1)
        near('state_positivity_violation',min(0,float(np.linalg.eigvalsh(b).min())),0)
    out = channel(PP,g)
    px = float(np.trace(PP@out).real)
    pz = float(np.trace(P1@out).real)
    dx = distance(channel(PP,g),channel(PM,g))
    dz = distance(channel(P0,g),channel(P1,g))
    near('born_x',px,(1+np.sqrt(1-g))/2)
    near('born_z',pz,(1-g)/2)
    near('trace_distance_x',dx,np.sqrt(1-g))
    near('trace_distance_z',dz,1-g)
    curves.append([g,px,pz,dx,dz])
near('identity_endpoint',channel(rho([.2,.3,-.4]),0),rho([.2,.3,-.4]))
near('reset_endpoint',channel(rho([.2,.3,-.4]),1),P0)
Ctranspose = choi(lambda a:a.T)/2
near('transpose_negative_control', np.linalg.eigvalsh(Ctranspose),[-.5,.5,.5,.5])
near('transpose_bloch_reflection',rho([.2,.3,-.4]).T,rho([.2,-.3,-.4]))
bell = np.array([1,0,0,1])/np.sqrt(2)
partial_transpose = np.outer(bell,bell).reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
near('bell_partial_transpose',partial_transpose,Ctranspose)
for bad in [-.01,1.01]:
    try:
        kraus(bad)
    except ValueError:
        checks += 1
    else:
        raise AssertionError('invalid gamma accepted')

def save_csv(name,header,data):
    with (ROOT/name).open('w',newline='',encoding='utf-8') as f:
        writer=csv.writer(f)
        writer.writerow(header)
        writer.writerows(data)

curves=np.asarray(curves)
save_csv('state_channel_curves.csv',['gamma','p_X_plus','p_Z_one','D_x','D_z'],curves)
gstar=.55
theta=np.linspace(0,2*np.pi,361)
gx,gz=np.cos(theta),np.sin(theta)
ox,oz=np.sqrt(1-gstar)*gx,(1-gstar)*gz+gstar
save_csv('state_channel_geometry.csv',['theta','input_rx','input_rz','output_rx','output_rz'],zip(theta,gx,gz,ox,oz))
ev=np.linalg.eigvalsh(choi(lambda a:channel(a,gstar))/2)
evt=np.linalg.eigvalsh(Ctranspose)
save_csv('state_channel_spectrum.csv',['ordered_index','amplitude_damping','transpose'],zip(range(1,5),ev,evt))

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'axes.labelsize':8,
                     'axes.titlesize':9,'legend.fontsize':7,'pdf.fonttype':42,
                     'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False})
blue,orange='#0072B2','#D55E00'
fig,axs=plt.subplots(2,2,figsize=(7.1,5.7),layout='constrained')
a=axs[0,0]
a.plot(gx,gz,color=blue,label='Input boundary')
a.plot(ox,oz,color=orange,ls='--',label='Damped boundary')
for t in np.linspace(0,2*np.pi,8,endpoint=False):
    x,z=np.cos(t),np.sin(t)
    a.annotate('',xy=(np.sqrt(1-gstar)*x,(1-gstar)*z+gstar),xytext=(x,z),
               arrowprops={'arrowstyle':'->','color':'0.55','lw':.65})
a.set(xlabel=r'$r_x$',ylabel=r'$r_z$',xlim=(-1.12,1.12),ylim=(-1.12,1.12),
      title=r'(a) Bloch section: $r_y=0$, $\gamma=0.55$')
a.set_aspect('equal')
a.legend(loc='center', bbox_to_anchor=(0.5, 0.70), frameon=False)
a=axs[0,1]
a.axhline(0,color='0.5',lw=.8)
a.plot(np.arange(1,5)-.045,ev,'o',color=blue,label='Amplitude damping')
a.plot(np.arange(1,5)+.045,evt,'s',color=orange,label='Transpose (non-CP)')
a.set(xlabel='Ordered eigenvalue index',ylabel=r'Eigenvalue of $C=J/2$',
      title='(b) Reference-system validity',xticks=range(1,5),ylim=(-.65,.9))
a.legend(frameon=False,loc='upper left')
for ax,cols,title,ylabel,labels in [
    (axs[1,0],(1,2),r'(c) Measurement choice: fixed $|+\rangle$ input','Probability',
     (r'$p_{X+}$',r'$p_{Z1}$')),
    (axs[1,1],(3,4),'(d) Input-pair dependence','Trace distance',
     (r'$D_x$: $|+\rangle,|-\rangle$',r'$D_z$: $|0\rangle,|1\rangle$'))]:
    for col,c,ls,m,label in zip(cols,(blue,orange),('-','--'),('o','s'),labels):
        ax.plot(grid,curves[:,col],color=c,ls=ls,marker=m,markevery=20,ms=3,label=label)
    ax.set(xlabel=r'Decay probability $\gamma$',ylabel=ylabel,title=title,xlim=(0,1),ylim=(-.03,1.05))
    ax.legend(frameon=False)
for ext in ('pdf','svg','png'):
    fig.savefig(ROOT/f'fig_state_channel_preview.{ext}',dpi=300)
plt.close(fig)
result={'status':'PASS','scope':'finite-dimensional worked-example checks only',
        'checks_executed':checks,'gamma_grid_points':len(grid),'bloch_test_states':len(states),
        'seed':20261017,'tolerance':TOL,'maximum_errors':metrics,
        'python':platform.python_version(),'numpy':np.__version__,'matplotlib':matplotlib.__version__,
        'matlab_execution':'NOT_EXECUTED','hardware_data':False,'novelty_test':False}
(ROOT/'numeric_checks.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
