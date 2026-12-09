# Topology for Fusion T-Spline forms

Use this guide when shaping an editable Form cage. Count the sides and incident edges on the cage. A smooth trimmed BRep face can have several boundary edges, so its edge count alone says little about its quality.

## Lay out a shoulder before adding detail

1. In **Create Form**, start with a coarse primitive, face strip or Form Loft. For a loft, select successive profiles in order and choose enough divisions to place the main turns. Choose Surface Loft instead if later edits must follow named sections and rails. Save a coarse copy before refining.
2. Mark the rim, nose, shoulder and place where the shoulder fades. In Box or Control Frame display, use **Edit Form** to run one row of edges along the shoulder. Shape the neighboring row to control how broadly the shoulder blends. Keep rows reasonably even through broad sweeps. Bring them closer where the highlight should tighten and ease them apart where it should fade.
3. Switch to Smooth display and inspect the silhouette from front, side and above. Try moving an existing row before inserting one. If it fixes the shoulder but pulls a protected rim with it, add local control between those features. Repeat the same small move on a copy and check the rim. A planar interface may be easier to finish with a precise cut after Finish Form.

## Read the junction before editing it

| Cage feature | Recognition | Placement and check |
|---|---|---|
| Quad | Four sides around a face. Opposite edges give a strip two directions to continue. | Follow both directions around the next corner. An all-quad layout can still have a star or uneven spacing. Rotate the smooth result to look for a pinch. |
| Triangle or n-gon | Count edges around one face. Repair Body groups triangles and five-or-more-sided faces under NGons. | When a row must terminate, compare an irregular face in a low-curvature region with a local quad alternative. Check the face interior as well as the shared edges. Keep the simpler layout if dividing it moves the bump elsewhere. |
| T-point | A partial row ends against a continuing row. | Use one to confine extra density to the region needing it. Confirm Fusion's marker in Repair Body. Three incident edges alone do not identify a T-point. |
| Star point | An extraordinary junction where the regular grid changes flow. Four edges meet at an ordinary interior grid vertex. | Prefer a slowly turning interior area away from creases and open boundaries. Inspect the smooth highlight through the junction. A valid star can still pinch. |

## Redirect or terminate a row

- **Coarse panel needs finer control on one side.** In Form, use **Insert Point** to connect chosen positions across the transition faces. Remove only the redundant internal edges once the new connections form the intended strips. Spread the transition across several faces when space permits. Test a small vertex move on a copy. The detailed region should respond without dimpling the transition or moving the protected boundary.
- **Insert Edge stops at a bezel corner.** Preview the insertion to find the first face where the opposite edge leads away from the rim. Use Insert Point to make a connection that turns the strip around that corner. Remove the superseded crossing and preview Insert Edge again. It should follow the intended perimeter. Cancel the preview if the extra row itself is unnecessary.
- **Bevel needs to fade.** Select the intended shoulder edges and preview **Bevel Edge**. Offset controls the spacing of the new rows and crown controls the shape between them. Adjust the spacing progressively toward the fade, ending a local row with a T-point if needed. Rotate the smooth view and inspect a cross-section at the runout. A tight crown can consume the room for an inward wall, so test the required thickness on a finished copy.
- **Five-sided face shows a divot.** Save the starting state. Test a different row termination or divide the face on a copy. Compare the same broad reflection and silhouette, including the adjacent face. Undo the split if it only concentrates the defect in the next face.

### Practice a right-angle bezel corner

Use this small flat cage as a topology exercise before editing a curved bezel. In plan, label the inner rim A(0,0), B(2,0), C(2,2), and its outer rim D(0,−1), E(3,−1), F(3,2). Coordinates are in arbitrary grid units. The perimeter runs A–B–C–F–E–D–A. Start with a triangular face A–E–D and a five-sided face A–B–C–F–E sharing edge A–E. These are two faces on the same cage. In a scratch Form use **Face** to draw them, picking shared vertices on the second face.

In **Insert Point**, choose Simple and connect the existing vertices B and E across the five-sided face. Finish the command. Select just the old internal edge A–E and delete it to merge the adjoining triangles. The two remaining face loops should read A–B–E–D and B–C–F–E. Both are quads, and they share B–E. A row halfway between the inner and outer rims now crosses A–D, then B–E, then C–F. Select inner edges A–B and B–C and preview Insert Edge toward the outer rim. Inspect the turn, cancel the preview and compare the smooth shape before adapting the pattern to a real bezel.

## Repair and convert

1. In Form, open **Utilities → Repair Body** and select the body. Yellow T and star markers identify junctions. Red error markers flag invalid conditions. At a suspect junction, try the available star/T conversion only where Fusion offers it. Inspect adjacent rows after each change.
2. If Smooth display shows bunching, inspect Box display for folds, crossed faces, a redundant support row or an accidentally unlinked tangent handle. Correct that cause first. For uneven parameter spacing, try **Make Uniform** on a copy and compare the protected section because the skin can move.
3. For an approved silhouette, compare **Exact** and **Simple** subdivision locally. Exact preserves the shape at insertion but can add rows. Simple can change it immediately. Compare the critical section before moving a new vertex. Keep the lower-density original available.
4. Run **Finish Form**. If conversion fails, return to the indicated region, inspect the cage for an overlap and repair locally. If conversion succeeds, verify the expected surface or solid, critical dimensions and reflection. Run **Inspect → Zebra Analysis**, select the result and rotate the stripes across the junction. A visible pinch still needs attention even after a successful conversion.

## Check symmetry after a local edit

For an already symmetric cage, use **Mirror – Internal** on corresponding sides to relate them. For a modeled half, use **Mirror – Duplicate** across the symmetry plane. Place the center boundary on the plane and use Weld when a single connected cage is required. Make a small edit away from the center and inspect the opposite side. Undo the test move, finish the Form and section across the center. For a smooth seam the section should cross without a corner, and the highlight should flow across it. If the sides pull apart, inspect the weld and center vertices before adding support loops.

[Optional sources and chapter timestamps](tutorials.md#form-topology)
