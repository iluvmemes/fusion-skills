---
name: surface-modeling
description: Plan, build, troubleshoot, and inspect curved surfaces in Autodesk Fusion. Use for reference sketches, patch and loft strategy, trimming and stitching, continuity across seams, and T-Spline topology, including face density, edge flow, and star or T-point placement.
---

# Surface Modeling

Use this folder on its own. Each guide includes the Fusion operations, what to inspect, and how to respond to a failed check. External links in the tutorial index are optional attribution. In Fusion, use command search (S) if a named command is absent from the current toolbar. Select the appropriate Design tab or enter the Form environment first.

Start by identifying what must survive an edit. It may be the mating plane, a silhouette, a measured section, a crease, or a reflection across a seam. Establish whether the result is an open skin, closed solid, or wall of specified thickness, and which side may move. Use the actual part geometry and specified tolerances for fit. A canvas is useful for shape intent.

| Modeling decision | Read |
|---|---|
| How can two views define one editable edge? When should a Patch use interior sections, or a Loft use a rail or centerline? | [Sketches, patches, and lofts](references/curves-and-patches.md) |
| How do I close or repair a skin, copy a mating face, or isolate a failed inward wall? | [Intersections, trims, and solids](references/intersections-and-solids.md) |
| How do I ease into a flat, diagnose a highlight, or recover a fillet without losing its dependents? | [Surface quality and troubleshooting](references/quality-and-repair.md) |
| Where should a T-Spline loop turn or end? When should I keep a non-quad, move a star point, or change edge spacing? | [T-Spline topology](references/form-topology.md) |

For a new part, build the broadest face with a known construction first. Reserve room for blends and check a difficult corner or return at the required wall thickness before adding detail. For an existing part, save a comparison section or view of the protected geometry. Locate the first sketch, surface, or feature where the defect appears and make the smallest edit that addresses it.

Verify the requested outcomes separately. For **fit**, compare the edited section and mating interface with their datums. For **surface quality**, inspect reflections across the seam and combs through any suspect face. For **closure and thickness**, confirm body type, expected openings, wall direction, and measured wall through the tight return. Report where you checked, what changed, and what remains unverified.

For a housing with a through-grip, use the [worked steam iron example](references/steam-iron.md) to plan both trim regions, recover a failed return loft, and verify the opening with material and clearance checks.

For source attribution, evidence limits, or an additional example, consult the [tutorial index](references/tutorials.md).
