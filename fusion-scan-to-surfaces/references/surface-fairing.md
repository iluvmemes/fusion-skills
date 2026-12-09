# Diagnose and fair a visible surface

## Locate the cause before fitting

Capture the reflection from the angle that reveals it. Keep the camera, appearance and lighting for the comparison. Pick the faces under the visible bands. A faceted appearance can persist on a native BRep, including within a single spline face. Inspect transverse sections and surface normals before choosing which faces to replace.

| What changes in the highlight | What to measure | What to try |
| --- | --- | --- |
| Bands break at face boundaries | At matching positions on either side, compare normals along the join. Use original sections to distinguish a physical crease from an unwanted slope break. | Keep positional continuity at an intentional crease. Where the skin should run smooth, fit to the tangent of the retained face. Sample along the seam, including its ends. Tangent agreement alone does not establish curvature continuity. |
| A highlight wanders inside one face even though the outline fits | Track section slope or projected normal angle at corresponding physical stations along the band. Unwrap the angles before looking for reversals. Check whether the original actually changes curvature there. | Fit a simpler roll from transverse sections with fixed landings and measured end slopes. Blend into intact end radii. For a varying freeform surface, reduce unnecessary controls or fit a spline that discourages rapid changes in curvature. |
| A clean patch misses the crown, pinches at a corner or cuts into a neighbor | Compare interior depth and profiles between the guides. Measure the nearest gap before and after. | Add interior section evidence where shape is missing. If holding a narrow segmented bevel locks in a kink, include the smallest adjoining strip needed to reach a sound tangent. Keep protected seams and neighboring bodies fixed. |

When scoring a ripple on a nearly straight run, one useful measure is the sum of the absolute changes in section angle minus the absolute change from first to last station. A steadily turning normal gives zero. Use the same station range, normal orientation and section frame for both versions. Use a common physical depth or corresponding fraction of the roll across faces, since individual spline parameters need not match. A designed inflection can legitimately give a positive value.

## Check the result against independent evidence

1. Hold back sections or mesh samples from the fit. Compare the trimmed CAD face with the correct source branch, including the ends of the blend. State the stations, sampling direction, maximum deviation and where it occurs. RMS is useful alongside the maximum. If an extra fold or missing area could escape a one-way check, sample in both directions. Keep directional errors distinct from shortest three-dimensional distances.
2. Measure the assembled minimum clearance to each relevant mating part before and after the repair. Also remeasure directional gaps at critical sections using the same datum and direction. Averaging an apparently small ripple can shrink a gap on a convex or tapered wall. A positive gap alone does not show that the required clearance was preserved.
3. Inspect matched views from the revealing angle and a second direction. Verify the smooth joins and the retained hard creases separately. Use the [finished stitch checks](local-interfaces.md#prove-the-closure-on-the-finished-body) when the repair replaces sewn faces. If profile error improves while the highlight, clearance or seam worsens, revise the feature that introduced the error before building on it.
4. For a requested checkpoint, save the accepted result in the existing document and confirm the cloud version has finished syncing. Keep the comparison views, measured exceptions and any captured references that need refitting in the project record.
