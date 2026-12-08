"""Independent matrix checks for two established-theory worked examples.

Numerical checks do not prove general theorems, novelty, or hardware validity.
Run with Python and NumPy; no network, data download, or random sampling.
"""
from pathlib import Path
import hashlib
import json
import platform
import numpy as np

ROOT = Path(__file__).resolve().parent
I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1., -1.]).astype(complex)
plus = np.array([1, 1], dtype=complex) / np.sqrt(2)
minus = np.array([1, -1], dtype=complex) / np.sqrt(2)
rho_plus = np.outer(plus, plus.conj())
bell = np.array([1, 0, 0, 1], dtype=complex) / np.sqrt(2)
bell_rho = np.outer(bell, bell.conj())
IZ = np.kron(I, Z)
checks = []

def check(name, actual, expected):
    err = float(np.max(np.abs(np.asarray(actual) - np.asarray(expected))))
    checks.append((name, err))
    assert err < 1e-11, (name, err)

for eta in np.linspace(0, 1, 101):
    w = (1 + eta) / 2 * bell_rho + (1 - eta) / 2 * IZ @ bell_rho @ IZ
    t = w.reshape(2, 2, 2, 2)
    check('marginal A', np.trace(t, axis1=1, axis2=3), I / 2)
    check('marginal B', np.trace(t, axis1=0, axis2=2), I / 2)
    pt = t.transpose(0, 3, 2, 1).reshape(4, 4)
    check('partial transpose spectrum', np.linalg.eigvalsh(pt),
          np.sort([.5, .5, eta / 2, -eta / 2]))
    check('XX expectation', np.trace(w @ np.kron(X, X)), eta)
    check('ZZ expectation', np.trace(w @ np.kron(Z, Z)), 1)
    check('Bell overlap', bell.conj() @ w @ bell, (1 + eta) / 2)
    check('state trace', np.trace(w), 1)
    assert np.linalg.eigvalsh(w).min() > -1e-11

# Negative control: XX=1 is not an entanglement certificate for an unknown state.
product = np.kron(rho_plus, rho_plus)
check('product state XX negative control', np.trace(product @ np.kron(X, X)), 1)
assert np.linalg.eigvalsh(product.reshape(2, 2, 2, 2)
                         .transpose(0, 3, 2, 1).reshape(4, 4)).min() > -1e-11

angles = np.r_[np.linspace(-np.pi, np.pi, 65), 0., np.pi / 20, 1e-5]
for theta in angles:
    U = np.diag(np.exp(-.5j * theta * np.array([1, -1])))
    p = np.sin(theta / 2)**2
    a, b = rho_plus.copy(), rho_plus.copy()
    for n in range(101):
        check('coherent sequence', minus.conj() @ a @ minus, np.sin(n * theta / 2)**2)
        check('stochastic sequence', minus.conj() @ b @ minus,
              (1 - np.cos(theta)**n) / 2)
        check('coherent trace', np.trace(a), 1)
        check('stochastic trace', np.trace(b), 1)
        if n == 1:
            check('matched single-use probability', minus.conj() @ (a - b) @ minus, 0)
            check('one-use Y coherent', np.trace(a @ Y), np.sin(theta))
            check('one-use Y stochastic', np.trace(b @ Y), 0)
        a = U @ a @ U.conj().T
        b = (1 - p) * b + p * Z @ b @ Z

theta = np.pi / 20
out = {
    'status': 'PASS',
    'scope': 'Finite numerical checks of explicitly stated analytic examples only',
    'python': platform.python_version(), 'numpy': np.__version__,
    'checks': len(checks), 'tolerance': 1e-11,
    'max_absolute_residual': max(e for _, e in checks),
    'eta_grid_size': 101, 'angles_tested': len(angles), 'n_grid': [0, 100],
    'example': {'theta': float(theta), 'n': 20,
                'single_use': float(np.sin(theta / 2)**2),
                'coherent_20': float(np.sin(20 * theta / 2)**2),
                'stochastic_20': float((1 - np.cos(theta)**20) / 2)},
    'negative_controls': ['A separable product state can have XX expectation 1',
                          'Equal one-use X statistics do not identify a channel'],
    'matlab_execution': 'NOT_EXECUTED',
    'not_established': ['hardware performance', 'new theorem', 'survey novelty',
                        'complete manuscript correctness', 'submission readiness'],
    'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
}
(ROOT / 'added_examples_checks.json').write_text(json.dumps(out, indent=2), encoding='utf-8')
print(json.dumps(out, indent=2))
