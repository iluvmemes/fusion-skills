# When and how to use local Sculta

Choose the smallest study whose result could change the construction. A study can stop at diagnosis. Keep CAD untouched during a review or a Sculta-only pass.

| Situation | What to do | When to stop |
| --- | --- | --- |
| Verified dimensions and a clear primitive, bend or feature sequence | Work directly in Fusion. | A held-out section and mating check confirm the choice. |
| Layered mesh, noisy scan or uncertain contact | Survey the original in Sculta. Isolate layers, register sections and test source pairs before fitting. | The reliable datums, disputed areas and missing measurements are identified. |
| One troublesome transition or repeated failed CAD edits | Include the last sound sections on both sides, the complete turn and installed mates. Test the parent with and without the dependent. | Evidence locates the owning feature or shows a measurement is needed. |
| Compound exterior spanning several parts or interacting narrow bands | Prototype the shared form and critical openings. Evaluate the cage, assembled surfaces and cut sequence on copies. | Broad shape, coverage, joins and relevant static interfaces pass, with residuals identified. |
| Native rebuild ready for comparison | Reuse the same stations and witnesses. Compare against the source and the accepted study separately. | Differences are explained and a native edit has been tested where authorized. |

## Establish a repeatable scene

1. Discover the configured local Sculta MCP. Inspect scene membership before evaluation. Check available operations and units in the running tool. If needed, use the local CLI with a saved scene and verify its options with `sculta eval --help`. Check the CAD extension separately only for supported CAD inspection. Never presume it supplies Fusion history. If unavailable, use native sections or local analysis for supported checks and identify what remains untested. Keep source files local.
2. Preserve originals and work on a named branch. Record revision, input identities, units, axes, transforms, part roles, contact expectations and protected boundaries. Check assembled extents and a remote landmark after import. If extracting a scene into separate meshes, apply node transforms once and retain the mapping. Verify any intermediate conversion against the source. Do not fill, weld or smooth the evidence to make it pass an importer.
3. Establish the source baseline using the [comparison protocol](comparison.md). Include separate covers, backings, stationary and moving mates. Identify intended stock over future openings. Save original collision flags even where the source appears defective.

For example, in a fresh local scene with two prepared meshes in millimeters, a minimal Sculta-Pipe check is

```text
units("mm")
skin = load("skin.obj")
mate = load("mate.obj")
clearance(skin,mate)
```

Use paths available to the local process. Inspect diagnostics and confirm both parts loaded. For intentionally open study sheets, if strict validation rolls the trial back, isolate a diagnostic run with open sheets allowed by the local build. Retain its warnings. A returned distance does not certify a valid solid. Keep connected stock together for topology and separate witnesses for clearance.

## Design the trial before fitting

- Name the feature, evidence for its construction, expected failure and protected geometry. Define a visible test and a geometric test. Reserve stations outside the fit. Include endpoints and the far side of the turn.
- Use the [remaining material](feature-order.md#lay-out-the-remaining-material) to plan the cage. Check both grid directions for skew, signed cell reversals, clustered rows and sudden changes in physical span. Test subdivision early. A clean cage can produce a folded limit surface. Protect the evaluated edge in three dimensions, including its ends.
- If the crest continues but section length or landing depth jumps, take a section through the change. Try separate returns under one exterior. If a reflection straddles several sheets, compare a shared parent across the construction joins before adding support. Finish a missing neighbor first. A shelf can change the boundary conditions of the roll above it.
- When intermediate results cannot change the trial plan, batch the baseline and a few alternatives locally. Use Sculta for available geometry and queries, and local scripts for repeatable fitting, sectioning or matched rendering. Keep dimensions, station definitions, tolerances and camera settings in project configuration. Change one factor for diagnosis. Label coupled trials and avoid attributing their effects to a single factor.
- Return a short comparison including rejected trials, missing measurements, fit and clearance changes, plus matched views of representative outcomes. If every trial fails at the same end, correct the common boundary or test setup before tuning individual parameters. Stop when further changes only trade a localized, understood residual for risk elsewhere. Retain the baseline if none improves the requested property without unacceptable loss.

## Preserve and hand off

Save the exact evaluated result, source mapping, control inputs, scripts, execution order, tool versions, diagnostic settings and accepted exceptions. Include any trimming, regridding, joining or point adjustments after subdivision. Reload and compare the saved result at file precision. A cage alone may omit most of the successful correction.

In project notes record the decision the skill changed, prediction, trials, failed alternatives, evidence, remaining uncertainty and next discriminating check. Track repeated bottlenecks separately with proposed inputs, outputs and failure fixtures. Keep prototypes local until they catch a known failure, pass a known good case and transfer to different geometry. Keep visual judgment with the reviewer.

Use the [Fusion handoff](fusion-translation.md) when modeling is in scope. A successful static study leaves functional travel, unseen internals and timeline behavior unproven.
