# Rebuild adjoining parts from a shared profile

## Decide what the parts share

Take sections across the proposed split at the opening and on the uninterrupted skin to either side. Look for a common crown, opening profile and wall angle that continue across the gap. Use a product photo from a comparable angle to identify a deliberate crease, taper or change in highlight. Infer dimensions from registered geometry or physical measurements. Reserve a section between construction stations to test the interpretation.

An asymmetric pair can still share a crown and cutout. If the two sides have different crowns or draft angles, share only the supported reference, such as the opening axis or layout sketch. Build the differing faces independently. A consistent step across the seam is evidence worth checking before extending one skin through it.

## Build the shared features before separating the parts

1. Sketch one outer profile across the full span and build the common skin or solid. Define straight runs with lines, rounded turns with tangent arcs, and changing curvature with as few spline controls as the sections support. Join the segments into one profile. Leave a deliberate corner where the direction changes abruptly.
2. Define the opening as one closed loop within the outer profile, including the stretch that the future gap will interrupt. Cut a solid or trim a surface with that loop. Use transverse sections to set the opening wall and any bevel or lower return. Apply a common fillet to the continuous edge while it is accessible when the same round continues across the future split.
3. Define the separation once, referenced to the assembly datum. A single **Split Body** tool gives the new bodies coincident boundaries and zero gap. For a specified gap, dimension its two boundaries from the seam datum and remove the material between them. On a sheet, split or trim away the intervening strip. Center the gap only when the evidence supports equal offsets. Carry the separation through the skin and every common opening face so Fusion computes both intersections from the same tools.
4. Keep the resulting parts separately editable. Add local shoulders, reliefs and rounds on newly exposed edges downstream. Name dimensions that may need tuning, such as the gap, bevel width and edge radius. Give each an independent parameter when its function is independent. Group the verified shared features together in the timeline and keep each part’s finishing operations identifiable.

## Check the decision and repair it upstream

Before splitting, retain the shared parent outline and opening as references. After splitting, overlay the assembled parts and those references in the same datum-normal orthographic view. For each edge intended to continue across the gap, extend the adjoining runs as construction geometry to the same seam station. Compare their projected positions and tangent directions there, and compare both with the parent. For a curved edge, follow the parent curve across the gap and evaluate both continuations at that station. Where the edge also rises or falls, repeat the check in elevation or section. Use the specified tolerance or report the measured offset and angular mismatch. Recheck the finished edges after any local rounds or reliefs.

Inspect both parts assembled. Check the gap along its specified direction, the section through the bevel, and the highlight through both corner tangencies. Include the tightest corner and a straight run. For moving parts, distinguish clearance measured at rest from checks through the intended travel.

| Observation | Where to look first |
| --- | --- |
| The perimeter looks right in plan, but the opening looks too narrow from the side | Section the wall and lower return. Compare the slope and depth before changing the perimeter. |
| A fillet follows a wavering straight run or fails at the split | Roll back to the supporting profile. Check for an unconstrained run, excess spline controls or an accidental short edge. Restore the intended line and corner tangent, then recompute the fillet at the accepted radius. |
| The two halves line up across the gap but the opening differs from the source | Compare both end directions and the opening lengths along both sides against the source in the parent sketch plane. Correct the shared profile before revising either half. |
| The two ends disagree after an edit | Check whether both bodies still derive their opening and split from the same features. Recompute and inspect the regenerated edges on each body. |

For a failed trial, record what passed, the view or section that exposed the defect, the feature changed or rolled back, and the largest remaining discrepancy. When testing editability, vary one shared dimension, confirm that both parts update and restore the accepted value.
