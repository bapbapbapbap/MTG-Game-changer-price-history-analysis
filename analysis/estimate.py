"""Estimator for phase E (PREREG 19, 22): weighted least squares with printing x stack and
week x stack x segment fixed effects, standard errors clustered by card, and the wild cluster restricted
(WCR) bootstrap with Webb six-point weights and 9,999 replications (MacKinnon & Webb 2017; Roodman,
MacKinnon, Nielsen & Webb 2019).

Nothing here is a modelling choice of its own: it is the machinery items 19 and 22 name.

How it works
- Fixed effects are removed exactly, stack by stack: demean within printing (D1, nested in card
  clusters), then project out the week-cell dummies (D2) through the Schur complement of the normal
  equations. By Frisch-Waugh-Lovell the slopes equal those of the dummy-variable regression.
- Weights w (item 16) are WLS weights everywhere: fixed-effect removal, slopes and scores.
- Cluster-robust variance: CR1 cluster factor G/(G-1). The same factor scales the bootstrap
  statistics, so it cancels from every bootstrap p-value and interval.
- WCR bootstrap of H0: R b = r. Residuals come from the restricted fit; each card cluster's residuals
  are multiplied by one Webb draw; the fixed effects and slopes are re-estimated and the statistic is
  recomputed with its own cluster-robust variance. Because the week-cell effects cross clusters, each
  replication's residuals must be re-projected; that term is linear in the draws, so it is precomputed
  per cluster pair (QU, QX). Every replication equals the dummy-variable WCR bootstrap exactly
  (checked against brute force in analysis/tests/test_estimate.py).
- p-values: Wald (q > 1) = share of bootstrap Wald >= observed. One coefficient: two-sided symmetric
  p = share of |t*| >= |t|; `less` (H0: R b >= r) = share of t* <= t; `greater` = share of t* >= t.
- Intervals by test inversion with one fixed set of draws: 95% from the symmetric two-sided test; 90%
  equal-tailed from the two one-sided tests at 5% each (the interval H3, H4b and H6b read, item 22).
- Draws: Webb six-point {±sqrt(1/2), ±1, ±sqrt(3/2)}, probability 1/6 each. Seed for analysis label L =
  first 16 hex digits of SHA-256("prereg-v1:<commit>:" + L) (DEVIATIONS, clarification 2026-12-13).

numpy only (pip install numpy).
"""
import hashlib
import math

import numpy as np

PREREG_COMMIT = "d19d24b1a42b8c00f54f224856320a56b4b59c72"
B_REPS = 9999                                           # item 22
WEBB = np.array([-math.sqrt(1.5), -1.0, -math.sqrt(0.5), math.sqrt(0.5), 1.0, math.sqrt(1.5)])


def seed_for(label):
    return int(hashlib.sha256(f"prereg-v1:{PREREG_COMMIT}:{label}".encode()).hexdigest()[:16], 16)


class _Stack:
    """Exact fixed-effect algebra for one stack: D1 = printing dummies (nested in card clusters),
    D2 = week-cell dummies (cross clusters)."""

    def __init__(self, unit, cell, w):
        self.u = np.unique(unit, return_inverse=True)[1]
        self.c = np.unique(cell, return_inverse=True)[1]
        self.w = w
        self.uw = np.bincount(self.u, weights=w)
        self.cw = np.bincount(self.c, weights=w)
        N = np.zeros((len(self.cw), len(self.uw)))
        np.add.at(N, (self.c, self.u), w)
        Gs = np.diag(self.cw) - (N / self.uw[None, :]) @ N.T          # D2' W M_D1 D2
        self.Ginv = np.linalg.pinv(Gs, hermitian=True)

    def within_unit(self, z):
        return z - (np.bincount(self.u, weights=self.w * z) / self.uw)[self.u]

    def resid(self, z):
        """M_D z: demean within printing, then remove the projection on M_D1 D2."""
        z1 = self.within_unit(z)
        a = self.Ginv @ np.bincount(self.c, weights=self.w * z1, minlength=len(self.cw))
        return z1 - self.within_unit(a[self.c])


