# Intersections, trims, and solids

Choose the operation from the required body and openings. A watertight solid can still have a blocked passage, the wrong wall thickness or a visible crease.

## Let two parent surfaces define a seam

1. Identify the protected edge or mating datum. Build the main skin to capture the silhouette before cutting openings. Extend the disposable edges of the cutter or parent sheets until they cross past **both** ends of the intended seam.
2. In **Surface → Trim**, choose the cutting sheet or sketch, then select the regions to remove. Orbit before accepting. A projected outline for a through-handle should isolate a region on each flank. Keep the outer wrapping face. After the cut, look for two inner loops on the exterior.
3. Build the grip return between the two loops through a smaller center-plane section. A shaded recess can conceal a capped far side. Isolate the finished body, take a longitudinal center section and look through the opening along its width. Verify material above and below it as a control.
4. If Trim offers no useful region, show both full tools in a second view or take a transverse section near the failed end. A cutter that only touches the target or ends in its interior may leave no continuous division. Extend the short tool, recompute and check the preview again. Preserve any measured boundary that is already correct.

## Choose how to close the part

| Goal and inputs | Fusion operation | Acceptance check and recovery |
|---|---|---|
| A solid bounded by crossing sheets or construction planes | In **Boundary Fill**, select the sheets and planes as tools, inspect the computed cells and select the region representing material. Use New Body to inspect it separately. | Hide all tools. Check a known material point and a known void in section. If the intended cell is absent, look for a gap or a sheet that stops short. A through-grip needs an inner return as well as an outer enclosure. |
| One open skin or a closed envelope from adjoining sheets | Use **Stitch** on the adjoining bodies. Inspect its unstitched-edge list and zoom to any remaining gaps. For a missing face, first Patch the closed perimeter and include the patch in Stitch. | An open skin should have free edges only where intended. For a solid, check body type or solid volume in Properties. Compare any gap to the part tolerance before adjusting stitch tolerance. Repair a missing span geometrically. |
| A wall on an open skin | Use **Thicken** on the selected skin. Set the required thickness and direction, preserving the specified reference side. Inspect a section cut through the tightest return. | Check for a solid, measure wall normal to the skin, and check adjacent-part clearance at the rim. If it fails, isolate the offset as described below. |
| A hollow solid with selected open faces | Start from a closed solid. If built as two halves, Mirror and Join, and inspect the symmetry seam. In **Shell**, select the face or faces to remove, set the direction and thickness, and preview. | Section the shell across the tight turn and symmetry plane. Verify the intended mouth, continuous wall and remaining material. A body shown in shaded view can hide a closed-off compartment. |

## Use an existing skin as a tool

- **Conforming cover.** Use Surface Offset at zero distance to copy the mating faces into a new surface body. Add the required clearance explicitly before thickening outward. Section the rim where its perimeter grows toward its neighbor. Measure the smallest gap at that interface.
- **Multi-face split.** In Split Body, select the solid as the target and pick the entire cutting sheet from the Browser. Preview with its actual extent first. If a region is untouched, verify that every needed face was selected and the sheet crosses it. Hide the cutter and count and section the resulting bodies.
- **Rib that fades into a skin.** Give the rib enough overlap to cross the skin along the full runout. Split at the intended mating face, discard the excess on the disposable side and join the pieces intended as material. Check the runout in section for a sliver, gap or protrusion.
- **Reusable cutter.** Copy the parent face with zero Offset, extend the copy across all related cuts and retain it until its last use. If a tool or wall previews on the wrong side, inspect the sheet's front/back shading and the offset direction. Use Reverse Normal where the sheet itself is reversed. Recheck the preview before committing.

## Isolate a wall that will not thicken

Fix the reference side and retry a surface Offset at the **full required distance** on the tight return alone. Disable chain selection so neighboring faces can be tested separately. If even one face fails, section through its tightest curvature. A circular bend offset inward collapses when the offset reaches its radius. If the faces pass individually, inspect opposing offset faces for collision across a narrow channel and check short trims at their junction. A reduced trial thickness can locate the limit.

Widen a bend, move a blend boundary or repair a trim only if the design permits. Retry the complete wall at the specified thickness. On a plane containing the local surface normal, intersect the inner and outer skins with a sketch, draw a line normal to the outer section at the measurement point and measure to the inner intersection. Repeat at the repair and the mating interface. If both the protected envelope and wall dimension prevent the change, report the conflict. For dimensional walls on a Form, finish the Form and apply BRep Thicken or Shell. Form Thicken offsets the control cage approximately.

## Repair the operation that failed

| Symptom | Make one change | Verify before continuing |
|---|---|---|
| Patch has no preview or a downloaded skin has a hole | Trace the free perimeter manually with chaining off. Include the short edge at each corner. Try Connected continuity on the closed boundary to isolate a failing tangent condition. | Stitch and check closure. If a smooth join is required, restore suitable support and inspect the reflection across it. |
| Patching would preserve a damaged outline or sliver | Unstitch only the affected face. Extend its parent past the defect, trim it against its neighbor, then stitch it back. | Inspect the new intersection at both ends, body type and the protected neighboring outline. |
| Extending a tooling copy distorts an earlier round | On the copy, remove the blend, extend the two parent sheets individually, then trim and rebuild the fillet along their intersection. | Check that the new seam reaches the tool boundary and compare the untouched product with its original section. |
| A half-hull looks closed but will not shell | Check the body type. If the half is intended to be solid before mirroring, patch its planar opening and stitch first. Mirror across the datum and join. | Confirm one solid before Shell and recheck the wall across that plane after shelling. |

[Optional sources and chapter timestamps](tutorials.md#intersections-trims-and-solids)
