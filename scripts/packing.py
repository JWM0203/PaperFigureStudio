"""Seeded, polydisperse packing inside films. Right-handed XYZ, Z up."""

import math

import numpy as np
from scipy.spatial import ConvexHull, HalfspaceIntersection, cKDTree
from scipy.spatial.transform import Rotation
from scipy.special import logsumexp


def frame(cfg):
    a, e = np.deg2rad(cfg["angles"])
    ca, sa, ce, se = np.cos(a), np.sin(a), np.cos(e), np.sin(e)
    return np.array([[ca, sa, 0.0], [sa * se, -ca * se, -ce], [sa * ce, -ca * ce, se]])


def norm(x):
    return np.linalg.norm(x, axis=-1, keepdims=True)


def unit(x):
    return x / np.maximum(1.0e-12, norm(x))


def grain_planes(rng, n=16):
    k = np.arange(n)
    a = k * math.pi * (3 - math.sqrt(5))
    z = 1 - (k + 0.5) * 2 / n
    b = np.sqrt(1 - z * z)
    N = np.stack((np.cos(a) * b, np.sin(a) * b, z), axis=1)
    N = unit(Rotation.random(random_state=rng).apply(N) + rng.normal(0, 0.066, (n, 3)))
    d = rng.uniform(0.90, 1.07, n)
    verts = HalfspaceIntersection(np.column_stack((N, -d)), np.zeros(3)).intersections
    return N, d, verts


def radial_mesh(N, d, s, c, soft=0.052, samples=11200):
    # Smooth convex polycrystal. Common log-sum-exp level surface, analytic normals.
    k = np.arange(samples)
    z = 1.0 - (k + 0.5) * 2 / samples
    a = k * np.pi * (3 - np.sqrt(5))
    D = np.column_stack((np.cos(a) * np.sqrt(1 - z * z), np.sin(a) * np.sqrt(1 - z * z), z))
    faces = ConvexHull(D).simplices.copy()
    v0, v1, v2 = D[faces].transpose(1, 0, 2)
    inv = (np.cross(v1 - v0, v2 - v0) * v0).sum(axis=1) < 0.0
    faces[inv] = faces[inv][:, [1, 0, 2]]
    dn = D @ N.T
    r = 1 / np.max(dn / d, axis=1, keepdims=True)
    for _ in range(6):
        h = (dn * r - d) / soft
        f = logsumexp(h, axis=1, keepdims=True)
        p = np.exp(h - f)
        r -= soft * f / (dn * p).sum(axis=1, keepdims=True)
    return (D * r * s + c).astype("f"), faces.astype("uint32"), unit(p @ N).astype("f")


def grains(cfg):
    rng = np.random.default_rng(cfg["seed"] + 71)
    result = []
    for x, y, z, size in cfg.get("grains", []):
        c = np.array([x, y, z], float)
        N, d, V = grain_planes(rng, 17 + len(result) % 4)
        if size <= 0:
            raise ValueError("Positive grain radius required")
        result.append((c, N, d * size, size, V * size))
    return result


def obstacles(p, gs, rad):
    """Lower bound on distance to each grain via its supporting planes."""
    if not gs:
        return np.zeros_like(p), np.full(len(p), np.inf)
    disp = np.zeros_like(p)
    near = np.full(len(p), np.inf)
    for c, N, d, s, V in gs:
        idx = np.flatnonzero(((p - c) ** 2).sum(1) < (norm(V).max() + rad.max() * 2 + 3) ** 2)
        q = (p[idx] - c) @ N.T - d
        k = q.argmax(1)
        v = q[np.arange(len(idx)), k]
        near[idx] = np.minimum(near[idx], v - rad[idx])
        disp[idx] += N[k] * np.maximum(0.0, rad[idx] - v)[:, None]
    return disp, near


