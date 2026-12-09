# Worked example · Steam iron housing

![Fusion model showing the grip passage, pointed nose and raised heel](steam-iron.png)

This is an independent build of [Kevin Kennedy's steam iron lesson](https://www.youtube.com/watch?v=8HwM07hmXhM) in Fusion 2707.1.23. The [creator's illustrated walkthrough](https://productdesignonline.com/fusion-360-tutorials/surface-modeling-an-iron-in-fusion-360-intermediate-techniques/) supplies the shape references and modeling sequence. The dimensions below describe this reconstruction. The published views had no calibrated overall length. We chose a nominal 250 mm length and used seven transverse sections and a crown rail to control the outer skin. This is a solid housing study with a through-grip. It has no internal cavity or specified wall thickness.

## Build around the opening

1. Set the sole on XY at Z = 0 and the plane of symmetry on XZ. Loft one broad surface from open arches normal to the length. Put the crown rail through each apex. Extend the feet below the sole and continue the skin beyond the intended heel so both cutters cross it.
2. Project one tilted ellipse from the symmetry plane through the skin. In Trim, select the two isolated side regions. The wrapping exterior spans both sides of the symmetry plane. After trimming, the same outer face should have two inner loops. Selecting only one side leaves a blind recess.
3. Loft a surface from the near trimmed edge, through a smaller ellipse on the symmetry plane, to the far trimmed edge. In this model the middle ellipse was 93 × 31.6 mm with its major axis pitched about 6.8° up toward the heel. A through-opening can look correct from one side even when the return closes or twists inside. Inspect along its axis.
4. Extrude the heel elevation across the full width as a sheet. Its lower end crosses the sole and its upper end extends beyond the crown. Use the trimmed exterior, grip return, heel sheet and sole plane as Boundary Fill tools. Before accepting the cell, check that it contains the lower body, upper bridge and heel, and excludes the center of the grip.
5. Roll the two grip rims after closure. This build took a 2.5 mm radius on the rims and a 1.2 mm radius around the sole and heel junctions. Retire the three sheet bodies with timeline Remove features after their last use. The native history retains their construction and the final component exports as one solid.

## What changed when the loft failed

| Symptom in this build | Smallest useful test | Result and limit |
|---|---|---|
| The API accepted open section inputs, then rejected the exterior when adding the loft. | Keep all sketches, sections and the rail unchanged. Pass each single section curve as `Path.create(curve, ChainedCurveOptions.noChainedCurves)` to `loftSections.add` with `isSolid = False`. | The same geometry built a healthy one-face sheet. Check the section representation before redrawing a rail that already intersects every section. |
| The return failed with `ASM_BAD_UV_SKIN_DIR` when both closed rim sections had tangent end conditions. | Keep the two trimmed edges and center ellipse. Try free ends to isolate the end conditions. | The three-section surface built, and both rims accepted a constant-radius fillet on the closed solid. If the design requires a curvature-continuous blend, revise the support or section layout and test that requirement separately. |
| A Trim or Boundary Fill preview exists but region selection is ambiguous. | Classify regions by their location relative to the symmetry plane or by known material and void probe points. | Two side regions were removed in Trim. One enclosed cell passed the material and void probes in Boundary Fill. In the API, finish a preview with `add` or call the input's `cancel()` if abandoning it. |

## Checks that distinguish a usable housing

- **Recompute and size.** The final component had one solid, 11 faces and 28 healthy timeline entries after Compute All. Its measured length × width × height was 253.56 × 106.39 × 120.88 mm.
- **Through-passage.** Cast three rays across the width at (X, Z) = (126.5, 72.5), (146.5, 75) and (166.5, 77.5) mm. All cleared the housing. Two control rays at X = 146.5 mm, one at Z = 30 mm and one at Z = 107 mm, hit the body below and above the grip. Use controls to catch a misplaced ray or hidden body.
- **Rim quality.** Across 39 two-face grip-rim edge segments longer than 0.02 mm, 468 paired normal samples gave a maximum acute tangent-plane angle below 0.001°. This checks sampled tangency. It does not establish G2 continuity, ergonomic clearance or a manufacturing tolerance.
- **Editability.** In a reopened archive copy, raise the center-plane ellipse by 2 mm and recompute. All entries remained healthy, the center ray remained clear and the sole stayed at Z = 0. Discard the test edit to preserve the original.
- **Exchange.** Reopen the F3D and import the STEP into separate new designs. Both contained one 11-face solid. The STEP passed the same five ray checks. The largest bounding-dimension difference was under 0.004 mm. Compare the same physical-property accuracy setting on both bodies if comparing volumes.
