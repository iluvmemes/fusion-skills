# Diagnose and stitch a local interface

## Reuse an accepted detail

When rebuilding around an accepted feature, identify the faces that define its visible shape, seat and functional clearances. Record the assembly transform, the boundary loops and independent checks such as depth from a datum or clearance through a section. Distinguish a separate insert from faces already sewn into the surrounding skin.

Where the feature is part of a larger body, follow connected faces up to the chosen interface. Use a zero-offset surface copy or isolate the faces on a temporary copy. Confirm that the retained set includes the return and termination but excludes obsolete supports and surrounding trial geometry. Check the copy in assembly coordinates before fitting the new skin. Preserve separate parts where required. Record whether future edits propagate through a live reference or require a fresh fit to captured geometry.

## Decide which boundaries should meet

Trace each selected edge around its owning face in assembly position. Mark the lengths to join, where the join ends, which neighboring parts stay separate and which boundaries must remain open. A single free loop can pass several different parts. For a scan of an assembly or a display mesh, distinguish physical skins from overlapping sheets used to give an opening a dark backing. Keep the original as evidence. Rebuild a backing only when the requested result calls for a closed likeness. A working opening requires the mating envelope and any insertion or travel clearance.

Section both skins and the original mesh in the same planes at the start, middle, end and any change in contact. Include hidden neighboring parts in the clearance check. Endpoint separation in a section can be misleading when one edge lands on the interior of the other face.

| What the sections show | How to form the join |
| --- | --- |
| Two free edges follow the same physical seam | Try stitching the matching run directly. Follow the stitched run to both ends. |
| One edge crosses the other skin or ends on its interior | Trim the buried overrun to expose a boundary. If the whole body gives ambiguous trim regions, use a bounded copy of the supporting face and verify the retained side in section. |
| There is a real gap and a straight bridge clears the adjoining skins | Use the shortest supported transition. For a recess, carry the opening to the measured elevation of its own insert, preserve its offset or taper, then patch the annular gap between the correct loops. |
| A straight bridge would cut through a lip or adjacent part | Use transverse profiles to shape a short return past the obstruction. Taper it into any directly stitched run. Check between fitted stations for a rail doubling back. If a landing misses a shaped face, use its actual trim curve on the supporting surface. |

Build replacement faces while the source boundaries are still available. Inspect split sheets for incidental caps before stitching. If a newly fitted wall meets a plane along a different curve from the provisional outline, check which geometry controls the fit. When the plane is fixed and its perimeter may change, trim it to the wall's actual intersection and preserve its internal loops. When the outline is fixed, refit the wall to that boundary. Check both ends and compare the full trace before changing stitch tolerance.

## Prove the closure on the finished body

- Before editing, record the affected free boundaries and recognizable geometry on unrelated openings. After stitching, account for the consumed boundaries, any exposed ends at neighboring parts, and the unrelated openings. Use endpoints, lengths and location to match edges across recomputes. If Fusion splits or merges edges, compare the full boundary traces.
- Check face uses along both sides of the repair, including short terminal edges. In the Fusion API, an edge with one coedge is free. A periodic face can use one edge twice. A healthy Stitch feature or one connected shell can still contain a slit. If a slit remains, measure the actual gap along the trims before adjusting stitch tolerance. Confirm that any new tolerance leaves nearby intentional gaps intact.
- A coplanar patch may disappear into its supporting face. Check that the old inner loop vanished, that the expected local planar area was added, and that interior samples lie on a single correctly oriented face. Check the exterior normals and any important face appearances after joining.
- For a reused detail, repeat the recorded position, depth and clearance checks after the final stitch. Check the number of connected shells and identify every remaining free run by purpose. A correct body count can hide a disconnected insert. If normals need reversing, verify the exterior and the inside of a recess again, then check any face-level appearances.
- Cut sections through the **finished stitch**, including between construction stations and across both transitions. Look for crossings within the new faces and against the retained faces. Inspect endpoint contacts separately from interior crossings. State the section spacing or count and any endpoint exclusion. A clear sample set is evidence over the inspected stations.
- If thickness or a solid is requested, verify body type and enclosed volume separately. A sewn exterior can be a valid open surface. A cap can create a solid while leaving an inward offset infeasible at a tight return. Keep the accepted exterior if the wall trial crosses itself.
