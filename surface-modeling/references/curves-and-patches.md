# Sketches, patches, and lofts

Use a sketch skeleton when a change in plan should move a feature in elevation. Use Patch when a perimeter defines a face and you know something about its interior. Use Surface Loft when several ordered cross-sections define how the shape changes along its length.

## Build a spatial boundary from two views

For a half-hull, let X run bow to stern, Y across the beam and Z up. The goal is a single sheer curve that agrees with both top and side views.

1. On XY, sketch the half-width along the hull. On XZ, sketch the height of that same edge. Use the same X stations and endpoints in both sketches. If working from images, scale both to one known length and align bow and stern before tracing. Without a known length, record your assumed scale.
2. In a new sketch, enable **3D Sketch**. Run **Project/Include → Intersection Curve**. Select the plan sketch curve as the curve to project and the side sketch curve as the intersecting geometry. Finish the sketch. Isolate the new curve. From above it should follow the plan outline, from the side it should follow the elevation, and in an oblique view it should be one continuous spatial edge.
3. Check a station between the ends. On a transverse plane, use **Project/Include → Intersect** on the new curve. Measure Y and Z of the resulting point against the two input sketches at that X. If an end is missing, compare the source curves' X ranges. If multiple branches overlap in X, split at the turn and construct each corresponding pair separately.
4. To skin a hull panel, create its other longitudinal boundary the same way and connect corresponding ends with transverse curves. Use the actual spatial endpoints for coincidence. If two longitudinal curves meet at the bow, use that shared point and omit a zero-length connector. In **Surface → Patch**, select the closed perimeter once around. If it does not preview, select one edge at a time and find the missing or doubled segment. Check a transverse section between the ends for the intended beam, depth and curvature before accepting the panel.

## Tie a bowl and handle to the same skeleton

Sketch the rim and handle outline in plan. In a side sketch, project the plan landmarks that locate the bowl tip, deepest station and handle bend. Define the depth and bend height there. On transverse planes, intersect the rim edges and the depth curve, then fit a section arc through the two rim points and the low point. Give the bowl Patch its closed rim as the boundary and the known sections under **Interior Rails/Points**. Intersect the finished face on an intermediate plane and compare its depth and left/right shape with the design intent. If the middle bulges, first inspect the rim and section curves for waves. Add a section where there is a known depth to control.

For a bent handle, put sections at the start of the bend and at the rear. Loft a strip wide enough to cover the plan outline. Trim the strip with the plan outline after the bend is right. Edit the bend height in a copy. The end position should follow the side sketch, and the width should still follow the plan. Repair a lost projection or short trim tool if either changes independently.

## Choose the control a loft needs

| Known geometry | How to build it | What would expose a bad result |
|---|---|---|
| A particular edge must pass through known landmarks on successive sections | In Surface Loft select profiles in travel order. Choose Rails and add a guide that reaches both ends, intersects **every profile curve** in 3D and is tangent-continuous along its path. Start with one rail. | Inspect intermediate sections and isocurves. A twisted face can come from reversed section correspondence or mismatched seam positions on closed profiles. Align corresponding landmarks before adding another rail. |
| Sections should turn with a bent handle axis | Select the sections in order and choose Centerline for the single guide. Position it along the intended axis. It need not touch each profile. | Cut sections across the bend. If one rotates unexpectedly or its silhouette drifts, inspect section orientation. If a specific side must follow an edge, use a rail that intersects those sections. |
| A tight corner must blend into existing faces | Build the plane, extrusion, revolve or sweep that defines each reliable neighboring face first. Use its face edge as a boundary. Where a sketch edge lacks a support direction, create a short ruled helper sheet along the boundary in the intended direction and use its edge. Apply Tangent or Curvature continuity per supported edge. | Preview isocurves and examine the actual adjoining faces under zebra stripes. If curves bunch at the corner, try a section at the known turn or split the span. Keep the split only if the face interior and the new join improve. For a mirrored half, inspect the mirrored seam as well. |

## Isolate a rail that looks connected

Hide other geometry. Create a diagnostic sketch on each suspect profile plane **after** both the rail and profile exist in the timeline. Project the profile into it and use **Intersect** on the rail. Measure the separation between the intersection point and the profile curve. A point inside a filled profile can still miss the curve. Correct the driving sketch while preserving its design dimensions. Avoid making a profile depend on a rail that already depends on that profile. Retry one rail, then restore the others individually.

If a surface still ripples with the rail disconnected, inspect the generating spline's curvature display. Try an arc or conic if it fits the outline. With a spline, keep the points that control real landmarks and inflections. Remove a redundant point or adjust one tangent, then compare the same section and silhouette before and after.

[Optional sources and chapter timestamps](tutorials.md#sketches-patches-and-lofts)
