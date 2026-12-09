# Sketches, patches, and lofts

## Keep plan and elevation tied to the same geometry

In Kevin Kennedy's spoon, the plan sketch owns the outline. He [transfers landmarks into the side sketch at 5:26](https://www.youtube.com/watch?v=hIIT2WPEnuk&t=326s), then draws the handle bend and bowl depth against that construction geometry. A section across the bowl picks up its rim and low point by intersection. The resulting arcs guide the [bowl Patch at 11:27](https://www.youtube.com/watch?v=hIIT2WPEnuk&t=687s). See the [creator's walkthrough](https://productdesignonline.com/fusion-360-tutorials/how-to-surface-model-a-spoon-in-fusion-360/).

**Apply it when** a change to the outline should move a section landmark with it. Decide which sketch owns width, height, and bend location. Where a section has to pass through a known edge, intersect it with the section plane. Compare both views after an edit, especially at the transition between bowl and handle.

## Build a spatial boundary from two views

The Learn It! hull starts with [project organization at 0:39](https://www.youtube.com/watch?v=OatQR8ug_do&t=39s) and [profile tracing at 6:09](https://www.youtube.com/watch?v=OatQR8ug_do&t=369s). Follow the [Intersection Curve chapter at 15:35](https://www.youtube.com/watch?v=OatQR8ug_do&t=935s) and the [3D Sketch and Patch sequence at 23:03](https://www.youtube.com/watch?v=OatQR8ug_do&t=1383s).

**Apply it when** a seam has a distinct path in two views. Calibrate against a known length, then line up identifiable endpoints across the views. The [hull canvases](https://www.youtube.com/watch?v=OatQR8ug_do&t=169s) show why matching scale alone can leave one view shifted. For paired left and right splines, Tallis [places corresponding points at the same stations](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=640s) so both can be moved together in elevation without accidentally introducing twist. Use [Intersection Curve](https://help.autodesk.com/cloudhelp/ENU/Fusion-Sketch/files/SKT-INTERSECTION-CURVE.htm) to derive the spatial curve from the selected sketch and intersecting geometry. Inspect it in each source view and in an oblique view before making it a patch boundary. A curve can follow one silhouette perfectly and still miss an adjoining edge in depth.

## Plan how the adjoining faces will be built

In the [case corner comparison](https://www.youtube.com/watch?v=BFHaQGhxURs&t=571s), similar-looking parent faces produce different curvature maps on the *next* loft. Start by identifying regions a plane, extrusion, revolve, or sweep can describe directly. Build those first so their edges and tangent directions are available to the blend. If a corner loft bunches near one end, inspect its isocurves. Try an intermediate section where the shape is underdefined. If the loft still has to turn sharply across a narrow corner, [split the span and compare the combs](https://www.youtube.com/watch?v=BFHaQGhxURs&t=1115s). An extra seam is worthwhile only if both the interior and the new join improve.

A boundary curve supplies a position. Sometimes the missing input is the *surface direction* at that boundary. CADemist [creates temporary ruled faces](https://www.youtube.com/watch?v=HyPPlchDrFI&t=423s), selects the patch edges individually, then [assigns curvature conditions and checks the reflection](https://www.youtube.com/watch?v=HyPPlchDrFI&t=508s). For a symmetric half-blend, establish the direction the *mirrored half* must match and inspect the joined result across the mirror plane. A nearby construction face may imply a different direction.

## Decide what controls the interior

| Shape requirement | Construction and check |
|---|---|
| The rim is known, but the middle of a broad face is too flat or domed | Add a section at a location where depth is known. Brad Tallis builds [interior paddle sections at 16:44](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=1004s), uses them in the [Patch at 20:20](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=1220s), then [inspects isocurves and curvature combs at 22:28](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=1348s). Inspect between the sections as well as on them. |
| Successive sections are known and a particular side must follow a boundary | Use a Loft with a rail. Verify that each rail actually intersects every section, reaches both end sections, and is tangent-continuous along its path. A crossing seen in one projection can miss in 3D. See the [Surface Loft reference](https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-REF-LOFT-DLG.htm). |
| A handle follows a bent axis and the sections should turn with that axis | Try a centerline Loft. See the [spoon handle at 13:45](https://www.youtube.com/watch?v=hIIT2WPEnuk&t=825s) and the [paddle handle at 37:35](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=2255s). Fusion accepts a single centerline, which need not intersect every profile. Inspect section orientation through the bend. |

If the guide curve itself undulates, inspect its points and tangents before adding more geometry. The paddle lesson covers [spline placement at 4:48](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=288s) and [handle adjustment at 6:54](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=414s). Preserve points that encode a real landmark or direction change.

## Isolate a rail that looks connected in one view

Hide all but the rail and profiles. For each station, get the actual rail crossing with Sketch Intersect. If the rail was created after the profile, make a temporary diagnostic sketch on the same plane at a timeline position where both exist. Project the profile there and intersect the rail. Editing the earlier profile sketch rolls the timeline back before the rail exists. Confirm the point lies **on the profile curve**, including at intermediate stations. A point inside the filled profile is insufficient. If a station misses, constrain the controlling sketch to the intersection in a direction that preserves the design dimensions. Avoid creating a circular reference between the rail and the profile. Preview with one rail, then restore others individually. A centerline changes how the sections travel and is appropriate only if that is the intended control. See the [Surface Loft rail requirements](https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-REF-LOFT-DLG.htm).

## Keep the final outline independent of the loft

A twisted preview can originate in the sections themselves. In the [spoon handle](https://www.youtube.com/watch?v=hIIT2WPEnuk&t=760s), Kennedy puts a section at the start of the bend, centers it on the side profile, and gives it the same width as the rear section. He lofts a broad strip, then uses the plan outline to trim its width. When a handle has to taper and bend, this separates two edits that otherwise compete. Change the bend or bowl depth and check that the dependent shape updates, as in the [spoon edit test](https://www.youtube.com/watch?v=hIIT2WPEnuk&t=920s).

The iron uses a different control. Its [central ellipse](https://www.youtube.com/watch?v=8HwM07hmXhM&t=597s) is an intermediate section between the two sides of an opening. Change that ellipse to tune the throat of the handle while retaining the outside shell as a reference.
