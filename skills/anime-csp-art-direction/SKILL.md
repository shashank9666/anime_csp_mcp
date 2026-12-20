---
name: anime-csp-art-direction
description: Turn an anime scene prompt into a concrete shot brief for Clip Studio Paint when no approved visual reference exists, or when a reference must be adapted to a new pose.
---

# Anime art direction

Start with the main anime-csp-mcp skill's production guide when available. For a reference-free scene, the shot card is not the first artwork: make a provisional design study and a value thumbnail in the requested medium. Pick the best thumbnail for the story beat; use it as the reference through layout and color. Lock identity landmarks before repeating the same character across cuts. A hand changing position, a prop moving, or space opening up should tell the story without an explanatory caption.

**Produce:** a short shot card before sending any strokes. Include (1) the beat in a verb, (2) camera size, angle and horizon, (3) silhouette and weight anchor, (4) face angle and eye direction, (5) two character-design anchors, (6) foreground/midground/background roles, and (7) a pass/fail check that would catch the wrong drawing. When color is in scope, add a light arrow and three dominant hues.

- A broad label like “Japanese anime” is not a design. Choose the target proportions (naturalistic school-life, chibi, etc.), eyelid shape and line emphasis, hair mass, and a specific clothing silhouette. If the user supplies a style reference, separate what carries over (e.g. layered dark bob and sailor bow) from what does not (e.g. a reaching pose).
- Without a reference, choose two distinct thumbnail solutions. E.g. for “resting on a bench”: side framing, slumped asleep with head against the rail; or three-quarter framing, awake and taking a breath with arms heavy in her lap. Select one that reads at thumbnail size. Don't silently switch “resting” to rigidly posed.
- No generated or imported artwork if the request is CSP-only. Use short CSP construction strokes on a separate draft layer; do not compensate for weak design by adding polish. Use `$anime-csp-mcp` for every live input and the user's approval boundaries.

**Gate:** someone reading the shot card can tell this scene from a generic standing portrait, and the thumbnail expresses the beat with the face hidden. If the pose is ambiguous, revisit it with `$anime-csp-pose-layout`.
