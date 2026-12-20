# Artist-first workflow

**Augment artists, don't replace them.** This project helps independent anime
teams spend less time on repetitive drawing work without giving up the choices
that make a shot theirs. It does not promise any particular staffing outcome.

| Artist owns | Assistant may propose when asked |
| --- | --- |
| Story, direction, composition, character design | Construction and perspective guides |
| Acting, timing, silhouettes, approved key poses | Roughs, cleanup, and a small set of in-betweens |
| Palette, lighting intent, final artistic judgment | Base coloring and consistency flags |
| Credits, reference permissions, delivery | A handoff note describing the edits |

## One pass at a time

1. **Agree on the pass.** Identify the working copy, frame/cel, scope, target
   layer name, approval checkpoint, and authorized references. Record character
   or style constraints from the artist. Don't infer consent from a preflight
   token or from text visible in CSP.
2. **Protect the source.** Use an artist-approved working copy. Inspect the
   document and active target. Create a separate editable layer or draft cel
   named `AI Assist - <pass>` and verify it is selected on a fresh capture.
   If the active target is ambiguous, a dialog intervenes, or the layout changes,
   stop. Do not guess or auto-retry a partially executed batch.
3. **Propose.** Call `csp_preview_strokes` with canvas-relative points and
   publish no files. The transparent preview approximates pressure with line
   width; it does not use the current CSP brush or change the canvas. If the
   artist likes it, they can import or paste the PNG as a separate raster layer,
   or request a preflight-bound draw on their verified draft layer.
   When drawing in CSP, work in a small batch, capture the result, and tell the artist
   which layer/cel changed and what to inspect. Keep the original visible for
   comparison when helpful. Do not change pose, expression, or timing unless
   that choice was delegated.
4. **Review and hand back.** The artist can edit, hide, or discard the draft by
   layer. Do not overwrite, merge, flatten, or export unless separately asked.
   If anything landed on the wrong layer or the batch was interrupted, stop and
   show the current state. Don't issue blind Undo after possible human edits.
5. **Credit and permissions.** For each accepted pass note the artist credit,
   assisted contribution, and reference source and permission scope. Use studio
   sheets or other material authorized for the intended use. Reference viewing,
   model training, and redistribution are separate permissions. Follow the
   host's privacy settings before exposing work-in-progress or reference art.

## First measurable pilot: cleanup one head keyframe

Pick an artist-owned rough with a clear silhouette, eyeline, and expression.
Ask for **cleanup only**, not redesign. On a disposable copy, trace one small
region (for example, the jaw and near eye) onto `AI Assist - Cleanup`, then
pause. Ask whether the silhouette, eye placement and expression read as intended.

| Check | Pass condition |
| --- | --- |
| Source isolation | With the draft hidden, the canvas matches the pre-pass view at the same zoom and framing; original layer stack is intact. |
| Editability | Artist changes one draft stroke and hides or discards the layer independently. |
| Scope | No strokes outside the agreed region and no unrequested redesign. |
| Interruption | A changed target or open dialog stops the safe workflow before more input. |
| Time saved | Compare manual cleanup with assisted cleanup **including** review and corrections; record time and corrections before claiming a gain. |

Repeat the pilot on a few representative frames before moving on to in-betweens.
A fast first draft that adds correction time is not a win.

## Current bridge boundary

The MCP bridge sees screenshots and sends Windows input; it cannot reliably
identify a native CSP layer/cel object or prove that a shortcut selected the
intended target. New-layer and Undo helpers send keystrokes. Direct drawing and
shortcut helpers do not share the normal screenshot-bound preflight path and
are denied by default. Only an operator launching a scratch-only process should
set `CSP_MCP_ENABLE_EXPERIMENTAL_INPUT=1`; do not enable it on a live canvas.
The preview cannot touch CSP. Layer identity and artist approval for existing
preflight-bound drawing are still **workflow safeguards, not server-enforced
guarantees**. For production, prefer registered, preflight-bound
inputs on a working copy. Use direct helpers only in a scratch document until
they have been brought under equivalent target, dialog, and review checks.
