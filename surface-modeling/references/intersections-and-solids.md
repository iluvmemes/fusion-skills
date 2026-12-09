# Intersections, trims, and solids

## Let the intersection define the seam

In the iron, Kevin Kennedy extends construction geometry beyond the silhouette. The two sheets can then cross and define a common cut. Watch the [sketch strategy at 0:56](https://www.youtube.com/watch?v=8HwM07hmXhM&t=56s) and the [back trim at 13:00](https://www.youtube.com/watch?v=8HwM07hmXhM&t=780s). For the handle opening he first establishes the broad outer face, then introduces the opening and its transition. The [creator's walkthrough](https://productdesignonline.com/fusion-360-tutorials/surface-modeling-an-iron-in-fusion-360-intermediate-techniques/) explains why the order of trims matters.

**Use this for** an edge determined by two parent shapes. Give each sheet enough extent to cross along the entire intended seam. Select the cutting tool and inspect the highlighted regions before accepting Trim. Keep a cutter available if another feature depends on it. If a boundary is already a measured mating edge, preserve that datum when extending the disposable side.

For a through-handle, verify both trimmed rims before building the return. Select the enclosed material using points you expect inside and outside. After closing the solid, check a clear line through the opening and a second line through nearby material. See the [steam iron build and measured checks](steam-iron.md).

A second [example of extending a cutter](https://www.youtube.com/watch?v=39dbn84yjQk&t=225s) illustrates a reusable cutter. Kennedy derives a sheet from an existing face and extends it through the work. The transferable idea is to reuse one geometric reference across related trims. See the [creator's companion text](https://productdesignonline.com/surface-modeling-a-knife-blade-in-fusion-360/).

## Pick the operation from the required result

| Required result | Example | What to check |
|---|---|---|
| A solid enclosed by several crossing sheets | The iron uses [Boundary Fill at 15:23](https://www.youtube.com/watch?v=8HwM07hmXhM&t=923s). | Inspect the preview for the intended enclosed cell. A missing cell calls for inspecting the enclosure. Keep tool bodies if later operations need them. |
| A single skin, or a closed solid assembled from sheets | The hull progresses from [Patch at 24:16](https://www.youtube.com/watch?v=OatQR8ug_do&t=1456s) to [Stitch at 26:25](https://www.youtube.com/watch?v=OatQR8ug_do&t=1585s). | For an open skin, free edges should coincide with intended openings. For a solid, confirm closure and resulting body type. [Stitch's unstitched-edge table](https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-STITCH.htm) locates gaps. Compare a gap with the permitted tolerance before changing the join tolerance. |
| Material of a specified thickness on a skin | Maker's Muse covers [offset and thickness at 13:31](https://www.youtube.com/watch?v=9NtoOdXWzEk&t=811s) and [trim and stitch at 16:25](https://www.youtube.com/watch?v=9NtoOdXWzEk&t=985s). The spoon also thickens a trimmed open skin. | Choose which face must stay fixed and which direction can grow. Inspect a section through the tightest bend and through any fit-critical interface. |
| A hollow part derived from a closed envelope | The hull uses [Mirror at 30:32](https://www.youtube.com/watch?v=OatQR8ug_do&t=1832s) before [Shell at 32:09](https://www.youtube.com/watch?v=OatQR8ug_do&t=1929s). | Check the body across the symmetry plane, the intended open faces, and the wall through the tightest return. |

If the preview shows no trim region, start with the [train cab diagnosis](quality-and-repair.md). Stitching can join edges that meet. It does not supply a missing span of surface or smooth an unintended crease.

## Use an existing skin as a tool

- **Make a conforming cover.** Maker's Muse [offsets selected faces by zero](https://www.youtube.com/watch?v=9NtoOdXWzEk&t=894s) to copy their shape into a surface body, then thickens outward as a new solid. A zero offset gives nominal contact. If the parts need clearance, allow for it separately. Section the rim after thickening because its perimeter can grow into neighboring geometry.
- **Split a solid with a multi-face sheet.** In the [candy cane split](https://www.youtube.com/watch?v=9NtoOdXWzEk&t=733s), a canvas pick captures only one face of a swept sheet. Select the surface body in the Browser when all its faces should cut. Preview the split with the tool's actual extent before enabling automatic extension. Hide the cutter and count the resulting solids.
- **Fade a rib into a skin.** On the [paddle](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=1971s), a rib profile deliberately overlaps the skin so it does not merely graze it and leave a sliver. Tallis [splits with the far face](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=2351s) and joins the retained pieces. Size any overlap for the actual part and inspect a section at the runout.
- **Check surface orientation.** The [intermediate surfacing lesson](https://www.youtube.com/watch?v=39dbn84yjQk&t=314s) and [spoon](https://www.youtube.com/watch?v=hIIT2WPEnuk&t=847s) use the front/back shading to spot a reversed sheet. Use Reverse Normal if its direction is wrong. Verify which side will receive thickness. Flipping a normal cannot close an open boundary.

## Isolate a wall that will not thicken

1. Fix the reference side. For a specified wall on an open Form, finish the Form and use Surface Thicken on the resulting skin. For a closed solid with a face to open, consider Shell. [Form Thicken](https://help.autodesk.com/view/fusion360/ENU/?contextId=FORM-THICKEN-CMD) approximates thickness on the control cage. Use the BRep operations when the wall dimension controls fit.
2. Confirm the preview grows in the permitted direction. Try a surface Offset at the **full required distance** on the suspect return, then on its neighboring faces. Turn off Chain Selection to narrow the test. A smaller trial distance can help locate a limit. Restore the specified distance before judging the part. See [Offset selection](https://help.autodesk.com/view/fusion360/ENU/?contextId=SURFACE-OFFSET-CMD) and [Thicken limits](https://help.autodesk.com/view/fusion360/ENU/?contextId=SLD-THICKEN).
3. Inspect a section normal to the return. On a circular bend, an offset toward its center collapses at the radius. Elsewhere, two individually valid offset regions can run into each other across a narrow channel, or a short trimmed face can disappear. Passing individual offset tests isolates the problem to investigate next. It does not prove that the complete wall can be made.
4. Widen the bend, move a blend boundary, or rebuild the offending trim only where fit and styling allow. If both the fixed envelope and required wall prevent the change, report the conflict. Retry the complete wall, confirm it is a solid, and measure the wall normal to the skin through the repaired region. Also recheck the mating datum and available clearance.

## Repair the operation that failed

**A Patch has no preview.** Walk its perimeter with chaining disabled if auto-selection takes a branch. In the [train-cab rear closure](https://www.youtube.com/watch?v=LvH9QvdAKWQ&t=1474s), omitting one short segment leaves the boundary open. Select every segment and check that the loop closes in 3D before relaxing any continuity condition.

**An imported skin has a hole.** In [Surface Modeling 101](https://www.youtube.com/watch?v=HmgwKewMcw8&t=1170s), free edges locate the missing three-sided region. A tangent Patch on every edge fails. A connected Patch succeeds and can be stitched into a solid. Use Connected as a diagnostic when the boundary loop appears complete. If smooth continuity is required there, closure alone is insufficient. Rework the support or edge conditions and check the reflection.

**Patching closes the hole but leaves an unwanted sliver.** On the [clutch cover](https://www.youtube.com/watch?v=HmgwKewMcw8&t=4661s), an added patch makes a solid while preserving the damaged outline. The instructor [turns off chain selection and unstitches only the affected face](https://www.youtube.com/watch?v=HmgwKewMcw8&t=4717s), extends it beyond the defect, trims it against its neighbor, and stitches it back. Inspect the repaired seam and verify that the rest of the skin stayed intact.

**An extension distorts a finished round.** In the [mold example](https://www.youtube.com/watch?v=HmgwKewMcw8&t=3592s), extending a copied skin also extends its fillet and narrow adjoining edges. On the tooling copy, the instructor removes the blend, extends the parent surfaces individually, and rebuilds their intersection. This preserves the original part and gives the new fillet a seam that reaches the mold boundary.

**A stitched hull looks solid in shaded view.** Learn It! [compares the model before and after Stitch in section](https://www.youtube.com/watch?v=OatQR8ug_do&t=1769s). Closing the half-hull at the symmetry plane makes it possible to verify a solid before Mirror/Join and Shell. Check body type as well as the section cut, then inspect wall thickness after shelling.
