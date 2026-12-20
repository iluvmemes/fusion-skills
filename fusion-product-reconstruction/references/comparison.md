# Comparing reconstruction candidates

Use the checks that can distinguish the alternatives. Run cheap local checks first. Repeat the complete affected assembly comparison at a checkpoint or after changes to shared stock, a split or a contact classification.

## Make the comparison valid

- Reconcile expected components and source layers with those loaded. Match revisions, units, pose, precision and boundary landmarks. A missing sheet can mimic missing reach. A stale seam can fail on both sides. Recover the intended path from the accepted revision before checking the new result. Searching only surviving edges hides losses.
- Reuse the same source sample identities, directions, region masks and coverage limits. Report valid, missing, multiply hit and excluded sites. Compare the common valid set and report coverage changes separately. If a ray or near-tangent slice jumps layers or loses the target, check an oblique or normal section and the same-layer 3D distance. Mark unresolved correspondence unknown.
- Distinguish movement of sample indices from movement of the evaluated shape after resampling. Compare both directions at the surface and check endpoint reach. On scans, mask occluded or unsupported areas and estimate noise from intact regions. A missing scan patch alone is weak evidence of a hole.
- Check source defects, candidate defects and unresolved conflicts separately. Use project-specific acceptance criteria tied to measurement quality and intended use. Preserve conflicting evidence. A static digital separation is insufficient to specify a manufacturing tolerance.

## Five independent checks

| Property | Test | Failure a single score misses |
| --- | --- | --- |
| Shape and coverage | Compare source to candidate for missing reach and candidate to source for excess stock. Test the intended part first and assembly second. Locate extremes in sections. Record typical error, upper tail, worst location and both gains and regressions at fixed sites. | A neighboring backing can hide a missing return. A short accurate patch can have excellent fit on every surviving point. |
| Surface quality | Use [matched highlights and overlays](inspection-and-repair.md#trace-a-reflection-through-the-control-structure). Compare position, slope and curvature where required. Inspect the approach, both adjacent spans and every face meeting a troubled endpoint. | A small seam angle can hide a flattened approach or a large rotation just inside it. Measure an intentional fold across its two sides separately from unwanted rotation along the join. |
| Connectivity | For a shared mesh seam require two opposite directed uses per expected segment at declared precision. Check free loops against intended openings, T-junctions, tiny or flipped faces, self-crossings and adjacent material beyond both terminals. On a BRep check actual adjacency. | A chain can pass while extensions intersect beyond it. Coincident coordinates alone cannot establish shared topology, tangent continuity or clearance. |
| Mating geometry | Keep mates installed. Check the exposed reveal, working depth and closest 3D pair. Repeat against each relevant layer and include the full turn. | The global minimum can sit outside the edit. A fixed gauge can improve as another point becomes limiting. |
| Editability | [Change one meaningful input](fusion-translation.md#prove-the-edit) within the agreed scope. Check which geometry responds, dependent selections and the restored nominal state. | A clean recompute can propagate the wrong contour or edge chain. |

## Interpret ambiguous results

**Contact.** Classify each pair as shared, seated, deliberately separated or unresolved before querying. Remap by physical role across splits. For separate parts record both witness coordinates, the local and assembly minima, and a fixed section at a named station and direction. Recompute the witnesses for every candidate. If they move, inspect sections through old and new locations. A bounded search with no hits establishes only the tested bound.

**Crossings.** For open surfaces corroborate flags with triangle or face intersection, a separating test where applicable and local sections. Separate shared edges, tangential contact, coplanar overlap and transverse penetration. Test changed faces against their own stock and neighbors even when global minima agree. Check full precision and the saved representation if rounding changes a result. Count crossing clusters by location. Triangle pair counts depend on tessellation. An empty transverse test alone cannot exclude contact or containment.

**Reflections.** Project the mark onto the visible surface using depth or a section before selecting an owner. Compare the primary stripe at several widths and light angles through its exit. If it branches, switches bands, disappears into a crop or is occluded, mark the reading ambiguous. Inspect unshaded facets and signed normals near a speck. A reversible change of tessellation with fixed boundaries can isolate a display problem. Check the smooth surface independently before reshaping it.

**Decision.** Reject invalid comparisons and new unintended crossings or broken protected joins. Among viable candidates prefer the simplest controllable one that resolves the reported property. Record the tradeoff if fit, slope and appearance disagree. Recheck the specific failing view or measurement in the final assembly.
