# Surface quality and troubleshooting

## Read the reflection across a seam

First decide whether the edge is meant to be sharp, tangent, or curvature-continuous. In [CADemist's curved-surface example](https://www.youtube.com/watch?v=HyPPlchDrFI), the creator identifies Zebra Analysis as the final continuity check. The following interpretation comes from [Autodesk's Zebra Analysis guide](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-3F8BA6D3-5DF2-49FA-BE7D-8CCEF718C795.htm).

| At a joined edge | What the reflection suggests | Next decision |
|---|---|---|
| Stripe ends are displaced across the edge | The surfaces meet with a change in tangent direction (G0). | Keep it if the design calls for a crease. For a smooth join, inspect the boundary condition on the feature that made it. |
| Stripes meet but turn abruptly | Consistent with tangent continuity (G1). | If the highlight must flow without a kink, consider a curvature condition where the adjacent face and feature support it. |
| Stripes cross with no visible change in direction | Consistent with curvature continuity (G2). | Rotate the model and change stripe direction and spacing. Check the whole seam and the face interior. Record this as a visual check. |

For a ripple *within* a patch, inspect sections across the ripple. In the paddle lesson, Tallis [displays surface curvature combs at 22:28](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=1348s) and [edits the profile at 24:12](https://www.youtube.com/watch?v=R4SPZHPvqzM&t=1452s). Compare the before and after in the same section and view. Zebra stripes and combs reveal different defects. Neither measures clearance to another part.

## Ease a curved region into a plane

[Smoother Transitions to Flat Surfaces](https://www.youtube.com/watch?v=BFHaQGhxURs) identifies control-point splines as its approach. For a section perpendicular to the join, the tangent at the endpoint should follow the flat if G1 is required. For a G2 transition into a plane, curvature must also approach zero at that endpoint. Inspect the section's curvature comb for an abrupt jump or an overshoot just before the flat. Then inspect the reflection across the completed surface.

In Fusion, a control-point spline is shaped by its control frame. A fit-point spline instead passes through its fit points and exposes handles. See [Fusion's spline definitions](https://help.autodesk.com/view/fusion360/ENU/?contextId=SKT-SKETCH-CREATE-SPLINES). The endpoint and comb checks above are modeling guidance. The creator description does not establish a specific point count or constraint sequence.

## Trace the first failed feature

| Symptom | Where to look first | Evidence or follow-up |
|---|---|---|
| Trim offers no usable region | Inspect the full cutter and target in another view. Check whether the cutter stops short at either end. | In the train cab, compare [the failed intersection at 10:19](https://www.youtube.com/watch?v=LvH9QvdAKWQ&t=619s) with [the extension at 10:35](https://www.youtube.com/watch?v=LvH9QvdAKWQ&t=635s). Recheck the preview before stitching. |
| A fillet fails late in the model | Locate the earliest feature where the affected edge changes. Inspect short edges, nearby intersections, and the result before the earlier fillet. | Tallis flags [an existing cab fillet at 31:42](https://www.youtube.com/watch?v=LvH9QvdAKWQ&t=1902s), investigates the [light tube at 33:51](https://www.youtube.com/watch?v=LvH9QvdAKWQ&t=2031s), then returns to the [cab fillets at 35:09](https://www.youtube.com/watch?v=LvH9QvdAKWQ&t=2109s). These chapter markers locate the investigation. A different model may fail for a different reason. |
| A closed body still shows a crease | Inspect the generating curves and the feature's edge conditions. Closure and reflection quality are separate checks. | In the [iron walkthrough](https://productdesignonline.com/fusion-360-tutorials/surface-modeling-an-iron-in-fusion-360-intermediate-techniques/), Kennedy identifies a front crease and proposes a further guide rail. The improvement is a suggestion in the transcript, with no verified before-and-after result here. |
