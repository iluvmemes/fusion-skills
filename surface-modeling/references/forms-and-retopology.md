# Forms and mesh-guided resurfacing

## Shaping an original form

Use a T-Spline cage when the overall volume is easiest to judge and edit from several views. [CAD Build Fly RC's Forms lesson](https://www.youtube.com/watch?v=M63Gg6NuiUM) describes face edits, symmetry, curvature control, and conversion to a body. Its public description establishes that scope. A detailed cage layout or retopology demonstration has not been verified from this lesson.

**Working guidance.** Identify the silhouettes and any intentional hard boundaries first. Shape a coarse cage against those views. Before adding a row of faces for a local detail, inspect how far the current edit spreads into an adjoining smooth area. At Finish Form, inspect the resulting body type and boundaries before planning trims, fits, or wall thickness.

## Rebuilding against an existing mesh

Here the goal changes. A smooth-looking cage can still miss the reference. The workflow below draws on Fusion Help and is a starting point for retopology. It has not been tested on a scan for this skill.

1. Identify a few sections and landmarks that must survive the rebuild. Keep the reference mesh available. Decide which deviations represent noise and which represent a seam, ridge, or mating surface.
2. In Form, [Face with Object Snap](https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/GUID-CC446C8A-E70D-4DD1-B590-62A5C8583C1A.htm) can place new vertices on the reference mesh and append faces to existing edges. Check the offset and target side, especially where two shells lie close together. Lay out the first strip along a meaningful boundary so later edits preserve it.
3. Where the smooth surface departs from a required section, decide whether moving existing vertices is enough. If more local control is needed, [Subdivide](https://help.autodesk.com/cloudhelp/ENU/Fusion-Sculpt/files/GUID-7B302860-4E06-436A-8680-B91EE1B4688C.htm) offers Simple and Exact modes. Simple can change the existing shape. Exact adds control points to preserve it. Inspect the surrounding region after the edit.
4. Compare the smooth result with reference sections *between* the snapped points, especially at crests and tight returns. Report the location and magnitude of deviations if measured. A vertex touching the mesh provides no bound on the error across the face.

**Coverage gap.** A worked retopology case showing cage layout, measured deviations, and correction of a difficult region would provide evidence beyond the command documentation.
