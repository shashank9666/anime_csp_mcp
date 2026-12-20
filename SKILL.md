---
name: anime-csp-mcp
description: Plan anime or chibi artwork from artist-approved references, draw pressure strokes live in Clip Studio Paint through anime_csp_mcp, and prepare editable cel-color layers. Also use for CSP animation layout, key poses, in-betweens, and cleanup.
---

# Anime CSP MCP

Help the artist make the work, not surrender control of it. Use an approved working copy and a named `AI Assist - <pass>` layer or draft cel. Verify the selected layer/cel visually before any mark. Preserve source art; do not overwrite, flatten, or export by default. A preflight token binds an operation, not artist consent. Permission to use a reference here does not cover training, publication, or redistribution.

## Creative workflow: follow the production guide first

Use [Anime production and Makoto Shinkai art direction](docs/ANIME_PRODUCTION_SHINKAI.md) as the default creative workflow. Read **Assistant instructions** and **Review and retakes** for a new shot, then the relevant stage. The drawing subskills are checklists for carrying out that guide, not competing workflows. This skill still owns CSP tool availability, permissions, draft isolation and live-input verification.

- Start with what changes in the shot. Record the action, camera, supports, prop contacts and what must stay fixed. If there is no reference, make an original design study and value thumbnail in the approved medium before any finished strokes. For a recurring character, record front, three-quarter and profile landmarks and expressions; keep unapproved designs provisional.
- On animation work, establish timed rough boards and the key poses before clean lines or in-betweens. Preserve camera, grip, volume and timing from the approved rough. For a still, use the equivalent layout and rough gates; do not add animation just because the guide describes it.
- Work in the smallest complete visual unit: seat and pelvis, head construction, or grip and strap together. Review the readable action and layout before polishing. For color, compare the character against the actual background and pick shadow separation for that shot before adding weather or glow.
- Diagnose the earliest stage where a failure appears. Repair only that region in a separate draft. If two retakes worsen the same problem, stop and show the best intact draft with the issue. Report actual layers/cels changed and only checks visibly passed.
- For a reference-free benchmark, follow **The Empty Seat**, C02. First draw the moment after Nila pulls her bag inward; keep the freed seat visible. Do not start C01/C03, color, or effects unless wanted. The guide supplies approximate landmarks, not final stroke coordinates.

## Choose the smallest art skill for the pass

- No clear reference or pose direction: `$anime-csp-art-direction`, then `$anime-csp-pose-layout`.
- Diagnose or compare poses before drawing: `$anime-csp-pose-analysis`. Use its hand, head-shape, and support checks before cleanup.
- Pose, framing, foreshortening, or support contacts: `$anime-csp-pose-layout`.
- Face angle, expression, eyes, or hair masses: `$anime-csp-face-hair`.
- Uniform, folds, hands, or costume overlaps: `$anime-csp-clothing-hands`.
- Approved rough to line art: `$anime-csp-line-cleanup`.
- Approved lines to flat color and cel shadows: `$anime-csp-cel-color`.

For a new scene, start with a shot card and a construction check, particularly
without a reference. Invoke additional skills only for the current pass. Each
skill returns a specific artifact and a visual gate; fix a failed gate before
continuing. These are separately installable under `skills/` in this project.
This root skill owns MCP capture/input safety and the overall workflow; the
individual skills own drawing decisions. They guide the agent, not the MCP API.

## Default: reference → live rough → editable cel color

1. **Plan the drawing.** Break the reference into silhouette and gesture, head and expression, hair masses, clothing and overlaps, then small accents. Fit the *whole* composition into an inset of the actual drawable canvas before drawing. Sketch the largest shapes first. Use `csp_preview_strokes` for a proposed or uncertain fit; this renders a preview, not native CSP marks.
2. **Draw in CSP.** Call `csp_health`/`csp_capabilities`, focus and capture the target, and check the document, layer/cel, brush, color, canvas edges, and zoom. Send a small pressure-stroke test, then coherent batches through `csp_pen_stroke` or `csp_batch_strokes`. For each batch: exact `csp_preflight` → fresh `csp_capture` → recheck target → execute once → capture and inspect the expected region. Stop on target changes, dialogs, failed preflight, or ambiguous partial completion. Never bypass these checks with experimental quick helpers.
3. **Review the full rough.** A face test is not a finished rough. Check silhouette, proportions, expression, overlaps, clothing, and canvas margins before calling it complete. Pause at the rough when requested, or before an unapproved creative or production transition.
4. **Color beneath the lines.** Block distinct flats, choose one light direction, place hard-edge shadows, then sparing highlights and accents. Keep linework, material/color passes, and Paper separate. Use native fills only when contours and the bucket reference settings are verified; for open rough contours, build closed masks or a separate layered PSD. Open the new copy through the MCP and visually confirm the painting and layer stack in CSP, not just the exported PNG.

Read [live rough and cel color](docs/LIVE_ROUGH_AND_CEL_COLOR.md) before executing this workflow. It covers coordinate mapping, batch recovery, and the PSD ordering check that prevented a blank canvas.

## Other passes


- [Artist-first workflow](docs/ARTIST_FIRST_WORKFLOW.md): delegation, draft isolation, review, credit, and a one-region cleanup pilot.
- [Drawing and pressure reference](docs/ANIME_DRAWING_REFERENCE.md): construction, expression, anatomy and stroke weight. For live work the screenshot-bound controls above take precedence over any scratch-only helpers described there.
- [Animation studio pipeline](docs/ANIME_STUDIO_PIPELINE.md): storyboard, layout, key poses, in-betweens, cleanup, coloring and compositing. Verify frame/cel selection and timeline changes visually; don't infer completed animation from one sketch.

Use registered commands or visible controls when available. If a standard file dialog appears, stop generic input and use the dedicated file-dialog workflow. Do not use Ctrl+S to overwrite the original or loosen profile checks to make a tool run.
