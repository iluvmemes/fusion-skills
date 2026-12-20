# From an evaluated study to editable Fusion features

Use an accepted study to identify the relationships worth reproducing. Keep the original source independently registered. Preserve deliberate corrections and record where the two disagree. A corrected surface expresses a design choice. It cannot establish an unseen wall thickness or a specified clearance.

## Make a construction plan

For each physical region record its controlling datum, shared extent, measured or inferred dimensions, protected interfaces, intended continuity, first dependent operation and a check that could disprove the choice. Mark any missing measurement that would change the build. Ask before committing a disputed visible contour. Defer only work that depends on the answer.

| Study result | Candidate Fusion construction | Check that decides |
| --- | --- | --- |
| Common exterior flows through a future split | Build one parent across the gap. Use a dimensioned primitive or surface where the section repeats. For a sculpted region with coupled slopes, compare a sparse Form with a small set of meaningful loft profiles or intersecting extended surfaces. | Preview the evaluated silhouette and slope on held-out sections. A pinched turn or a drifting interface disqualifies that construction even when the perimeter matches. |
| A roll eases into a broad face | Test a native fillet on the intended support edge if radius or chord behavior is consistent. For a transported section use a sweep. For independently changing slopes use a guided transition or local Form support. | Check the approach, apex and release. A changing boundary alone can often be trimmed. A changing underlying bend needs its own shape control. |
| A continuous lip has a stepped landing below it | Reuse the lip as a reference. Create a separate ruled, swept or lofted return for each supported behavior and define the step from its seat. | Hold the lip and mate fixed. Move depth independently and check the transition at the jump. |
| An aperture spans two future parts | Define one connected, dimensioned perimeter and its shared draft or edge treatment while stock is continuous. Split and remove the gap from a common datum. | Extend interrupted borders across the gap in plan and elevation. Verify each half still references the same opening. |
| Independent pieces share an interface | Share an axis, locating sketch or cutting surface. Give each part its own extent and local relief. | An edit should affect only the pieces that inherit the changed relationship. |

Use the [feature selection guide](feature-order.md) for alternatives. Treat test sections, triangle edges and subdivision rows as evidence. Transfer only the constraints, control directions and landmarks needed to reproduce the behavior. A Form conversion can change the face layout. Inspect the finished BRep and its selectable edges before attaching dependents.

## Build in dependency order

1. Verify scale and registration again in Fusion. Keep the source, study and construction geometry separately identifiable and easy to hide. Anchor sketches to stable datums. Derive shared tools once. Avoid dependencies on transient mesh edges or late fillet boundaries.
2. Establish the parent and intended creases. Check the uncut shape and remaining material with planned footprints visible. Retire construction seams that have no physical job and interfere with a continuous reflection. Allow extended faces to intersect before trimming. Stitch only where connected stock is needed.
3. Apply shared operations while their supporting geometry is common. Introduce thickness when the first dependent needs an inner face. If a bend governs both skins, establish it before offsetting. If two treatments compete for a thin web, resolve the complete section before detailing either edge. Delay local relief and finishing rounds until their owners exist.
4. After each consequential cut, split or return, restore neighbors and repeat the relevant [comparison](comparison.md). Compare to the source for observed interfaces and to the study for accepted corrections. Use native sections first. For an independent local comparison, use equivalent geometry and documented sampling precision when available and authorized. Avoid expensive whole-body tessellation for a local question.
5. Name parameters by physical purpose. Separate a visible gap from buried relief and a forming radius from an edge break. Group accepted timeline features by what they control. Record how to recreate the check after a reference changes.

## Prove the edit

When editable construction is requested and trial edits are authorized, save the nominal inputs and test a reversible change within a plausible range. Predict the intended motion, invariant surfaces and affected dependents first. For example, widen a shared aperture about its datum. Both cut halves should follow it, each return should remain attached, and the parting gap and exterior away from the cut should hold.

Recompute to the finished end. Check warnings, body count and type, selected edges, sections on both sides, installed mates and the original highlight. If a fillet follows the wrong chain, repair its selection after confirming the corrected parent. If the lip moves with hidden relief, separate their controls at the owner. Follow [timeline repair](inspection-and-repair.md#repair-at-the-appropriate-scope).

Restore the nominal value, recompute and verify the original assembly before saving any requested revision. Report what was changed, what held and what remains untested. During a review-only task describe the test without making the edit. Qualify static fit separately from motion, tolerance and manufacturability.
