# Worked example · Steam iron housing

![Fusion model showing the grip passage, pointed nose and raised heel](steam-iron.png)

This is an independent build of Kevin Kennedy’s steam iron lesson in Fusion 2707.1.23. The dimensions below describe this reconstruction. The published views had no calibrated overall length. We chose a nominal 250 mm length and used seven transverse sections and a crown rail to control the outer skin. This is a solid housing study with a through-grip. It has no internal cavity or specified wall thickness.

## Sketch inputs in millimeters

Use a new design with design history on. The origin is on the sole datum, X increases from nose to heel, and Y = 0 is the symmetry plane. All coordinates below are in model space. These are our reconstruction dimensions. No canvas is required.

| Section X | Half-width W | Crown height H |
|---:|---:|---:|
| −6 | 4.2 | −3.5 |
| 10 | 12.8 | 21.2 |
| 45 | 30.5 | 65.3 |
| 88 | 44.6 | 96.5 |
| 140 | 52.6 | 114.5 |
| 200 | 53.0 | 120.5 |
| 268 | 46.2 | 121.0 |

- **Arches.** Offset a plane from YZ at each X. Create one open Fit Point Spline through seven points in this order. For angles −90°, −65°, −35°, 0°, 35°, 65°, 90°, use `Y = W × sin(angle)` and `Z = −11.5 + (H + 11.5) × cos(angle)`. Angles are in degrees. For example, at X = 88 and +35°, the point is (Y, Z) = (25.582, 76.968) mm. Each arch runs from (−W, −11.5) to (+W, −11.5) through (0, H) in its local Y–Z section. The first arch intentionally lies below the sole.
- **Crown rail.** On XZ, create a fit-point spline through all seven (X, H) apexes in station order. Verify zero separation where it meets each section. In Surface Loft choose the arches as profiles and this spline as a rail.
- **Handle.** Use two separate sketches on XZ. For the projected mouth, draw a center-point ellipse with center (146.5, 71.5) in X–Z and full axes 144 × 52. For the middle throat use center (146.5, 75) and full axes 93 × 31.6. Both major axes climb 12 mm per 100 mm toward the heel, about 6.84°. In the ellipse tool, the major-axis pick is **half** the listed full length from center. Use half the minor length perpendicular to that direction.
- **Heel cutter.** On XZ, fit one open spline through these (X, Z) points in order: (180, −12.5), (210, 1), (246, 15.5), (250.2, 18.4), (250.5, 21.6), (246, 31.5), (234, 66.5), (217, 132). Surface Extrude it symmetrically to Y = ±80 mm, giving a 160 mm total span. Both sides should project beyond the broadest part of the body.

## Build around the opening

1. Set the sole on XY at Z = 0 and the plane of symmetry on XZ. Loft one broad surface from open arches normal to the length. Put the crown rail through each apex. Extend the feet below the sole and continue the skin beyond the intended heel so both cutters cross it.
2. Project one tilted ellipse from the symmetry plane through the skin. In Trim, select the two isolated side regions. The wrapping exterior spans both sides of the symmetry plane. After trimming, the same outer face should have two inner loops. Use Surface Trim with the mouth ellipse as its cutting tool. If only one region is selected, the opposite rim required by the next feature is missing.
3. Loft a surface from the near trimmed edge, through a smaller ellipse on the symmetry plane, to the far trimmed edge. In this model the middle ellipse was 93 × 31.6 mm with its major axis pitched about 6.8° up toward the heel. A through-opening can look correct from one side even when the return closes or twists inside. Inspect along its axis.
4. Extrude the heel elevation across the full width as a sheet. Its lower end crosses the sole and its upper end extends beyond the crown. Use the trimmed exterior, grip return, heel sheet and sole plane as Boundary Fill tools. On the Y = 0 section the desired cell contains (X, Z) = (90, 20), (146.5, 107), and (230, 30) mm, and excludes (146.5, 75).
5. Roll the two grip rims after closure. This build took a 2.5 mm radius on the rims and a 1.2 mm radius around the sole and heel junctions. Retire the three sheet bodies with timeline Remove features after their last use. The native history retains their construction and the final component exports as one solid.

