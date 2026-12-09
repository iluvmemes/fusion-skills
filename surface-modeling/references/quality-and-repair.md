# Surface quality and troubleshooting

## Read the reflection across a seam

First decide whether the edge is meant to be sharp, tangent, or curvature-continuous. In [CADemist's curved-surface example](https://www.youtube.com/watch?v=HyPPlchDrFI), the creator identifies Zebra Analysis as the final continuity check. The following interpretation comes from [Autodesk's Zebra Analysis guide](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-3F8BA6D3-5DF2-49FA-BE7D-8CCEF718C795.htm).

| At a joined edge | What the reflection suggests | Next decision |
|---|---|---|
| Stripe ends are displaced across the edge | The surfaces meet with a change in tangent direction (G0). | Keep it if the design calls for a crease. For a smooth join, inspect the boundary condition on the feature that made it. |
| Stripes meet but turn abruptly | Consistent with tangent continuity (G1). | If the highlight must flow without a kink, consider a curvature condition where the adjacent face and feature support it. |
| Stripes cross with no visible change in direction | Consistent with curvature continuity (G2). | Rotate the model and change stripe direction and spacing. Check the whole seam and the face interior. Record this as a visual check. |

For a ripple *within* a patch, inspect sections across the ripple. In the paddle lesson, Tallis [displays surface curvature combs at 22:28](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=1348s) and [edits the profile at 24:12](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=1452s). Compare the before and after in the same section and view. Zebra stripes and combs reveal different defects. Neither measures clearance to another part.

## Diagnose a mirrored seam

First check that the half-skin ends on the mirror plane along the whole seam. Then take a section across the seam, perpendicular to its local direction and containing the mirror-plane normal. For an ordinary smooth crossing, the section tangent at the seam must point perpendicular to the mirror plane. If it approaches obliquely, the mirrored endpoints can coincide exactly while the tangents form a visible corner. Check this at the tight corner and at another station. Preserve any intentional crease.

The [case tutorial distinguishes the mirrored neighbor from a construction face](https://www.youtube.com/watch?v=BFHaQGhxURs&t=819s). Constrain the section to the intended crossing direction, then mirror the result and inspect the reflection and combs on both sides. A matching tangent at one station establishes neither curvature continuity nor fairness along the whole seam.

## Ease a curved region into a plane

[Smoother Transitions to Flat Surfaces](https://www.youtube.com/watch?v=BFHaQGhxURs) identifies control-point splines as its approach. For a section perpendicular to the join, the tangent at the endpoint should follow the flat if G1 is required. For a G2 transition into a plane, curvature must also approach zero at that endpoint. Inspect the section's curvature comb for an abrupt jump or an overshoot just before the flat. Then inspect the reflection across the completed surface.

In Fusion, a control-point spline is shaped by its control frame. A fit-point spline instead passes through its fit points and exposes handles. See [Fusion's spline definitions](https://help.autodesk.com/view/fusion360/ENU/?contextId=SKT-SKETCH-CREATE-SPLINES). In the [straight-to-blend example](https://www.youtube.com/watch?v=BFHaQGhxURs&t=230s), the creator starts the transition earlier than a circular fillet, leaving room for curvature to rise gradually. Count the **interior control points after the endpoint**. For the illustrated spline, aligning the first with the straight establishes tangent direction. Aligning two allows zero endpoint curvature. Aligning three also flattens the rate of curvature change at the join, the G3 target in this example. Constrain the control-frame segments to the line and [link their spacing](https://www.youtube.com/watch?v=BFHaQGhxURs&t=322s) so changing the blend length preserves the end conditions. These counts concern a regular spline endpoint meeting a straight line. They do not certify continuity across an entire 3D seam.

For a curved neighbor, the same alignment would impose zero curvature in the section and could introduce a flat spot. The creator instead [matches a fit-point spline to the curved geometry](https://www.youtube.com/watch?v=BFHaQGhxURs&t=1190s) and adjusts its handles. Inspect the curvature comb at both ends and the highlights at the scale at which the part will be seen.

## Trace the first failed feature

| Symptom | Where to look first | Evidence or follow-up |
|---|---|---|
| Trim offers no usable region | Inspect the full cutter and target in another view. Check whether the cutter stops short at either end. | In the train cab, compare [the failed intersection at 10:19](https://www.youtube.com/watch?v=LvH9QvdAKWQ&t=619s) with [the extension at 10:35](https://www.youtube.com/watch?v=LvH9QvdAKWQ&t=635s). Recheck the preview before stitching. |
| A fillet fails late in the model | Locate the earliest feature where the affected edge changes. Inspect short edges, nearby intersections, and the result before the earlier fillet. | Tallis finds a [small triangular face where the window meets an earlier fillet](https://www.youtube.com/watch?v=LvH9QvdAKWQ&t=1900s). Deleting the old timeline feature removes dependent work, so he undoes that change. At the current timeline position he [deletes the fillet face and lets Fusion heal the solid](https://www.youtube.com/watch?v=LvH9QvdAKWQ&t=2000s). A second failure reveals a light-tube face that stops short. Verify the healed intersection before reapplying the rounds. |
| A closed body still shows a crease | Inspect the generating curves and the feature's edge conditions. Closure and reflection quality are separate checks. | In the [iron walkthrough](https://productdesignonline.com/fusion-360-tutorials/surface-modeling-an-iron-in-fusion-360-intermediate-techniques/), Kennedy identifies a front crease and proposes a further guide rail. The improvement is a suggestion in the transcript, with no verified before-and-after result here. |

## Separate a bad highlight from the wrong fillet specification

On two faces whose included angle changes along a seam, a constant-radius round can look wide at one end and pinched at the other. In the [cab comparison](https://www.youtube.com/watch?v=LvH9QvdAKWQ&t=903s), Chord Length holds the distance between the two fillet boundaries constant. Use it when consistent band width is the intent. If a drawing calls for a radius, retain that requirement. [Autodesk's Fillet reference](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/SLD-FILLET-SOLID.htm) distinguishes the two dimensions.

For a defect away from a seam, pair a curvature map with isocurves. Tallis [locates a dip in the paddle comb](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=1397s) in the same area as a map hotspot. That identifies a section and a profile point to inspect. Reuse the same comb scale, density, and view after editing the profile.