class Fit:
    """y on X with printing x stack and week x stack x segment fixed effects (item 19), weights w,
    clusters by card. `stack`, `unit` (printing), `cell` (week x segment) and `cluster` are label
    arrays, one entry per row; fixed effects are always taken within stack."""

    def __init__(self, y, X, names, stack, unit, cell, w, cluster):
        y, w = np.asarray(y, float), np.asarray(w, float)
        X = np.asarray(X, float).reshape(len(y), -1)
        ok = np.isfinite(y) & np.isfinite(X).all(axis=1) & (w > 0)
        self.n_dropped_missing = int((~ok).sum())
        y, X, w = y[ok], X[ok], w[ok]

        def lab(a):
            a = np.asarray(a)[ok]
            return a.astype(str) if a.dtype == object else a

        stack, unit, cell = lab(stack), lab(unit), lab(cell)
        cl_labels, cl = np.unique(lab(cluster), return_inverse=True)
        self.names, self.n, self.G, self.cl_labels = list(names), len(y), len(cl_labels), cl_labels
        K, G = X.shape[1], len(cl_labels)

        Xt, yt, stacks = np.empty_like(X), np.empty_like(y), []
        for s in np.unique(stack):
            ix = np.flatnonzero(stack == s)
            st = _Stack(unit[ix], cell[ix], w[ix])
            yt[ix] = st.resid(y[ix])
            for j in range(K):
                Xt[ix, j] = st.resid(X[ix, j])
            stacks.append((ix, st))
        A = Xt.T @ (w[:, None] * Xt)
        if np.linalg.matrix_rank(A, tol=1e-10 * max(1.0, np.abs(A).max())) < K:
            dead = [n for n, c in zip(names, Xt.T) if float(np.abs(c).max()) < 1e-12]
            raise np.linalg.LinAlgError("regressors are collinear with the fixed effects or each other; "
                                        f"columns with no variation left: {dead}")
        self.Ainv = np.linalg.inv(A)
        self.beta = self.Ainv @ (Xt.T @ (w * yt))
        u = yt - Xt @ self.beta
        wu = w * u
        self.S = np.zeros((G, K))                       # per-cluster scores X_g' W_g u_g
        for j in range(K):
            self.S[:, j] = np.bincount(cl, weights=wu * Xt[:, j], minlength=G)
        self.H = np.zeros((G, K, K))                    # per-cluster X_g' W_g X_g
        wX = w[:, None] * Xt
        for j in range(K):
            for k in range(j, K):
                self.H[:, j, k] = self.H[:, k, j] = np.bincount(cl, weights=wX[:, j] * Xt[:, k], minlength=G)
        # Cross-cluster terms: Q_hg = X_h' W_h [P(z o 1_g)]_h, P = projection on M_D1 D2, for z = u_hat (QU)
        # and z = each column of X (QX). D1 parts vanish because printings are nested in clusters.
        self.QU = np.zeros((G, G, K))
        self.QX = np.zeros((G, G, K, K))
        for ix, st in stacks:
            g_loc, gi = np.unique(cl[ix], return_inverse=True)
            L = len(st.cw)
            E = np.zeros((len(g_loc), L, K))            # E_g = D2_g' W_g X_g
            np.add.at(E, (gi, st.c), wX[ix])
            eU = np.zeros((len(g_loc), L))              # D2_g' W_g u_g
            np.add.at(eU, (gi, st.c), wu[ix])
            GE = np.einsum("lm,gmj->glj", st.Ginv, E)
            GU = eU @ st.Ginv.T
            self.QU[np.ix_(g_loc, g_loc)] += np.einsum("hlk,gl->hgk", E, GU)
            self.QX[np.ix_(g_loc, g_loc)] += np.tensordot(E, GE, axes=([1], [1])).transpose(0, 2, 1, 3)
        self.cf = G / (G - 1)
        self.V = self.cf * self.Ainv @ (self.S.T @ self.S) @ self.Ainv
        self.se = np.sqrt(np.diag(self.V))
        nz = np.abs(X) > 0
        self.n_clusters_with_x = {nm: int(len(np.unique(cl[nz[:, j]]))) for j, nm in enumerate(names)}
        self.n_stacks = len(stacks)
        self._v = {}

    # ------------------------------------------------------------------ helpers
    def R_of(self, terms):
        """Restriction matrix selecting `terms` (names), one row each."""
        R = np.zeros((len(terms), len(self.names)))
        for i, t in enumerate(terms):
            R[i, self.names.index(t)] = 1.0
        return R

    def draws(self, label, B=B_REPS):
        if label not in self._v:
            rng = np.random.default_rng(seed_for(label))
            self._v[label] = WEBB[rng.integers(0, 6, size=(B, self.G))]
        return self._v[label]

    def coef(self, term):
        j = self.names.index(term)
        return float(self.beta[j]), float(self.se[j])

    # ------------------------------------------------------------------ WCR bootstrap
    def _boot(self, R, r, v, chunk=250):
        """Observed statistic and bootstrap statistics for H0: R b = r. q = 1 -> t, else Wald."""
        R, r = np.atleast_2d(R), np.atleast_1d(np.asarray(r, float))
        q = R.shape[0]
        Ainv, b = self.Ainv, self.beta
        RAR = R @ Ainv @ R.T
        d_hat = R @ b - r
        shift = Ainv @ R.T @ np.linalg.solve(RAR, d_hat)          # b_hat - b_restricted
        Sr = self.S + np.einsum("gkl,l->gk", self.H, shift)       # restricted-residual scores
        M = R @ Ainv
        a = Sr @ M.T                                              # G x q
        Bm = np.einsum("qk,gkl->gql", M, self.H)                  # G x q x K
        MQ = (self.QU + np.einsum("hgkj,j->hgk", self.QX, shift)) @ M.T   # G x G x q
        Vobs = self.cf * (M @ (self.S.T @ self.S) @ M.T)
        if q == 1:
            obs = float(d_hat[0] / math.sqrt(Vobs[0, 0]))
        else:
            obs = float(d_hat @ np.linalg.solve(Vobs, d_hat))
        out = np.empty(v.shape[0])
        for s in range(0, v.shape[0], chunk):
            vb = v[s:s + chunk]
            delta = (vb @ Sr) @ Ainv                              # b* - b_restricted (Ainv symmetric)
            num = delta @ R.T                                     # b x q
            c = (vb[:, :, None] * a[None] - np.einsum("bg,hgq->bhq", vb, MQ)
                 - np.einsum("gql,bl->bgq", Bm, delta))
            Vq = self.cf * np.einsum("bgq,bgp->bqp", c, c)
            if q == 1:
                out[s:s + chunk] = num[:, 0] / np.sqrt(Vq[:, 0, 0])
            else:
                out[s:s + chunk] = np.einsum("bq,bq->b", num, np.linalg.solve(Vq, num[:, :, None])[:, :, 0])
        return obs, out

    def test(self, terms, r=0.0, kind="two", label="test", R=None):
        """WCR bootstrap p-value. `terms`: names (a Wald test if more than one), or pass R directly.
        kind: 'two' (symmetric), 'less' (H0: Rb >= r), 'greater' (H0: Rb <= r); Wald when q > 1."""
        R = self.R_of(terms) if R is None else np.atleast_2d(R)
        r = np.broadcast_to(np.asarray(r, float), (R.shape[0],))
        obs, st = self._boot(R, r, self.draws(label))
        if R.shape[0] > 1:
            return {"stat": obs, "p": float(np.mean(st >= obs)), "q": R.shape[0], "kind": "wald"}
        p = {"two": np.mean(np.abs(st) >= abs(obs)), "less": np.mean(st <= obs),
             "greater": np.mean(st >= obs)}[kind]
        return {"stat": obs, "p": float(p), "q": 1, "kind": kind}

    def _invert(self, term, kind, alpha, side, label):
        """Edge of {theta: p(theta) > alpha} on `side` ('lo'/'hi'), by bracketing then bisection."""
        b, se = self.coef(term)
        sgn = -1 if side == "lo" else 1

        def p(theta):
            return self.test([term], theta, kind, label)["p"]

        inside, step = b, max(se, 1e-8)
        outside = b + sgn * step
        k = 0
        while p(outside) > alpha:
            inside, step = outside, step * 2
            outside = b + sgn * step
            k += 1
            if k > 40:
                return float("inf") * sgn
        for _ in range(60):
            mid = (inside + outside) / 2
            if p(mid) > alpha:
                inside = mid
            else:
                outside = mid
            if abs(outside - inside) < 1e-6 * max(se, 1e-8):
                break
        return (inside + outside) / 2

    def ci95(self, term, label):
        """95% interval: inversion of the symmetric two-sided WCR test."""
        return (self._invert(term, "two", 0.05, "lo", label), self._invert(term, "two", 0.05, "hi", label))

    def ci90(self, term, label):
        """90% equal-tailed interval: inversion of the two one-sided WCR tests at 5% each."""
        return (self._invert(term, "greater", 0.05, "lo", label), self._invert(term, "less", 0.05, "hi", label))

    def row(self, term, label, ci=("95", "90")):
        b, se = self.coef(term)
        out = {"term": term, "beta": b, "se_cr1": se, "p_two": self.test([term], 0.0, "two", label)["p"],
               "clusters_with_term": self.n_clusters_with_x[term]}
        if "95" in ci:
            out["ci95"] = self.ci95(term, label)
        if "90" in ci:
            out["ci90"] = self.ci90(term, label)
        return out