## What changed when the loft failed

| Symptom in this build | Smallest useful test | Result and limit |
|---|---|---|
| The API accepted open section inputs, then rejected the exterior when adding the loft. | Keep all sketches, sections and the rail unchanged. Pass each single section curve as `Path.create(curve, ChainedCurveOptions.noChainedCurves)` to `loftSections.add` with `isSolid = False`. | The same geometry built a healthy one-face sheet. Check the section representation before redrawing a rail that already intersects every section. |
| The return failed with `ASM_BAD_UV_SKIN_DIR` when both closed rim sections had tangent end conditions. | Keep the two trimmed edges and center ellipse. Try free ends to isolate the end conditions. | The three-section surface built, and both rims accepted a constant-radius fillet on the closed solid. If the design requires a curvature-continuous blend, revise the support or section layout and test that requirement separately. |
| A Trim or Boundary Fill preview exists but region selection is ambiguous. | Classify regions by their location relative to the symmetry plane or by known material and void probe points. | Two side regions were removed in Trim. One enclosed cell passed the material and void probes in Boundary Fill. In the API, finish a preview with `add` or call the input's `cancel()` if abandoning it. |

## Checks that distinguish a usable housing

- **Recompute and size.** The final component had one solid, 11 faces and 28 healthy timeline entries after Compute All. Timeline count can differ in a manual reconstruction. Its measured length × width × height was 253.56 × 106.39 × 120.88 mm.
- **Through-passage.** Cast three rays across the width at (X, Z) = (126.5, 72.5), (146.5, 75) and (166.5, 77.5) mm. All cleared the housing. Two control rays at X = 146.5 mm, one at Z = 30 mm and one at Z = 107 mm, hit the body below and above the grip. For a manual check, place a transverse section at each listed X. Inspect along Y at the stated Z for an uninterrupted clear line. The control heights must cross filled material. Hide the sheet tools so they cannot obscure the result.
- **Rim quality.** Run Zebra Analysis across each filleted rim and rotate the stripes through the whole perimeter. Report any kink or pinch. In the API check, compare tangent planes from face normals at the same points along the joining edges. For the reference build, isolate edges with two adjacent faces, length greater than 0.02 mm, minimum Z above 30 mm, and all Y coordinates either above +10 mm or below −10 mm (use each edge's bounding box). Fusion API lengths use centimeters. The numeric filters in API units are length > 0.002, minimum Z > 3, and either minimum Y > 1 or maximum Y < −1. Obtain the edge evaluator's parameter interval [a, b]. At each of 12 interval midpoints `a + (i + 0.5) × (b − a) / 12` for i = 0 through 11, evaluate the 3D point. Pass that same point to both adjacent faces' `evaluator.getNormalAtPoint`. With the angle θ in degrees between the normals, record min(θ, 180° − θ). Check every evaluator call succeeded and report the largest sampled angle and total count. Across 39 two-face grip-rim edge segments longer than 0.02 mm, 468 paired normal samples gave a maximum acute tangent-plane angle below 0.001°. This checks sampled tangency. It does not establish G2 continuity, ergonomic clearance or a manufacturing tolerance.
- **Editability.** In a reopened archive copy, raise the center-plane ellipse by 2 mm and recompute. All entries remained healthy, the center ray remained clear and the sole stayed at Z = 0. Discard the test edit to preserve the original.
- **Exchange.** Reopen the F3D and import the STEP into separate new designs. Both contained one 11-face solid. The STEP passed the same five ray checks. The largest bounding-dimension difference was under 0.004 mm. Compare the same physical-property accuracy setting on both bodies if comparing volumes.

[Optional source and creator walkthrough](tutorials.md#steam-iron-housing)
