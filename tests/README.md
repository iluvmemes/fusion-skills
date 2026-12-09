# Geometry checks in Fusion

Run [fusion_geometry_checks.py](fusion_geometry_checks.py) as a Python script inside Autodesk Fusion. In a connected Fusion session, submit the script with `readOnly: true`. It creates transient geometry in memory. It does not add features, save files, or change the active design.

| Question | Geometry and observed result in Fusion 2707.1.23 |
|---|---|
| Does a guide crossing all profiles in top view actually touch them? | Three straight sections cross the rail in projection. The measured 3D gaps were 0, 0.2, and 0 mm. Moving the middle section onto the rail gave three zero gaps. |
| Is a zero-gap mirror seam sufficient for tangent continuity? | Two mirrored planar faces share an edge. With each half tilted 10°, Fusion measured zero gap and a 20° acute angle between the tangent planes. The coplanar control measured zero gap and 0°. |
| Can a valid solid still have the wrong wall? | Two hollow cylinders had 5 mm outer radius and different bores. Their mid-height sections gave walls of 1.5 mm and 1.3 mm. Both were solids. Copying just a cylindrical side produced a surface body. |

The script asserts these results using Fusion's geometry and measurement APIs. The cases exercise the diagnostic measurements. They do not execute the Loft, Mirror, or Thicken feature commands, certify G2 continuity on curved faces, or reproduce a tutorial part. Both wall results are radial measurements appropriate to concentric cylinders. For freeform walls, select sections and measurement directions appropriate to the local surface.

## Offline skill package

Run `python tests/check_offline_skill.py` from the repository. The check copies only the installable folder into a temporary directory, resolves relative Markdown links, images and heading fragments, and flags external URLs outside the attribution index. It makes no network requests. It does not verify the modeling behavior described in prose. For that, use the guides without the index and try a passing and a failing geometry case. The pull request workflow runs the package check on relevant changes.
