# Sketches, patches, and lofts

## Keep plan and elevation tied to the same geometry

In Kevin Kennedy's spoon, the plan sketch owns the outline. He [transfers landmarks into the side sketch at 5:26](https://www.youtube.com/watch?v=hIIT2WPEnuk&t=326s), then draws the handle bend and bowl depth against that construction geometry. A section across the bowl picks up its rim and low point by intersection. The resulting arcs guide the [bowl Patch at 11:27](https://www.youtube.com/watch?v=hIIT2WPEnuk&t=687s). See the [creator's walkthrough](https://productdesignonline.com/fusion-360-tutorials/how-to-surface-model-a-spoon-in-fusion-360/).

**Apply it when** a change to the outline should move a section landmark with it. Decide which sketch owns width, height, and bend location. Where a section has to pass through a known edge, intersect it with the section plane. Compare both views after an edit, especially at the transition between bowl and handle.

## Build a spatial boundary from two views

The Learn It! hull starts with [project organization at 0:39](https://www.youtube.com/watch?v=OatQR8ug_do&t=39s) and [profile tracing at 6:09](https://www.youtube.com/watch?v=OatQR8ug_do&t=369s). Follow the [Intersection Curve chapter at 15:35](https://www.youtube.com/watch?v=OatQR8ug_do&t=935s) and the [3D Sketch and Patch sequence at 23:03](https://www.youtube.com/watch?v=OatQR8ug_do&t=1383s).

**Apply it when** a seam has a distinct path in two views. Give each view a common datum and scale. Use [Intersection Curve](https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-INTERSECTION-CURVE.htm) to derive the spatial curve from the selected sketch and intersecting geometry. Inspect it in each source view and in an oblique view before making it a patch boundary. A curve can follow one silhouette perfectly and still miss an adjoining edge in depth.

## Decide what controls the interior

| Shape requirement | Construction and check |
|---|---|
| The rim is known, but the middle of a broad face is too flat or domed | Add a section at a location where depth is known. Brad Tallis builds [interior paddle sections at 16:44](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=1004s), uses them in the [Patch at 20:20](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=1220s), then [inspects isocurves and curvature combs at 22:28](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=1348s). Inspect between the sections as well as on them. |
| Successive sections are known and a particular side must follow a boundary | Use a Loft with a rail. Verify that each rail actually intersects every section, reaches both end sections, and is tangent-continuous along its path. A crossing seen in one projection can miss in 3D. See the [Surface Loft reference](https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-REF-LOFT-DLG.htm). |
| A handle follows a bent axis and the sections should turn with that axis | Try a centerline Loft. See the [spoon handle at 13:45](https://www.youtube.com/watch?v=hIIT2WPEnuk&t=825s) and the [paddle handle at 37:35](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=2255s). Fusion accepts a single centerline, which need not intersect every profile. Inspect section orientation through the bend. |

If the guide curve itself undulates, inspect its points and tangents before adding more geometry. The paddle lesson covers [spline placement at 4:48](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=288s) and [handle adjustment at 6:54](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=414s). Preserve points that encode a real landmark or direction change.
