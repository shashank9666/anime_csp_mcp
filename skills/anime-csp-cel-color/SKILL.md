---
name: anime-csp-cel-color
description: Color approved anime linework with flat fills and directional hard-edge cel shadows in Clip Studio Paint; verify the editable layer stack and result.
---

# Anime cel color

Start by judging the figure against the intended shot background at thumbnail size; don't pick skin or clothing values on a blank canvas alone. Separate the hand, face, and story prop from nearby background values, even in a deliberately low-contrast shot. Keep light and weather effects removable. If they pull attention away from the action, turn them off and fix the underlying value design first.

**Produce:** a nondestructive color pass beneath ink, with the source still recoverable. State whether marks were painted live or whether separately prepared color layers were imported. Honor “CSP only”; do not silently switch to external masks or generated art.

1. Choose a palette with distinct light/mid/dark roles and one light direction. Test the flat skin, hair and cloth with ink at thumbnail scale. Keep each material on an independent layer or group if the artist may revise it.
2. If inking left gaps, test the CSP fill reference and gap settings on a small patch. On failure use a closed selection on the draft; if external preparation is allowed, a separate closed-mask PSD is an option. Don't fill blindly through an open edge.
3. Plot clear shadow shapes beneath bangs, under chin and collar, and along inside folds. Keep material boundaries and shadow edges distinct. Use one main shadow value per material at first, then limited highlights where a curved form catches light. On the eyes keep dark pupils and deliberate highlight shape; on hair keep a connected light band following the mass instead of sprinkling gloss on every strand.
4. In CSP inspect the reordered stack after it opens: linework above material groups, shadow/highlight clipped as appropriate, Paper at bottom. Toggle color off to check the source lines. Use `$anime-csp-mcp` for live operations. If a layered file was prepared elsewhere with permission, visual import verification is still required; a parser or composite preview can pass while the Paper layer covers the picture.

**Gate:** character reads in three values, the light is consistent, the edges don't leak, and the correct art is visible in CSP on separate editable layers.
