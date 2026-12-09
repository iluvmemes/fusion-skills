# Intersections, trims, and solids

## Let the intersection define the seam

In the iron, Kevin Kennedy extends construction geometry beyond the silhouette. The two sheets can then cross and define a common cut. Watch the [sketch strategy at 0:56](https://www.youtube.com/watch?v=8HwM07hmXhM&t=56s) and the [back trim at 13:00](https://www.youtube.com/watch?v=8HwM07hmXhM&t=780s). For the handle opening he first establishes the broad outer face, then introduces the opening and its transition. The [creator's walkthrough](https://productdesignonline.com/fusion-360-tutorials/surface-modeling-an-iron-in-fusion-360-intermediate-techniques/) explains why the order of trims matters.

**Use this for** an edge determined by two parent shapes. Give each sheet enough extent to cross along the entire intended seam. Select the cutting tool and inspect the highlighted regions before accepting Trim. Keep a cutter available if another feature depends on it. If a boundary is already a measured mating edge, preserve that datum when extending the disposable side.

A second [Extend example at 4:30](https://www.youtube.com/watch?v=39dbn84yjQk&t=270s) illustrates a reusable cutter. Kennedy derives a sheet from an existing face and extends it through the work. The transferable idea is to reuse one geometric reference across related trims. See the [creator's companion text](https://productdesignonline.com/surface-modeling-a-knife-blade-in-fusion-360/).

## Pick the operation from the required result

| Required result | Example | What to check |
|---|---|---|
| A solid enclosed by several crossing sheets | The iron uses [Boundary Fill at 15:23](https://www.youtube.com/watch?v=8HwM07hmXhM&t=923s). | Inspect the preview for the intended enclosed cell. A missing cell calls for inspecting the enclosure. Keep tool bodies if later operations need them. |
| A single skin, or a closed solid assembled from sheets | The hull progresses from [Patch at 24:16](https://www.youtube.com/watch?v=OatQR8ug_do&t=1456s) to [Stitch at 26:25](https://www.youtube.com/watch?v=OatQR8ug_do&t=1585s). | For an open skin, free edges should coincide with intended openings. For a solid, confirm closure and resulting body type. [Stitch's unstitched-edge table](https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-STITCH.htm) locates gaps. Compare a gap with the permitted tolerance before changing the join tolerance. |
| Material of a specified thickness on a skin | Maker's Muse covers [offset and thickness at 13:31](https://www.youtube.com/watch?v=9NtoOdXWzEk&t=811s) and [trim and stitch at 16:25](https://www.youtube.com/watch?v=9NtoOdXWzEk&t=985s). The spoon also thickens a trimmed open skin. | Choose which face must stay fixed and which direction can grow. Inspect a section through the tightest bend and through any fit-critical interface. |
| A hollow part derived from a closed envelope | The hull uses [Mirror at 30:32](https://www.youtube.com/watch?v=OatQR8ug_do&t=1832s) before [Shell at 32:09](https://www.youtube.com/watch?v=OatQR8ug_do&t=1929s). | Check the body across the symmetry plane, the intended open faces, and the wall through the tightest return. |

If the preview shows no trim region, start with the [train cab diagnosis](quality-and-repair.md). Stitching can join edges that meet. It does not supply a missing span of surface or smooth an unintended crease.