def pack(cfg, gs):
    # Polydisperse soft-sphere compression (random seeds, gradual inflation,
    # simultaneous position correction and exact final radius projection).
    rng = np.random.default_rng(cfg["seed"])
    n = cfg["count"]
    lo = np.array([0.0, 0.0, cfg["bounds"][0]])
    hi = np.array([cfg["W"], cfg["D"], cfg["bounds"][1]])
    mean = cfg["mean_radius"]
    r = mean * (1 + cfg["std"] * np.clip(rng.standard_normal(n), -1.9, 1.85))
    accepted = []
    if not (1 <= n <= 50000 and mean > 0 and 0 <= cfg["std"] < 0.22 and 2 * r.max() < min(hi - lo)):
        raise ValueError("Check count, size, polydispersity and the narrowest bed dimension.")
    for _ in range(100):
        if len(accepted) >= n:
            break
        pts = rng.uniform(lo + mean * 0.60, hi - mean * 0.60, (n, 3))
        gap = obstacles(pts, gs, np.full(n, mean * 0.45))[1]
        accepted.extend(pts[gap > 0].tolist())
    if len(accepted) < n:
        raise ValueError("No free volume for packing.")
    p = np.array(accepted[:n])
    vel = np.zeros_like(p)
    r0 = r.copy()
    # The small pre-load encourages real contacts with the two collector planes.
    for it in range(1850):
        f = 0.52 + 0.48 * min(1, it / 520) ** 0.64
        radii = r0 * f
        if it % 4 == 0:
            pairs = cKDTree(p).query_pairs(2 * radii.max() + mean * 0.48, output_type="ndarray")
            u, v = pairs.T
        dv = p[u] - p[v]
        ll = (dv * dv).sum(1)
        ss = radii[u] + radii[v]
        w = ll < ss * ss
        a, b = u[w], v[w]
        lens = np.sqrt(ll[w])
        move = dv[w] * ((ss[w] - lens) / np.maximum(lens, 1e-9))[:, None]
        delta = np.column_stack(
            [
                np.bincount(a, weights=col, minlength=n) - np.bincount(b, weights=col, minlength=n)
                for col in move.T
            ]
        )
        obs, gap = obstacles(p, gs, radii)
        momentum = 0.63 if it < 520 else 0.82
        vel = momentum * vel + 0.25 * delta + 0.40 * obs
        vel *= np.minimum(1.0, mean * 0.07 / (norm(vel) + 1e-12))
        old = p
        p = np.clip(p + vel, lo + radii[:, None], hi - radii[:, None])
        vel = p - old
        if it >= 540 and max((ss[w] - lens).max(initial=0), -gap.min()) < 0.002:
            break
    # At convergence resolve residual errors using the minimum over all incident
    # pair constraints. The retained gap is far below a final output pixel.
    i, j = cKDTree(p).query_pairs(r0.max() * 2 + 2, output_type="ndarray").T
    spacing = norm(p[i] - p[j]).ravel()
    overlap = np.maximum(r0[i] + r0[j] - spacing, 0.0)
    dr = np.maximum(0.0, -obstacles(p, gs, r0)[1])
    np.maximum.at(dr, i, overlap * 0.5)
    np.maximum.at(dr, j, overlap * 0.5)
    r = r0 - dr - 0.002
    # Settle each free bead until the closest admissible lower support.
    # Optional deposition for a bed without large inclusions.
    if not gs and cfg.get("settle", True):
        for h in np.argsort(p[:, 2]):
            below = np.where(p[:, 2] < p[h, 2])[0]
            dz2 = (r[h] + r[below] + 0.002) ** 2 - ((p[h, :2] - p[below, :2]) ** 2).sum(axis=1)
            mask = dz2 > 0
            contact_z = p[below[mask], 2] + np.sqrt(dz2[mask])
            p[h, 2] = min(p[h, 2], max(lo[2] + r[h] + 0.002, contact_z.max(initial=0.0)))
        i, j = cKDTree(p).query_pairs(r.max() * 2 + 2, output_type="ndarray").T
        spacing = norm(p[i] - p[j]).ravel()
    if (r < mean * 0.55).any():
        raise RuntimeError("Excess compression")
    g = spacing - r[i] - r[j]
    wall = np.minimum(p - lo, hi - p).min(1) - r
    narrow = obstacles(p, gs, r)[1]
    nearest = np.minimum(wall, narrow)
    np.minimum.at(nearest, i, g)
    np.minimum.at(nearest, j, g)
    if min(g.min(initial=np.inf), wall.min(), narrow.min()) < -1e-6:
        raise ValueError("Unresolved particle overlap")
    convex_gap = []
    for i, (c, _, _, _, V) in enumerate(gs):
        if not ((V + c >= lo).all() and (V + c <= hi).all()):
            raise ValueError("Grain outside bed: " + str(c))
        for c1, _, _, _, V1 in gs[:i]:
            u = unit(c - c1)
            convex_gap.append(float(((V + c) @ u).min() - ((V1 + c1) @ u).max()))
    if convex_gap and min(convex_gap) <= 0:
        raise ValueError("Move the two grains apart.")
    stats = {
        "n": n,
        "iterations": it + 1,
        "grains": len(gs),
        "radius": np.round([r.min(), r.mean(), r.max()], 5).tolist(),
        "mean_shrink": float(dr.mean()),
        "max_shrink": float(dr.max()),
        "box_volume": float(np.prod(hi - lo)),
        "bead_volume": float((4 * np.pi / 3 * r**3).sum()),
        "min_sphere_gap": float(g.min()) if len(g) else None,
        "min_wall_gap": float(wall.min()),
        "min_grain_gap_bound": float(narrow.min()) if gs and np.isfinite(narrow.min()) else None,
        "min_grain_grain_gap_bound": min(convex_gap, default=None),
        "nearest_gap_median": float(np.median(nearest)),
        "percent_with_contact_at_0_25": float((nearest < 0.25).mean() * 100),
    }
    return p, r, stats
