# Diagnose and fair a visible surface

## Locate the cause before fitting

Capture the reflection from the angle that reveals it. Keep the camera, appearance and lighting for the comparison. Pick the faces under the visible bands. A faceted appearance can persist on a native BRep, including within a single spline face. Inspect transverse sections and surface normals before choosing which faces to replace.

| What changes in the highlight | What to measure | What to try |
| --- | --- | --- |
| Bands break at face boundaries | At matching positions on either side, compare normals along the join. Use original sections to distinguish a physical crease from an unwanted slope break. | Keep positional continuity at an intentional crease. Where the skin should run smooth, fit to the tangent of the retained face. Sample along the seam, including its ends. Tangent agreement alone does not establish curvature continuity. |
| A highlight wanders inside one face even though the outline fits | Track section slope or projected normal angle at corresponding physical stations along the band. Unwrap the angles before looking for reversals. Check whether the original actually changes curvature there. | Fit a simpler roll from transverse sections with fixed landings and measured end slopes. Blend into intact end radii. For a varying freeform surface, reduce unnecessary controls or fit a spline that discourages rapid changes in curvature. |
| A clean patch misses the crown, pinches at a corner or cuts into a neighbor | Compare interior depth and profiles between the guides. Measure the nearest gap before and after. | Add interior section evidence where shape is missing. If holding a narrow segmented bevel locks in a kink, include the smallest adjoining strip needed to reach a sound tangent. Keep protected seams and neighboring bodies fixed. |

When scoring a ripple on a nearly straight run, one useful measure is the sum of the absolute changes in section angle minus the absolute change from first to last station. A steadily turning normal gives zero. Use the same station range, normal orientation and section frame for both versions. Use a common physical depth or corresponding fraction of the roll across faces, since individual spline parameters need not match. A designed inflection can legitimately give a positive value.

## Choose the extent of a replacement

1. **Find sound boundaries.** Compare the suspect section with sections on both sides. If an error lies inside the adjoining face, split that face at a sound section and include just the defective portion. Carry any protected crease through the repair as its own edge. At smooth joins, capture the boundary and the slope of the retained skin.
2. **Fit the broad shape first.** Follow the dominant sections with a simple surface. Check the reflection between guides. When fitting numerically, dense samples inside one flat triangle all describe the same facet. Balance samples by physical coverage and limit abrupt changes in curvature. Compare the result against the unmodified source.
3. **Give a tight roll its own face when needed.** If a broad fit pulls a flat landing out of position, pinches the highlight or leaves a slope jump at the landing, keep the landing fixed. Trace a second boundary on the sound part of the broad face. Measure the roll across both ends and through changes in width. Try a fillet if the sections support a common radius. For a changing profile or a failed fillet end, loft the roll between the two boundaries using the measured sections. Match tangency to the plane and the broad face where the design calls for it. Inspect both short end joins as well.
4. **Control complexity.** Add a section or local control only where independent measurements show missing shape. In a tensor-product spline, a knot inserted for one corner can add a whole row or column of controls. If regeneration slows or the reflection acquires new waves, compare a separate transition face against the denser fit using the same checks. A short timeline can still contain an expensive surface.

## Inspect the entire seam

Use **Inspect → Zebra Analysis** and a shaded view with a grazing highlight. Move the view so the reflection travels across the join. A stripe should flow through a smooth join and change direction at an intended crease. Inspect the crease position and angle separately from the smooth joins at its ends.

Sample both faces at corresponding physical locations. Distribute samples by distance along the seam and add samples near endpoints, corners and changes of curvature. Include short edges created by Stitch even when they fall between the regular stations. If Fusion merges several edges, retain the original stations. At a vertex, take one-sided samples just inside each adjoining run. Compare consistently oriented normals and record where the largest jump occurs. Report a suspected curvature break separately from a tangent break.

## Check the result against independent evidence

1. Hold back sections or mesh samples from the fit. Compare the trimmed CAD face with the correct source branch, including the ends of the blend. State the stations, sampling direction, maximum deviation and where it occurs. RMS is useful alongside the maximum. If an extra fold or missing area could escape a one-way check, sample in both directions. Keep directional errors distinct from shortest three-dimensional distances.
2. Measure the assembled minimum clearance to each relevant mating part before and after the repair. Also remeasure directional gaps at critical sections using the same datum and direction. Averaging an apparently small ripple can shrink a gap on a convex or tapered wall. A positive gap alone does not show that the required clearance was preserved.
3. Inspect matched views from the revealing angle and a second direction. Verify the smooth joins and the retained hard creases separately. Use the [finished stitch checks](local-interfaces.md#prove-the-closure-on-the-finished-body) when the repair replaces sewn faces. If profile error improves while the highlight, clearance or seam worsens, revise the feature that introduced the error before building on it.
4. Recheck the original worst point on the finished body, then repeat the full section and survey the wider repair. Record the point result, section maximum and wider sampled maximum separately, with the sample counts and locations. Check whether the worst error moved to a neighboring face.
5. For a requested checkpoint, save the accepted result in the designated document and confirm the cloud version has finished syncing. Keep comparison views, measured exceptions and any captured references that need refitting in the project record.
