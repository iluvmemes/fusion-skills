# Seam audit

Python 3 and NumPy. Use a numeric NPZ containing two (N,3,3) triangle arrays
and an ordered (M,3) path in the same frame. Repeat the first point to close
a loop. Default keys are stock, bridge and seam. Example with custom keys

```sh
python seam_audit.py joint.npz --stock wall --bridge flange --seam rim --precision exact
python -B -m unittest -v
```

Specify exact for float64 equality or an integer decimal place count for
NumPy rounding of all coordinates before matching and measuring. Choose
precision from source data. Rounding can merge vertices or leave nearby
points on opposite sides of a rounding boundary.

JSON indices start at zero for consecutive path segments. Missing means
no use on the named sheet. Free means one total use, wrong_side means two
on one sheet, and nonmanifold means more than two. Categories can overlap.
Collapsed segments, repeated segments and zero-area incident triangles are
ambiguous. Only unambiguous pairs with one use per sheet contribute to shared,
directed winding and oriented normal angles in degrees (null if empty).
Equal traversal directions fail. Angle statistics have no pass threshold.
Only supplied edges are checked. Exit 0 for passing topology, 1 for defects,
2 for input errors.
