# Surface quality and troubleshooting

Choose what the seam is supposed to do before inspecting it. A crease can be intentional. A light reflection can expose a shape defect, but a visible highlight cannot establish a dimensional tolerance.

## Inspect a reflection, then locate its cause

1. In **Inspect → Zebra Analysis**, select both adjoining faces or their body. Orient the stripes so several cross the seam. Rotate the part and vary stripe spacing. Inspect the ends and middle of the seam as well as the face interior.
2. If the surfaces meet and stripe ends are offset, inspect for a positional join with a tangent break (G0). If stripes meet but change direction sharply, the result can be consistent with tangent continuity (G1). Stripes that flow smoothly across are consistent with curvature continuity (G2). First check that the surface edges actually meet. A favorable viewing angle can conceal a gap or crease.
3. For a ripple **inside** a face, run **Inspect → Isocurve Analysis** on that face. Display curvature combs in each parameter direction. Locate abrupt changes in tooth length or an unexpected reversal. A curvature map can help find the region. On a plane crossing the defect, create a sketch and use **Project/Include → Intersect** on the face. Compare that section with the generating section. On a sketch spline use **Toggle Curvature Display** to inspect its comb.
4. Correct the earliest curve or boundary condition that shows the defect. Change one point, tangent, or support condition. Reuse the same view, stripe direction, and comb scale to compare the result. Protect the specified silhouette and dimensions throughout.

For a measured tangency check, sample both faces at matching positions along their common edge. Compare their tangent planes using the smaller angle between their normals or reversed normals. An angle close to zero within the part's angular tolerance supports tangency **at those samples**. G2 additionally requires matching normal curvature across the seam. Report a visual check or sampled measurement as such.

## Diagnose a mirrored seam

Show the mirror plane and verify that the whole boundary lies on it. Create a section crossing the seam, with the section plane perpendicular to the local seam direction and containing the mirror-plane normal. For an ordinary smooth symmetric crossing, the section tangent should point perpendicular to the mirror plane. An oblique arrival can leave coincident endpoints and a visible corner.

Edit the half-section's terminal tangent, recompute the mirror and inspect sections at the tight corner and at another station. Run zebra across both halves. If the section direction is correct but the highlight still bumps, inspect curvature approaching the seam and the interior of the parent face. A tangent match to a temporary helper sheet only helps if it supplies the direction the other half requires.

## Ease a curved region into a plane

In a sketch normal to the join, mark where the straight section ends and where the new blend must meet the curved section. Leave enough length for curvature to rise gradually. Use a control-point spline for direct control over the end frame. Count the **interior points after the endpoint** of a regular clamped spline. Aligning the first interior point with the straight sets the end tangent. Aligning the first two with the straight allows zero end curvature. In the illustrated higher-order construction, a third aligned interior point also flattens the initial rate of curvature change. Leave a later point free to take the spline off the line. Dimension the spacing to avoid crowding.

Turn on the sketch comb. For a curvature-continuous transition into a plane, the teeth should approach zero height at the straight end and grow gradually. If they spike just before it, start the blend earlier or redistribute the points. For a curved neighbor, match its actual end tangent and curvature instead of forcing zero curvature. A fit-point spline with tangent and curvature constraints where available gives another way to do this. Build the face and inspect several sections and the reflection along the entire join before claiming the surface meets the target.

## Trace a failed feature

| Symptom | Inspect and change | Check |
|---|---|---|
| No selectable Trim region | Isolate the cutter and target. Section near each end. Extend the disposable cutter past the last intersection if it falls short. | Preview Trim again and verify that the intended regions separate before stitching. |
| A late fillet fails near an earlier round | Roll the timeline back on a copy to locate the first short edge, triangular face or missing intersection. Return to the end. If deleting the old feature would remove dependents, try deleting its fillet faces with healing at the current position. Extend any parent face that stops short, then reapply the round. | Inspect both ends of the healed seam and recompute downstream features. Preserve any specified radius and mating face. If healing changes protected geometry, undo it and revise the earlier construction on the copy. |
| A closed housing shows a crease | Inspect the original section splines and the face boundary condition. If a region between good sections is undercontrolled, try a rail through actual section landmarks. | Compare the same reflection and section after the change. A further rail for the iron nose was proposed in the source lesson. Its effectiveness at that nose has not been independently established. |
| A constant-radius round varies in apparent width | Check the included angle between the faces along the seam. If the design calls for a fixed-width band, preview a Chord Length fillet. Its dimension is the span between the fillet boundaries. | Compare transverse sections at both ends. For a radius specified on a drawing, verify the radius and retain that requirement even if the band varies in width. |

[Optional sources and chapter timestamps](tutorials.md#surface-quality-and-repair)
