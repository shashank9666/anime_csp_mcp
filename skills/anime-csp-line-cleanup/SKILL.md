---
name: anime-csp-line-cleanup
description: Clean an approved anime rough into editable Clip Studio Paint line art without altering the artist's pose, proportions, expression, or source layers.
---

# Anime line cleanup

**Produce:** clean pencil or ink on an isolated layer above an approved rough. Scope narrowly when the artist asks for one region.

- Identify the locked silhouette, eye angle, pose, and intentional gaps. Mark junctions before committing: the nearer contour wins at overlaps and the farther one stops at a T-junction. Lighten or omit interior marks; reserve heavier strokes for key occlusion edges, casts, or focal contours.
- Use a few confident curves with tapered starts and ends. Avoid broken stair-steps, multiple overlapping approaches and universal thick outlines. Test a stroke at target preview scale before doing the whole drawing. Don't redraw a named feature into a different design as “cleanup.”
- Inspect fill boundaries by testing a local region on a separate layer *only if* the task needs fills. An intentional ink gap is okay if a closed mask or suitable gap setting handles it. Never flood over source linework.
- Keep an unchanged rough for comparison. Draw through `$anime-csp-mcp` on the screenshot-verified draft. If a changed target or partial batch is ambiguous, stop and show the current state.

**Gate:** at both 100% and intended viewing size, the pose and expression match the approved rough, contours join deliberately, and hiding the cleanup layer restores the original unchanged.
