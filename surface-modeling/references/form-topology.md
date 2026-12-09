# Topology for Fusion T-Spline forms

Use the cage to control where the surface turns, how a highlight travels, and how far an edit spreads. These principles apply to faces and edges in the Form environment. A trimmed BRep face can have several boundary edges and still be smooth.

## Place the defining loops first

In the [brush example at 4:01](https://www.youtube.com/watch?v=BAQgvASaOPg&t=241s), the author identifies the rim, the turning point at the nose, and the crease that fades into the handle. Those landmarks determine the first strips of faces. The space between strips can be filled once their paths agree with the intended shape.

For a housing, trace where a shoulder begins, turns a corner, and fades into the sidewall. Run a row of quads along that path. The neighboring row controls how broadly the shoulder blends. Look along both rows in Box or Control Frame display. Through a broad sweep, aim for reasonably even spacing. Closely spaced rows are useful where a highlight must tighten. Ease the spacing back out where the blend widens.

**Add faces when you can name the missing control.** First try moving or sliding an existing row and inspect both silhouettes in Smooth display. If that move fixes the shoulder but disturbs the rim, a local division can separate the two edits. A row of coplanar faces in a deliberately flat region may add nothing. Keep exact planar interfaces when the part requires them. See [the density comparison at 2:30](https://www.youtube.com/watch?v=v5tPnXTjewc&t=150s) and [Learn It!'s span-face demonstration](https://www.youtube.com/watch?v=N9Ztjw5QXic).

## Choose which edits the loft should support

CAD Build Fly RC [compares a Surface Loft with a Form Loft from the same sections](https://www.youtube.com/watch?v=M63Gg6NuiUM&t=491s). Choose the surface feature when revisions should follow named profiles and rails. Choose the [Form Loft](https://help.autodesk.com/view/fusion360/ENU/?contextId=FORM-LOFT-CMD) when a designer needs to move part of the skin with Edit Form. In the [local edit demonstration](https://www.youtube.com/watch?v=M63Gg6NuiUM&t=673s), moving a vertex initially affects too wide a region. An extra edge limits the spread. Removing it later also changes the smooth shape. Check the neighboring silhouette after either edit.

## Know what you are counting

| Feature | How to recognize it | Why it matters |
|---|---|---|
| Quad | A face with four sides | Opposite sides provide two directions in which a strip of faces can continue. A cage made entirely of quads can still have a star vertex or uneven curvature. |
| Triangle or n-gon | Count the sides around one face. Fusion's Repair Body groups triangles and faces with five or more sides under **NGons**. | When a strip must turn or end, try placing the irregular face on a broad area of slowly changing curvature. Inspect the face interior as well as its edges. |
| T-point | A partial row terminates against a continuing row. | It can confine extra detail to one region without propagating a full loop around the body. Three incident edges alone are insufficient to classify the point. |
| Star point | At an ordinary interior grid vertex four edges meet. A star is an extraordinary junction where the grid changes direction or branches. Use Fusion's marker to distinguish it from a T-point. | A star can be valid and still make a reflection harder to control. Prefer a flatter interior region away from creases, sharp curvature changes, and open boundaries. |

[Autodesk explains T-points and stars](https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/GUID-0F2C56D9-6EAE-4A2D-9431-F405A5931380.htm), including their effect on face boundaries after conversion to BRep. The [four-sided faces comparison](https://www.youtube.com/watch?v=GuWUydNKv8s) shows where a divot can appear inside an irregular face. Treat the quad preference as a design choice. The finished reflection and the ability to edit the shape decide whether the layout works.

## Choose the edit from the symptom

| Symptom | Edit to try | Check the result |
|---|---|---|
| A feature needs finer control on one side of a broad panel | Transition from a coarse strip to a finer one over several faces. In [Part 3 at 3:00](https://www.youtube.com/watch?v=oW5t-Q6L33A&t=180s), Insert Point creates new connections and selected internal edges are removed to form quads. Temporary triangles can be useful while redirecting the strip. | Move a vertex in the detailed region. Inspect how far the change spreads and whether the transition itself develops a dimple. |
| A bezel selects as a loop, but Insert Edge stops at its corner | In [Part 56 at 3:00](https://www.youtube.com/watch?v=XD-ZO0BaWzQ&t=180s), the corner prevents a continuous offset. The author redirects the crossing edges with Insert Point and removes redundant segments. | Preview Insert Edge again. [At 6:01](https://www.youtube.com/watch?v=XD-ZO0BaWzQ&t=361s) it follows the perimeter. This is a useful test even if no extra edge is needed. |
| A narrow bevel must fade into a smooth wall | In the [gauge pod at 19:00](https://www.youtube.com/watch?v=kkzzY20ItjM&t=1140s), the author considers ending a row with a T-point, then progressively widens the spacing between the edges. | Compare top, side, and front views. Hide the cage and rotate the smooth body. The ridge should fade along its intended path without pulling the silhouette inward. |
| Splitting a five-sided face shifts a bump into the next face | In the [WRX example at 2:01](https://www.youtube.com/watch?v=cIa52GRaDIk&t=121s), changing which junction is a T-point improves the transition. [At 3:02](https://www.youtube.com/watch?v=cIa52GRaDIk&t=182s), adding a connection concentrates tension inside the face. The author undoes it and keeps the five-sided region. | Compare both layouts from the same angle. Keep the simpler exception if it gives a cleaner transition and leaves the feature editable. |

## Inspect before repairing

1. Open **Form → Utilities → Repair Body** on the form. Yellow T and star symbols identify geometry. Red error symbols flag invalid conditions. A valid star at a visible pinch is a surface-quality problem even if there is no red error. See the [Repair Body reference](https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/GUID-9AA382FA-231B-4B5F-8175-53B7AC95D59C.htm).
2. Where a partial row meets the main grid, inspect whether Fusion interprets the junction as intended. [Repair Body supports local star/T-junction conversion](https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/FRM-UTILITIES.htm) by clicking the point where that change is valid. The [faucet example at 12:01](https://www.youtube.com/watch?v=BAQgvASaOPg&t=721s) shows why a visually poor result can escape AutoRepair. Compare one change at a time. A nearby junction can react to the edit.
3. Inspect the cage in Box or Control Frame and the reflection in Smooth display. If the cage looks evenly spaced but the smooth surface bunches, **Make Uniform** can relax the shape. It can also move a surface that already fits. Compare a copy or saved version before accepting it and recheck the critical section. Use [zebra stripes or curvature combs](quality-and-repair.md) when a highlight matters.
4. If several new loops exist solely to hold an exact cutout or fixed-radius detail, consider finishing the broad Form and building that detail with Surface or Solid features. The [Five Rules lesson at 18:22](https://www.youtube.com/watch?v=v5tPnXTjewc&t=1102s) discusses this choice. Keep the simpler cage available if the overall shape may change.

## Preserve symmetry through a local edit

For an already symmetric body, Mirror – Internal relates the existing sides. For a modeled half, Mirror – Duplicate creates the opposite half from a plane. The [topology tutorial compares these cases](https://www.youtube.com/watch?v=BAQgvASaOPg&t=522s). If the halves must become one connected cage, inspect the center boundary and the Weld option. A mirrored copy can look joined while its center vertices are still separate. After the local edit, check the far side, the center reflection, and Finish Form. See [Fusion's symmetry tools](https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/FRM-SYMMETRY-TOOLS.htm).

## Refine a cage without losing the approved shape

| Decision | Evidence and check |
|---|---|
| Should the next insertion preserve the current skin? | [Part 12 compares Simple and Exact subdivision](https://www.youtube.com/watch?v=cIa52GRaDIk&t=1146s). Simple can change the smooth shape. Exact preserves it at insertion and can introduce extra rows. For an approved fit, save a coarse copy, try the insertion locally, and compare the critical section. Subdividing the whole body makes later silhouette edits harder. |
| Does a local bump need another row? | In the [gauge pod](https://www.youtube.com/watch?v=kkzzY20ItjM&t=892s), the author removes a redundant row and inspects the smooth view before rebuilding the crease. In the [topology overview](https://www.youtube.com/watch?v=BAQgvASaOPg&t=650s), accidentally edited vertex tangent handles can be relinked. Check those two causes before increasing density. Preserve intentionally adjusted handles at a mating surface. |
| Is the bevel ready for thickness? | [Part 56](https://www.youtube.com/watch?v=XD-ZO0BaWzQ&t=478s) distinguishes the bevel offset from its crown. Offset determines the spread of the new rows. Increasing crown tightens the transition and may leave too little room for an inward wall. Check a section at the intended wall thickness before refining the surrounding cage. |
| Does a clean-looking edit convert? | In [Part 3](https://www.youtube.com/watch?v=oW5t-Q6L33A&t=486s), a local division isolates the edit, yet Finish Form flags a problem. Inspect the indicated corner in the cage. The instructor tries Make Uniform and converts again. Recheck shape and fit after any relaxation. |

The [Five Rules backup example](https://www.youtube.com/watch?v=v5tPnXTjewc&t=978s) preserves a low-density version before detailing. This is particularly useful when a silhouette has been approved and later edits inside the same Form feature would be difficult to unwind individually.
