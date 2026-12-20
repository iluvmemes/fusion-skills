---
name: fusion-product-reconstruction
description: Reverse-engineer products and individual parts in Autodesk Fusion from meshes, scans, photos and measurements. Includes local Sculta analysis, candidate testing and translation into editable Fusion features. Use to choose construction methods, plan shared surfaces and openings, decide where extra spline segments or support loops earn their place, and trace defects to the controlling feature.
---

# Reconstruct a product in Fusion

## Survey before choosing a tool

Define the deliverable and the change it should support. Establish datums, source layers, physical creases, shared spans, openings, narrow sections and installed mates. Identify source defects before fitting. Mark what is observed, measured, inferred or unresolved. Record protected interfaces and reserve independent checks. Ask for missing measurements where hidden geometry affects the decision.

Use Fusion directly for well-defined features. Use the [local Sculta workflow](references/sculta-workflow.md) for uncertain source geometry, interacting surfaces, repeated failed edits or independent verification. A single disputed return may need only a local study. For an unfamiliar assembly check overall coverage and interference before polishing isolated highlights.

## Choose the parent

Follow the contour on the assembled product past the selected face. Where silhouette and slope continue across a future parting gap, build the common exterior through it. One exterior can contain several faces and intentional creases. Where parts share only a seat, axis or opening, share its datum or cutting tool and build their forms independently.

## Read the reference

Register the original mesh to physical datums. Identify the skin, backing, seat or lip being measured. Check taper and direction normal to the sketch datum in orthographic view. Reserve a section through a turn for independent verification. If mesh and photos still support two visible shapes that satisfy the measured interfaces, show matched overlays and ask which to carry forward before shaping that area. See [reference geometry](references/reference-geometry.md).

## Choose the feature sequence

Identify what stays constant over each span, where that changes and what the next operation needs. A surface extrusion can supply a bend, an intersecting face its diagonal boundary, and an offset its wall. Measured twist across the width rules out the extrusion for that span. Exclude stacks of independently traced mesh slices from whole-exterior construction. Use sections to measure and test the form.

## Reconsider the parent as features arrive

Before adding an opening, mate or crease, sketch its footprint on the assembled form. Follow the material that will remain to the next sound section on each side. Ask which earlier assumption the new feature tests. Preserve measured interfaces and accepted shape. Reconsider the guides, divisions and feature order used to achieve them.

If the underlying slope continues through an opening, test a trim. If the surface turns into its rim or adjacent rolls compete for the same narrow strip, plan that material with the opening before refining the parent. Compare the simplest plausible alternatives on the most revealing section. Predict what would disprove the choice and check it before proceeding. See [opening and junction decisions](references/feature-order.md#when-a-new-feature-changes-the-plan).

Inspect the shared form before cutting. Establish a shared opening once, split the parts and set the measured gap. Introduce thickness when a later feature needs the inner face. Add finishing rounds once their supporting edges are stable. See [choosing and combining features](references/feature-order.md).

## Decide how much control the shape needs

Start with the simplest form you can adjust predictably. If changing one bend repeatedly spoils another, or a new feature gives one span two independent jobs, identify what must move and what must stay put. Check placement and spacing. Once the conflict is clear, try the smallest addition that separates those jobs. There is no need to exhaust every arrangement of the existing points.

[Choose the direction and placement](references/feature-order.md#where-to-add-control), then test the intended adjustment. Follow its effect to both ends, including distant corners and mates. Keep the addition when it makes the target easier to shape and preserves required fit and reflection flow. See [a worked comparison](references/decision-cases.md#an-edge-roll-beside-a-broad-panel).

## Compare alternatives and transfer the design

When the next result cannot change the trial plan, batch a few reversible alternatives against the same baseline. Check [shape, reflections, seams, fit and editability](references/comparison.md). Record failed trials and ambiguous readings. Keep the accepted state when a better score hides a worse outcome.

For a studied form, use the [Fusion handoff](references/fusion-translation.md) to translate each region into native features. Keep the original and the accepted correction distinct. Preserve the physical relationships that made the trial work.

## Locate the edit

Start at the finished end of the timeline with mates visible. Compare the last sound state with the first faulty one. Revert a failed trial locally. Correct an earlier error at its owner and roll forward, preserving healthy dependents. Test old workarounds individually after the correction. See [inspection and timeline repair](references/inspection-and-repair.md).

## Verify the result

Repeat the original failing check on the finished assembly. Follow the whole grazing highlight, compare edges across the split, or measure the gap at the lip and working depth as the brief requires. Use the least expensive check that answers the question. For editable work, [test a meaningful parameter change](references/fusion-translation.md#prove-the-edit) when authorized and restore nominal values. Name meaningful parameters, group accepted features by purpose and confirm any requested revision.

The [worked cases](references/decision-cases.md) exercise the choices. The [supporting notes](references/tutorials.md) separate demonstrated operations, construction judgments and project evidence.
