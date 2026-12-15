"""Checks analysis/estimate.py on synthetic data (no study data): slopes against the dummy-variable
regression, and every WCR bootstrap replication against a brute-force re-estimation.

  python analysis/tests/test_estimate.py
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import estimate as E  # noqa: E402


def synth(seed=1, effect=0.0, n_cards=30, n_stacks=2, weeks=25):
    rng = np.random.default_rng(seed)
    rows = []
    for s in range(n_stacks):
        for c in range(n_cards):
            if rng.random() < 0.2:
                continue                                   # card absent from this stack
            seg, treated = c % 2, (c + s) % 7 == 0
            ce = rng.normal()
            for p in range(rng.integers(1, 4)):
                pe = rng.normal()
                for t in range(weeks):
                    if rng.random() < 0.15:
                        continue
                    post = float(treated and t >= 18)
                    lead = float(treated and 14 <= t < 18)
                    x2 = rng.normal() + 0.3 * ce
                    y = (ce + pe + 0.08 * t * (1 + seg + s) + effect * post + 0.05 * lead + 0.2 * x2
                         + rng.normal(0, 0.2) + 0.15 * ce * np.sin(t))
                    rows.append((s, c, f"{s}-{c}-{p}", f"{s}-{t}-{seg}", post, lead, x2, y))
    s, c, unit, cell, post, lead, x2, y = map(np.array, zip(*rows))
    npr = {}
    for si, ci, ui in zip(s, c, unit):
        npr.setdefault((si, ci), set()).add(ui)
    w = np.array([1 / len(npr[(si, ci)]) for si, ci in zip(s, c)])
    return s, c, unit, cell, np.column_stack([post, lead, x2]), y, w


def dummies(lab):
    u = np.unique(lab)
    return (lab[:, None] == u[None]).astype(float)


def brute(y, X, unit, cell, w, cl, v, restrict_col):
    """Dummy-variable WLS, CR1 t for column 0, and WCR draws for H0: beta_0 = 0."""
    Z = np.column_stack([X, dummies(unit), dummies(cell)])
    sw = np.sqrt(w)
    labs, cli = np.unique(cl, return_inverse=True)
    G = len(labs)

    def fit(yy, ZZ):
        return np.linalg.lstsq(ZZ * sw[:, None], yy * sw, rcond=None)[0]

    def tstat(yy):
        g = fit(yy, Z)
        uu = yy - Z @ g
        Ai = np.linalg.pinv((Z * w[:, None]).T @ Z)
        S = np.zeros((G, Z.shape[1]))
        for k in range(Z.shape[1]):
            S[:, k] = np.bincount(cli, weights=w * uu * Z[:, k], minlength=G)
        V = Ai @ S.T @ S @ Ai * G / (G - 1)
        return g, g[0] / np.sqrt(V[0, 0])

    Zr = np.delete(Z, restrict_col, axis=1)
    fr = Zr @ fit(y, Zr)
    ur = y - fr
    g, t0 = tstat(y)
    ts = np.array([tstat(fr + ur * vb[cli])[1] for vb in v])
    return g[:X.shape[1]], t0, ts


def poisson_check():
    """PPML with fixed effects against Newton's method on the full dummy-variable Poisson likelihood."""
    s, c, unit, cell, X, y, w = synth(seed=3, effect=0.0)
    rng = np.random.default_rng(5)
    lam = np.exp(0.5 + 0.3 * X[:, 0] - 0.1 * X[:, 1] + 0.2 * X[:, 2] + 0.02 * (np.char.str_len(unit.astype(str)) % 3))
    cnt = rng.poisson(lam).astype(float)
    keep = E.separation_keep(cnt, s, unit, cell)
    cnt, X, s, unit, cell, c = cnt[keep], X[keep], s[keep], unit[keep], cell[keep], c[keep]
    f = E.PoissonFit(cnt, X, ["post", "lead", "x2"], s, unit, cell, c)
    Z = np.column_stack([X, dummies(unit), dummies(cell)[:, 1:]])
    b = np.zeros(Z.shape[1])
    b[3:] = np.log(cnt.mean() + 1e-9) / 2
    for _ in range(100):
        mu = np.exp(Z @ b)
        step = np.linalg.lstsq((Z * mu[:, None]).T @ Z, Z.T @ (cnt - mu), rcond=None)[0]
        b += step
        if np.abs(step).max() < 1e-12:
            break
    d = np.abs(b[:3] - f.beta).max()
    sc = f.score_test("post", "ppml_demo", B=999)
    print(f"PPML: n {f.n}, iters {f.iters}; |slopes - dummy Newton| {d:.2e}; post {f.beta[0]:+.4f} "
          f"(se {f.se[0]:.4f}), score-bootstrap p {sc['p']:.3f}")
    return d < 1e-7


def main():
    ok = True
    for eff in (0.0, -0.2):
        s, c, unit, cell, X, y, w = synth(effect=eff)
        f = E.Fit(y, X, ["post", "lead", "x2"], s, unit, cell, w, c)
        v = f.draws("t", B=99)
        gb, t0, ts = brute(y, X, unit, cell, w, c, v, 0)
        obs, st = f._boot(f.R_of(["post"]), [0.0], v)
        d_b, d_t, d_s = np.abs(gb - f.beta).max(), abs(obs - t0), np.abs(st - ts).max()
        print(f"effect {eff}: n {f.n}, G {f.G}, stacks {f.n_stacks}; |slopes - dummies| {d_b:.2e}; "
              f"|t - brute| {d_t:.2e}; max |t* - brute t*| over 99 draws {d_s:.2e}")
        ok &= d_b < 1e-8 and d_t < 1e-6 and d_s < 1e-6
        f._v.clear()
        r = f.row("post", "demo")
        print(f"  post {r['beta']:+.4f}  se {r['se_cr1']:.4f}  p {r['p_two']:.4f}  ci95 "
              f"({r['ci95'][0]:+.4f}, {r['ci95'][1]:+.4f})  ci90 ({r['ci90'][0]:+.4f}, {r['ci90'][1]:+.4f})")
        print(f"  joint post+lead: {f.test(['post', 'lead'], 0.0, label='demo')}")
    ok &= poisson_check()
    print("ALL OK" if ok else "MISMATCH")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
