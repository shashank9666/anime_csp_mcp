---
name: anime-csp-pose-analysis
description: Analyze or diagnose an anime pose before drawing in Clip Studio Paint. Compare standing, sitting, moving, reaching, crouching, and leaning poses; check balance, perspective, hand contact, and head shape.
---

# Anime pose analysis

Use this **before** pose layout or to diagnose an existing rough. It does not ink,
invent hidden landmarks as facts, or edit the source. Follow the main
`$anime-csp-mcp` skill and its anime production guide for the overall workflow.

## Produce a pose card

| Record | Required detail |
| --- | --- |
| **Beat and phase** | What the person is doing and whether this is anticipation, contact, transfer, release, or recovery. |
| **Camera** | Front / three-quarter / profile, high/level/low, horizon or floor plane if applicable. Distinguish camera tilt from head tilt. |
| **Support** | What carries weight now, which contacts are partial or planted, and where the body is traveling. |
| **Masses and axes** | Head aim, rib cage tilt, pelvis line, near/far shoulders and hips. Mark elbows, wrists, knees and ankles on a construction layer. |
| **Depth and overlap** | Which limb is nearer, which segment appears foreshortened, and what hides behind what. |
| **Hand/face** | Wrist-to-palm direction, thumb side, contact if holding; cranial silhouette, jaw/chin, facial centerline, eye axis and gaze. |
| **Review** | One visible success test, largest error if present, and which landmarks are visible, inferred, or unknown. |

Use anatomical left/right for the character and screen left/right for the crop.
On a reference, annotate what you see separately from what you infer; one image
does not reveal a precise 3D joint angle or center of mass. With no reference,
make two small construction alternatives and choose the one whose silhouette
and contacts read. Don't pick a stock pose based only on the label.

## Compare pose families

| Pose | Inspect first | Common false read |
| --- | --- | --- |
| Standing / one hip | Planted foot, pelvis shift, dropped/released free knee, counter-tilt of rib cage. | Two straight symmetrical knees and weight floating between feet. |
| Sitting / resting | Where pelvis meets seat, seat plane and thigh direction, foot support, shoulder/arm relaxation. | Figure floats or both limbs look rigid; bench line cuts through the body. |
| Walking / running | Exact phase, planted vs swinging foot, motion direction and arm/leg opposition. Don't require a standing balance test during flight. | Two identical feet, pelvis parked in place, or unclear transition. |
| Reaching / gripping | Shoulder blade/clavicle motion, elbow path, wrist turn, thumb opposition and object contact. | Arm detached from shoulder or fingers hovering over the object. |
| Crouching / kneeling | Where hips travel, knee direction, ankle/sole or knee/shin contact, chest counterbalance. | Limbs collapse into the floor or joints appear to bend from the wrong point. |
| Leaning / propped | Load path from torso into the shoulder, elbow or hand and onward into the prop. | Prop and hand are merely close, with no visible contact or compression. |

Use projected segment lengths and negative spaces as cross-checks. Differences
may be foreshortening, stylization, or a real error. Identify which before
lengthening a limb. For a static supported pose, check a plausible vertical
load path; for motion, check the force/contact story across neighboring keys.

## Don't pass bad hands or face shapes to cleanup

- **Hand:** make a wrist block, palm wedge and thumb base first. Put knuckles on
  an arc and group fingers by the action. Check wrist orientation against the
  forearm, thumb side against the visible palm/back, and occlusion before counting
  visible digits. For a grip, mark one fixed contact on the prop; the hand must
  close around it and move with it. If tiny or unclear, inspect a larger crop
  or make a separate close study rather than guessing contours.
- **Face:** draw the skull volume and jaw separately, then mark temple,
  cheek break, jaw angle, chin and visible ear. Wrap a common brow/eye axis and
  centerline around that volume. Compress the far side in three-quarter views;
  hide the far eye in true profile. Check silhouette and gaze before details.
  If the jaw is wrong, rebuild the face outline before adding lashes or shading.

## Gate and handoff

Check three views: thumbnail silhouette with features hidden; construction
overlay with supports, joints and occlusions; close crop of the relevant hand
and face. Mark each **pass**, **revise**, or **not visible** and name the first
fix for every revise. If the user only asked for analysis, stop with the card
and the ranked fixes. If authorized to draw, pass the card to
`$anime-csp-pose-layout`; use `$anime-csp-face-hair` and
`$anime-csp-clothing-hands` before cleanup. Do not let an overall silhouette
pass hide a grip, jaw or gaze failure.
