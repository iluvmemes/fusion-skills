"""Audit triangle incidence along an explicitly supplied seam."""
import argparse
import json
import sys
from collections import defaultdict

import numpy as np


def points(array, shape, precision):
    if array.shape[1:] != shape or array.dtype.kind not in "fiu":
        raise ValueError(f"expected real array of shape (N, {shape})")
    data = array.astype(float, copy=False)
    if not np.isfinite(data).all():
        raise ValueError("nonfinite coordinate")
    return data if precision == "exact" else np.round(data, int(precision))


def incidence(mesh, keys):
    # Reject rows cheaply before hashing full XYZ keys.
    xs = np.unique([v[0] for pair in keys for v in pair])
    candidates = np.isin(mesh[:, :, 0], xs).sum(axis=1) >= 2
    found = defaultdict(list)
    for tri in mesh[candidates]:
        vertices = list(map(tuple, tri))
        for i in range(3):
            a, b = vertices[i-2], vertices[i-1]
            key = tuple(sorted((a, b)))
            if key in keys:
                found[key].append((a, tri[i]))
    return found


def audit(stock, bridge, seam, precision):
    path = points(seam, (3,), precision)
    if len(path) < 2:
        raise ValueError("seam needs at least two points")
    pairs = list(zip(map(tuple, path[:-1]), map(tuple, path[1:])))
    groups = defaultdict(list)
    for i, pair in enumerate(pairs):
        groups[tuple(sorted(pair))].append(i)
    sides = [incidence(points(m, (3, 3), precision), groups)
             for m in (stock, bridge)]
    issues = {name: [] for name in (
        "collapsed", "repeated", "degenerate", "missing_stock",
        "missing_bridge", "free", "nonmanifold", "wrong_side", "same_direction")}
    angles = []
    shared = opposite = 0
    for key, indices in groups.items():
        if len(indices) > 1:
            issues["repeated"].extend(indices)
        if key[0] == key[1]:
            issues["collapsed"].extend(indices)
            continue
        left, right = (side[key] for side in sides)
        total = len(left) + len(right)
        if not left:
            issues["missing_stock"].extend(indices)
        if not right:
            issues["missing_bridge"].extend(indices)
        if total == 1:
            issues["free"].extend(indices)
        if total == 2 and (not left or not right):
            issues["wrong_side"].extend(indices)
        if total > 2:
            issues["nonmanifold"].extend(indices)
        a, b = map(np.asarray, key)
        normals = [np.cross(b-a, c-a) for _, c in left + right]
        if any(not n.any() for n in normals):
            issues["degenerate"].extend(indices)
            continue
        if len(indices) != 1 or len(left) != 1 or len(right) != 1:
            continue
        shared += 1
        same = left[0][0] == right[0][0]
        if same:
            issues["same_direction"].extend(indices)
        else:
            opposite += 1
        # Opposite edge directions reverse one normal relative to the canonical edge.
        u, v = normals
        dot = np.dot(u, v)
        angle = np.arctan2(np.linalg.norm(np.cross(u, v)), dot if same else -dot)
        angles.append(float(np.degrees(angle)))
    stats = np.percentile(angles, [50, 90, 100]).tolist() if angles else [None]*3
    return dict(precision=precision, edges=len(pairs), shared=shared,
                opposite_direction=opposite, counts={k: len(v) for k,v in issues.items()},
                edge_indices=issues, normal_angle_deg=dict(zip(("median","p90","max"),stats)),
                topology_ok=not any(issues.values()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive")
    for key in ("stock", "bridge", "seam"):
        parser.add_argument("--" + key, default=key)
    parser.add_argument("--precision", required=True, help="exact or decimal places")
    args = parser.parse_args()
    try:
        precision = args.precision if args.precision == "exact" else int(args.precision)
        if precision != "exact" and abs(precision) > 308:
            raise ValueError("precision outside float64 decimal range")
        with np.load(args.archive, allow_pickle=False) as data, np.errstate(all="raise"):
            result = audit(data[args.stock], data[args.bridge], data[args.seam], precision)
        print(json.dumps(result, allow_nan=False))
        return 0 if result["topology_ok"] else 1
    except (KeyError, ValueError, OSError, ArithmeticError, TypeError) as error:
        print(json.dumps({"error": str(error)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
