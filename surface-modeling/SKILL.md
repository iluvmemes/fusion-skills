---
name: surface-modeling
description: Plan, build, troubleshoot, and inspect curved surfaces in Autodesk Fusion. Use for reference sketches, patch and loft strategy, trimming and stitching, continuity across seams, and T-Spline topology, including face density, edge flow, and star or T-point placement.
---

# Surface Modeling

Start with the shape the user needs to preserve. Identify fixed interfaces, defining silhouettes and cross-sections, intentional creases, and seams that should carry a smooth reflection. Establish whether the deliverable is an open skin, a closed solid, or a wall of specified thickness. Those choices determine which edges must meet and what counts as a successful result.

| Modeling decision | Read |
|---|---|
| How can two views define one editable edge? When should a Patch use interior sections, or a Loft use a rail or centerline? | [Sketches, patches, and lofts](references/curves-and-patches.md) |
| How do I copy a mating face, split a solid with a sheet, repair a missing face, or close a skin? | [Intersections, trims, and solids](references/intersections-and-solids.md) |
| How do I ease into a flat, diagnose a highlight, or recover a fillet without losing its dependents? | [Surface quality and troubleshooting](references/quality-and-repair.md) |
| Where should a T-Spline loop turn or end? When should I keep a non-quad, move a star point, or change edge spacing? | [T-Spline topology](references/form-topology.md) |

Choose the simplest construction that preserves the controlling geometry. For a local defect, identify the first sketch, surface, or downstream feature where it appears. After the change, inspect the same section or reflection and recheck any neighboring seam or fit dimension affected by the edit. Report what was checked on the actual body and any acceptance criterion still unverified.

For source attribution, evidence limits, or an additional example, consult the [tutorial index](references/tutorials.md).
