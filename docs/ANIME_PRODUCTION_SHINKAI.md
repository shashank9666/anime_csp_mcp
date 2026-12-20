# Japanese anime production and Makoto Shinkai’s art direction

*A field guide for artists and developers building a drawing assistant in Clip Studio Paint*<br>
Research and practical exercises · 20 December 2026

A student resting on a bench hears a bicycle bell. Before she looks up, she pulls her bag closer to make room. An empty stretch of wood tells us she was expecting someone.

Draw that change with a few rough lines. If the audience understands it, the drawing has already done something important. Rain, clouds and reflected light can then tell us how the moment feels.

**Teach the assistant to preserve a decision across drawings.** The layout establishes where the bench is. The key poses establish why the bag moves. Clean lines preserve the grip. Color makes the space beside the student easy to see. Each stage gives the next artist something concrete to protect.

## Choose a starting point

| What you need | Where to start |
|---|---|
| Understand how a shot moves through a studio | [The production workflow](#the-production-workflow) |
| Study five films through official artwork and interviews | [Five studies in art direction](#five-studies-in-art-direction) |
| Draw a believable character from a written brief | [Drawing without a reference image](#drawing-without-a-reference-image) |
| Paint a luminous sky, wet street and readable face | [Light and weather](#light-and-weather) |
| Test a complete shot with exact timing | [The empty seat](#the-empty-seat) |
| Turn the method into instructions for your MCP | [Clip Studio Paint workflow](#clip-studio-paint-workflow) and [Assistant instructions](#assistant-instructions) |
| Diagnose weak results and measure artist time | [Review and retakes](#review-and-retakes) |
| Inspect the original production materials | [Study desk](#study-desk) |

**Using this with an MCP.** A Model Context Protocol (MCP) server connects the assistant to drawing tools. Keep this guide as a reference alongside your main skill. For a first run, give the assistant the character description, the C02 shot plan and the example request under [Assistant instructions](#assistant-instructions).

**How to read the evidence.** Linked studio pages and interviews describe specific productions. The visual readings below are my observations of the linked artwork. The bench sequence, drawing rules, layer names, palette and timings are original exercises. Adapt them to the artist’s brief. No single studio procedure or color formula covers every Japanese production.

## The production workflow

A **cut** (カット) is one uninterrupted shot. A scene can contain many cuts. A **key drawing** defines a crucial pose or change. A **cel** in a digital workflow is a drawing unit that can remain visible for several timeline frames. An **exposure** is the span for which that drawing is shown. A held face, a moving hand and falling rain may have different exposure patterns in the same cut.

### What different studios teach

| Production source | What it makes visible | What to borrow for a small team |
|---|---|---|
| [Toei Animation][toei] | Planning and script lead into boards, animation, color, backgrounds, CG, effects and finishing. | Give every cut a purpose and a delivery plan before detailing it. |
| [Bandai Namco Filmworks][bnfw] | Boards communicate shots, timing, dialogue, camera and sound. CG can develop alongside drawings. Editing and sound each have distinct jobs. | Give the editor a timed rough cut early. Record which shots need perspective or moving machinery solved. |
| [Studio Ghibli’s layout explainer][layout] | Character and background artists work from the same spatial plan. A moving camera can require artwork extending far outside the display frame. | Approve one layout with camera boundaries, contact points and movement paths. |
| [Kyoto Animation’s job descriptions][kyoani] | Key animators shape the performance. Cleanup and in-between artists refine the acting. Color staff also interpret material, time and emotion. | Preserve the artist’s intent when delegating cleanup, timing or color work. |
| [CoMix Wave Films’ *Suzume* credits][suzume] and [Shinkai’s account of the animatic][animatic] | One director can drive the writing and boards while different artists lead character design, animation and backgrounds. | Maintain one timed reference while letting each specialist improve their part. |

### Follow one cut from script to delivery

The sequence below combines the studio descriptions with [JAniCA’s TV production diagram][janica] and Ghibli’s accounts of [key animation][ghibli-keys] and [cleanup][ghibli-clean]. Read the final column as a suggested review by the lead artist.

| Stage | What the team makes | Question before handoff |
|---|---|---|
| Planning and script · 企画 / 脚本 | A story premise, audience, schedule, resources and a scene broken down into playable actions. | What changes for the viewer during this shot? |
| Design materials · 設定 *settei* | Character views, height comparisons, expressions, prop construction, locations and color references. | Can another artist draw the same character turning around and holding the prop? |
| Storyboard · 絵コンテ *e-konte* | Panels with cut IDs, framing, camera notes, action, sound and duration. | Does the cut reveal something the last cut could not show? |
| Timed boards · ビデオコンテ *video conte* | An animatic that plays rough panels against temporary sound. The amount of detail varies. | Does the pause feel expectant, awkward or simply long? |
| Layout · レイアウト *LO* | The camera view, horizon, staging, relative scale, background drawing, contact points and camera travel. | Do the figure, furniture and ground occupy the same space? |
| Key animation · 原画 *genga* | Poses that define the action, important changes of direction, timing and indications for connecting drawings. | Can a viewer read the action from the key poses alone? |
| Direction and drawing review · 演出チェック / 作監修正 | Direction checks staging, camera and intent. The animation director, or *sakuga kantoku* (作画監督), can correct form, acting and consistency. | Which lines must change, and which deliberate exaggerations must survive? |
| Background art and CG · 背景美術 / 3DCG | Painted environments, foreground overlaps, models or camera guides. These can proceed alongside character work once layout is stable. | If the camera moves, is there enough painted area? Do occlusions and contacts work? |
| Cleanup and in-betweens · 動画 *dōga* / 中割り *nakawari* | Clean keys and new drawings that carry the action along its intended path. A drawing check, 動画検査, catches line and motion errors. | Does the hand still hold the object? Do volumes stay consistent through the turn? |
| Color design, specification and paint · 色彩設計 / 色指定 / 仕上げ | A color scheme, shot-specific color choices and filled drawings checked against those decisions. | Are the shapes filled correctly, and does the character belong in this light? |
| Compositing · 撮影 *satsuei* | Combined character, background, CG and effects elements with camera movement, light and depth treatment. | Does the audience still look at the intended action first? |
| Edit, recording and final review · 編集 / アフレコ / ダビング | Picture timing, dialogue, music, effects, mix, retakes and final delivery. | Does the transition work with the neighboring shots at playback speed? |

**Where work overlaps.** A layout review can send a cut back before key poses are final. Background painters can develop the location while animators refine performance. A preliminary composite can reveal that the sleeve disappears into the seat. Fix the local value relationship while the parts are still separate. The order of recording, drawing and editing varies by production.

### A useful lesson from the drawing desk

Open [Ghibli’s *Tales from Earthsea* production diary][ghibli-clean] and scroll to the three portraits under クリンナップ. Compare the hair tips crossing the eyes, the mouth opening and the collar fasteners. The corrected key contains light construction and colored indications. The clean drawing selects contours. The painted image brings back tone and surface detail without turning every pencil mark into a dark border.

**Try the same comparison on an original head.** Label every rough mark as a visible edge, a color boundary, a construction guide or an abandoned search line. Ink only the visible edges. Put color boundaries on a separate guide. Hide the rough and compare the eyelids and mouth at delivery size. If the character suddenly looks more alert, restore the original lid angle before touching the iris.

## Five studies in art direction

Shinkai’s films reward two kinds of looking. First look at the largest shape and where it sends your eye. Then find the smallest action that changes what the shot means. A sky can occupy most of the image while the story rests on the movement of a hand.

The galleries below belong to CoMix Wave Films. The studies identify images by their contents so they still make sense on a phone. The *Your Name.* and *Weathering With You* examples use promotional key art. The other three use film stills. A poster can teach composition, but it cannot tell us a shot’s duration.

### 1. 5 Centimeters per Second (2007) · Distance and subjective time

**Look at the [snowy train and fabric-grip stills][five].** A thin band of warm train windows crosses a large field of dark blue snow. In the close-up, a hand pinches fabric and the folds run toward the fingers. The first composition makes a person feel small. The second concentrates tension at a point. These are two gallery examples, with no assumption that they are consecutive shots.

**Production account.** [Shinkai described][five-interview] making the three chapters progressively shorter to express how time feels at different ages. Observing a distant rocket launch also informed his use of a moment of quiet. Both decisions turn a personal perception into an editing choice.

**Apply it.** Board a late bus twice. In one version, hold on a deserted road for three seconds and on a tightened grip for one. In the second, reverse the durations. Keep the drawings identical. Ask which version feels like waiting and which feels like worry.

### 2. The Garden of Words (2013) · Color relationships in rain

**Look at the [umbrella, overhead bench and heavy-rain stills][garden].** The warm umbrella sits against a light opening between darker plants. In the overhead view, foliage interrupts the space between two people. In the downpour, detail falls away and the figures read as dark shapes. Rain changes how much of the world we can see.

**Production account.** [Art director Hiroshi Takiguchi][takiguchi] describes the importance of reddish and bluish greys around greens. He also describes observing where water collects on pavement, deciding the sky before the ground, and giving the team colored rough layouts when verbal direction proved insufficient.

**Apply it.** Paint one green tree shape. Duplicate the study, preserving the identical green. Surround one with saturated green pavement and the other with cool concrete plus a grey-brown wall. Compare which tree feels more vivid. Then paint a curb depression and a dry patch beneath a roof before adding a single rain stroke.

### 3. Your Name. (2016) · Two spaces joined by light

**Look at the [official poster][your-name].** Buildings and a grassy slope anchor opposite sides. The two figures stand apart, but a single blue sky spans both places. A narrow vertical light and a crossing horizontal glint organize the gap. Cover the flare with your finger. The shared sky and opposing ground shapes still connect the figures.

**Production account.** In [*Sight and Sound*][bfi], Shinkai discusses observing Tokyo locations, using brightness differences to direct attention and deliberately bringing values closer together for a twilight encounter. A low-contrast scene can be an expressive choice.

**Apply it.** Paint two original spaces, a rooftop and a bus shelter, under the same bank of clouds. Give the first clear value separation. Bring the second closer in brightness, using a gap around the profile to keep it readable. Compare the emotional temperature of the transition. A flare is optional.

### 4. Weathering With You (2019) · The sky has volume

**Look at the [official key art][weather].** The upper area is a relatively uninterrupted sheet of blue. Below it, overlapping bright cloud tops and dark undersides suggest a world with depth. The isolated figure reads because the sky behind the silhouette is quiet.

**Production account.** [Color designer Yoko Miki][miki] describes choosing cel colors against the approved background for individual cuts. [VFX artist Jumi Lee][lee] explains how the team prepared different falling rain, splash, ripple and window-water elements and tested what could be reused. [Animation director Atsushi Tamura][tamura-rain] points out the extra drawing work introduced by people reflected in wet streets.

**Apply it.** Make a dry version, a wet-ground version and a version with active rainfall. Keep the camera fixed. If the second looks dry, fix the reflections, dark patches and drainage. Heavier streaks will hide that problem. When time is short, move the puddle so it reflects a stationary sign instead of a passing crowd.

### 5. Suzume (2022) · One design under changing light

**Look at the [blue waterside profiles, phone close-up and sunlit side view][suzume].** In the blue shot, bright water breaks into small horizontal marks behind dark profiles. In the phone close-up, a distinct light boundary crosses the face. In the side view, pale grasses separate the hair from the background. Each shot finds a different way to make the face readable.

**Production account.** [Shinkai told *VFX Voice*][vfxvoice] that framing, background and sunlight could change the treatment of even an eye. The [compositing team’s breakdown][suzume-comp] shows shot-specific color work, a flare interrupted by a guardrail and light from a glowing prop reaching nearby surfaces. A [separate CG breakdown][suzume-cg] shows the team revising a camera angle in layout and combining painted artwork with 3D geometry.

**Apply it.** Keep one approved head drawing. Make a shaded wide shot and a close study facing bright pavement. Change the reflected light, shadow shape and eye contrast while preserving the jaw, parting and lid design. Switch rapidly between the two. They should look like the same person seen under different conditions.

### Who shapes the character?

The credits help explain why a single prompt for a director’s style gives too little drawing guidance.

| Film | Character design | Animation direction | One useful question |
|---|---|---|---|
| [The Garden of Words][garden] | Kenichi Tsuchiya | Kenichi Tsuchiya | How little linework can carry a restrained expression against layered greenery? |
| [Your Name.][your-name] | Masayoshi Tanaka | Masashi Ando | Which silhouette features identify a character before the face is readable? |
| [Weathering With You][weather] | Masayoshi Tanaka | Atsushi Tamura | How do shoulders, eyelids and mouth shape suggest maturity or uncertainty? |
| [Suzume][suzume] | Masayoshi Tanaka | Kenichi Tsuchiya | What stays constant as the shot scale and illumination change? |

[Shinkai and Tamura discuss][tamura-design] how a character designer’s and animation director’s contributions meet. In [the same interview][tamura-acting], they describe animators physically taking on the expressions they draw. For a small team, act the beat out once. Notice what moves first, what stays still and what happens a fraction later. Give those observations to the drawing assistant.

### How Shinkai tests a scene before final drawings

In [his interview with *Cartoon Brew*][animatic], Shinkai describes building a full-length animatic with temporary performances, breaths and footsteps. Completed shots gradually replace the boards on additional editing tracks.

For a six-second scene, record the cue and rough performance on a phone. Cut three still drawings against that recording. Save the timed version underneath the work in progress. If the polished cut loses the timing of the rough, compare both tracks before commissioning more drawings.

## Drawing without a reference image

For an original character, make the first drawings into a small model sheet. This gives the next attempt something visual to compare against. Keep all studies editable. If the artist supplies an approved design, use its proportions and replace the exercise defaults below.

### Establish identity with three views

**Original exercise character · Nila.** A student on the way home from art class. She has a softly squared chin, a blunt bob ending just below the jaw, a longer lock on her own left, a small triangular clip above her right temple, and a loose blue overshirt. Her satchel has one broad strap and an orange repair patch. At rest her upper lids sit low. When interested, she raises her eyes before lifting her head.

1. **Front.** Draw the skull mass and jaw before the hair. Mark the centerline, brow, eye line, nose base and chin. Set the mouth slightly closer to the nose than to the chin for this design. Compare the spaces between features with the sizes of the features themselves.
2. **Three-quarter.** Turn the centerline around the skull. Wrap the eye line around the same volume. Place both sockets before drawing lashes. Let the far side compress with the turn. Use the bridge and cheek to decide what disappears. Keep the clip on her anatomical right.
3. **Profile.** Check forehead projection, nose, lips, chin and the back of the skull as one silhouette. Locate the ear and jaw hinge. Draw the visible eye as a lid wrapping a volume. Hide the far eye where the head blocks it.
4. **Compare.** Align the three heads at the same scale and pitch. Transfer the eye, nose, chin and hair-end heights on horizontal guides. Record the actual distances in the chosen drawing relative to its skull height, excluding hair. Preserve those relationships when changing scale. Reconstruct the guides in perspective when tilting the head.

**Make two expression pairs.** Draw resting and listening with the same skull. Then draw relieved and politely disappointed with almost the same smile. For the latter pair, change the lower lids, brow tension and shoulder height. Cover the mouth. If the expressions become identical, improve the acting above and below the face.

### Construct the seated body before drawing clothes

| Draw in this order | Specific action | Failure to catch |
|---|---|---|
| Bench | Draw the seat as a shallow box. Extend its long and short edges toward their respective vanishing points. Mark the front lip, back support and ground. | The seat changes depth under the figure. |
| Weight | Place the pelvis on the seat, then the rib cage and head. Let one shoulder settle. Trace the curve of the spine through the masses. | A standing torso has been pasted above bent legs. |
| Legs | Place both knees in space, then ankles and shoe soles. Show the thighs resting on the seat before they clear its edge. Let one foot tuck back. | Both shoes appear to touch different floors or the near thigh is cut short. |
| Arms | Block the shoulder, elbow, wrist and palm before fingers. The relaxed arm rests on the thigh. The hand nearest the bag rests over its strap. | The wrist can only reach the strap by stretching the forearm. |
| Grip | Use a palm wedge, thumb base and grouped fingers. Thread the strap behind the curled fingers and in front of the appropriate palm plane. Check all visible digits. | The strap continues through a finger or moves before tension reaches it. |
| Clothes | Pull fabric from load points at shoulder and elbow. Compress it at the waist, bent elbow and hip. Drop the free hem under gravity. | Evenly spaced folds describe decoration instead of the pose. |
| Hair | Block the skull cap, fringe, side locks and back mass. Give each lock a root, direction and endpoint. Add only the few stray hairs that improve the silhouette. | Hair tips float, the skull shrinks or the fringe hides the change of gaze. |

**Read the pose at three scales.** At thumbnail size, check the space beside Nila and the direction of her gaze. At normal viewing size, check that the hand can reach the strap and the feet feel planted. At 100% pixel view, inspect accidental gaps, doubled strokes and line intersections.

### Control the face with fewer strokes

For this exercise, draw the upper lid in one deliberate sweep. Place the iris partly behind it. Suggest the lower lid with a short accent toward the outer side. Aim both eyes at the same point beyond the frame. Move the pupil and lid together when she looks up. Leave the mouth relaxed until the action calls for a change.

If the face looks startled or hollow, temporarily remove shine, blush and iris texture. Check for a full ring of white around the iris, equally heavy upper and lower lids, mismatched gaze, or an eyebrow raised beyond the listening pose. Fix the structure, then restore only the accents visible at delivery size.

**Line test.** On a spare layer draw a long cheek curve, a tapered hair tip, a short lid and two intersecting straps. Compare them at final size. Keep a little weight at overlaps and let light-facing interior marks recede. For a production requiring uniform line weight, follow the lead artist’s sample. Keep shadow boundaries separate where they are meant to disappear into paint.

## Light and weather

The following recipes translate the film studies into an original outdoor scene. The values and swatches are starting points for experimentation.

### Paint from the sky down

1. **Choose one main light.** For the bench study, a break in cloud sits high on screen right, behind the shelter. Its roof shades the student. The open street provides cooler fill. Draw a light arrow on a guide layer.
2. **Block three large values.** Make the opening beyond the bench light, the walls and wet street middle value, and the shelter plus figure dark. Leave a quiet patch of middle value behind the moving hand. Test in greyscale.
3. **Shape the sky.** Establish a sky gradient, then a single cloud bank with a light-facing top, a broad midtone and a cooler underside. Vary the contour with a few large masses and smaller breaks. Soften selected edges where the cloud merges with haze. Leave clean sky near the focal silhouette.
4. **Repeat the light on the ground.** Paint a broken strip of brightness on wet pavement and a small lit edge on the bag where it projects beyond the shade. Check the roof’s shadow before lighting any part of the face.
5. **Organize distance.** Group far buildings into broad shapes with less contrast in this humid air. Keep the middle distance specific with one shutter, a route board and a drainpipe. Reserve crisp small detail for the fingers, strap and repair patch.
6. **Place the character in the air.** Give the underside of the jaw a trace of reflected pavement color. Keep contact shadows tight beneath the bag and at the shoes. Use a broad cel shadow to explain the head turn. Preserve a clean eye shape.
7. **Add optical effects last.** Make a separate masked layer for glow around a bright source. Block direct light where the post or roof interrupts it. Toggle the effect off. If the composition disappears, repair the value grouping underneath.

### Turn an ordinary location into a painted background

The [*Weathering With You* CG team](https://jp.ext.hp.com/techdevice/technology/weatheringwithyou_01/) describes how location photography informed both painted backgrounds and 3D reconstruction. Try this with a street you know. If there is no photo, use the same sequence with a sketch or a simple perspective blockout.

1. **Keep the spatial evidence.** From your own photograph, identify the eye level, curb direction, shelter depth, sign height and one familiar object that establishes scale. Put these on the layout. Hide the photo and block the view in five large shapes.
2. **Select three local details.** For this setting, use the edge of a Telugu route board, a repaired corrugated roof and a rain-darkened strip of concrete beneath a downpipe. Use verified lettering if words will be legible. Keep the location recognizable without filling every shopfront.
3. **Edit the view for the action.** A post emerging from the head or a high-contrast sign behind the fingers will fight the performance. Adjust the camera or reposition the obstruction in the drawing. Keep the spatial change consistent in the reverse view.
4. **Choose where edges disappear.** Separate the near hand from the strap with a crisp overlap. Let a far roof blend into haze. Paint one or two sharp leaf clusters near a silhouette break and merge the rest into broad foliage.
5. **Test a different time of day.** Hide sunlit accents. Make the shelter lamp the brightest small shape, repeat its color faintly on the bag buckle and break its reflection across the wet curb. Keep the far street cool. In the night version, the opening beyond the seat may become dark enough to require a lighter seat edge.

**A useful diagnostic.** Shrink the image until the lettering disappears. If the shot loses its identity, look for a more distinctive shelter silhouette, street slope or pattern of light. Extra texture rarely solves a missing shape.

### A small color script

These are original sRGB swatches for a Hyderabad bus shelter. They are not samples from a film. A color script is a sequence of small painted studies showing how the light and mood evolve.

| Lighting study | Sky or opening | Midground | Deep shade | Accent | What to test |
|---|---|---|---|---|---|
| Rain still falling | `#C5DBDF` | `#738E92` | `#263C50` | `#C87554` | Can the rust-colored patch stand out with almost no direct sunlight? |
| Rain just stopped | `#D8ECF2` | `#77978C` | `#25394B` | `#F29A55` | Does the gap by the bag catch the eye once it opens? |
| Late warm break | `#FFE0AB` | `#A68D89` | `#393555` | `#FFC36B` | Does a strip of sun lead toward the empty place without bleaching the face? |

Choose **one** lighting study for the six-second sequence. The three alternatives let an artist compare moods. Running through all three would imply a major change in weather.

### Give each weather element a job

| Element | Drawing method | Check in motion |
|---|---|---|
| Far rainfall | Group fine soft streaks into a distant veil. Lower the contrast of buildings behind it. | The veil stays behind the sheltered figure. |
| Near rainfall | Use fewer, larger strokes with a common wind direction and irregular spacing. Mask the roof. | The same cluster never slides intact over the whole screen. |
| Roof runoff | Collect water at one low point. Stretch a bead, detach it, then leave a smaller bead. | A drop starts at the edge and lands below it after a visible delay. |
| Puddle | Decide which surfaces the water could reflect. Paint broken reflected shapes inside the wet area, then interrupt them with texture. | A ring starts at the impact point, widens in perspective and fades. |
| Damp street | Use darker patches, interrupted sky reflections and a drier strip under the awning. | The exposed and sheltered areas stay distinct after the rain stops. |
| Wind | Establish direction with one loose strand or a small paper tag. Let flexible parts lag behind their attachment. | Independent elements share the gust without moving in lockstep. |

For a clear test, start with the **rain just stopped** version. Use residual roof drips and a puddle. Omit falling streaks so the viewer can read the hand.

## The empty seat

**Original six-second storyboard · Hyderabad, after a monsoon shower.** Nila waits under a small bus shelter. A familiar double bicycle bell makes her clear a place beside her. The rider goes past. She leaves the seat empty.

The emotional turn is that she leaves the space open. An extra tear, caption or spoken explanation would compete with that choice.

### Storyboard and sound

| Cut | Time | Framing and staging | Action and sound |
|---|---|---|---|
| C01 | 0–2 s | Locked wide view from across the pavement. One shelter post at left. Nila sits left of center. Her bag takes up the place on screen right. | A roof drip hits a puddle. A double bell begins off screen right near the cut. Her gaze stays lowered. |
| C02 | 2–4 s | Medium three-quarter view from the same side. Keep face, hand, bag and empty end of the bench visible. | The hand closes, strap tightens, bag slides toward her, then her eyes rise toward screen right. A cloth scrape follows the first pull. |
| C03 | 4–6 s | Return to the wide layout. Preserve the bag’s new position. A passing wheel briefly crosses the near edge from right to left. | The wheel sound recedes. Her grip softens. Hold the newly empty place through the last half-second. |

**First still to draw.** Use C02 just after the pull. Cover the bag and then uncover it. The audience should see that the empty place is large enough for a person. If the patch is the only thing anyone notices, reduce its brightness.

### Concrete layout for C02

Use a 1920 × 1080 landscape frame, with positions measured from its top left. These guides define a single composition. They are approximate targets to refine by drawing, never a list of points to connect.

| Landmark | Starting placement | Reason |
|---|---|---|
| Eye level of the camera | 43% of frame height | The camera is above the seat and below the student’s eyes. Keep the seat surface visible. |
| Center of the head | 34% across, 28% down | Leaves room to look toward the road. |
| Pelvis contact | 36% across, 72% down | Establishes a fixed seated pivot. |
| Bag center | From 65% to 49% across, around 66% down | A visible slide along the seat, with a small height change following perspective. |
| Clear seat after the pull | Roughly 59–87% across | A readable space opens to the right of the bag. |
| Bright road opening | Behind the far end of the bench, away from the eyes | Gives the gaze a destination and separates the empty seat from the wall. |

Draw the seat edges first, then fit the fixed pelvis and moving bag to their plane. Keep the bench close to frontal so the bag covers a short depth range. Allow the near shoulder to travel with the pulling arm. Leave the far shoulder quieter. If the arm cannot reach the strap in the starting pose, move the strap loop toward the hand or change the lean before altering anatomy.

### Exposure sheet for C02

Use a 12 fps timeline with positions 1–24 inclusive. The eight drawings below share one animation track containing Nila, the bag and its moving contact shadow. Hold the background on a separate static layer. The head and body proportions come from the same model sheet throughout.

| Frames | Count | Cel | Bag travel | Drawing and timing instruction |
|---|---:|---|---:|---|
| 1–4 | 4 | A01 | 0% | Hold the resting pose over the end of the bell. Loose strap, lowered gaze. |
| 5–6 | 2 | A02 | 0% | Curl fingers around the loop. Keep the base of the bag planted. |
| 7–8 | 2 | A03 | 0% | Lift the wrist just enough to take up the slack. Bring the elbow in. |
| 9–10 | 2 | A04 | 15% | Start the slide. The upper bag leans toward the pull before the bottom catches up. |
| 11–12 | 2 | A05 | 60% | Largest spacing. Keep the thumb on the same section of the strap. |
| 13–14 | 2 | A06 | 92% | Brake the slide. The shoulder settles and the free strap end continues slightly. |
| 15–17 | 3 | A07 | 100% | Bag arrives beside the hip. Lift the eyes toward the sound. |
| 18–24 | 7 | A08 | 100% | Lift the chin a little, soften the grip and hold. Preserve the space beside her. |

**How to read the sheet.** The 24 timeline positions last two seconds and use eight distinct drawings. The travel percentages measure how far the bag has moved along its path. For example, at 60% travel, its center is about 55.4% of the way across the frame. The tight spacing at the ends and larger jump in the middle create acceleration and braking. Draw the wrist on its own arc, constrained by the strap.

**At 24 fps**, double each exposure to preserve screen time. Each cut now has 48 timeline frames. The sequence has 144. [CELSYS specifies a 24-frame animation limit in PRO and DEBUT][lineup]. For those editions, use separate 12 fps documents per cut and assemble the three exports in an editor. With EX, a longer timeline is an option. No additional drawing is necessary simply to change the playback timebase.

**Pencil test.** First play A01, A03, A06 and A08 at their planned starting frames. Next add the remaining drawings. Watch silently, then with the bell and scrape. If the bag looks motorized, inspect whether the hand takes up slack and whether the bag’s base starts too soon. If the action reads but feels rushed, shift time from the final hold to the initial reaction and keep the total duration fixed.

## Clip Studio Paint workflow

CSP is the drawing environment for these exercises. The cited films used a range of production tools. A feature in the CSP manual may be absent from an unofficial MCP server. Inspect the server’s available tools before choosing an execution method.

### Set up the cut

1. Create a working copy for C02. Keep the artist’s original file and layers intact. Confirm document dimensions, timeline rate, playback range, active frame and target layer.
2. Check coordinate mapping on a temporary layer. Place three small marks at widely separated, non-collinear canvas positions. Compare with the expected locations. Remove the test layer. If the marks miss, check zoom, pan, display scaling, rotation and mirroring before drawing. Recheck after changing the view.
3. Draw the layout. Use a [perspective ruler][ruler] for the bench if available, then disable snapping for the character. Save a thumbnail and the full layout as comparison views.
4. Set up a rough pass with the timing above. Use [onion skin][onion] to judge the neighboring exposures and the [light table][light] for selected keys or approved views. A transformed light table reference leaves the source image intact.
5. Keep the rough timing while making the clean pass. Choose an actual drawing layer inside the current cel. Review the clean line over a neutral background before filling.
6. For editable strokes, use a [vector layer][vector] when supported. Use raster layers for paint. CSP’s Fill tool cannot paint directly on a vector layer. Set the intended contours as [reference layers][reference] and configure the [Fill tool][fill] to use them. Inspect the fingers and seams for leaks before filling the full cut.

### Suggested layer order

The table runs from top to bottom. For a single illustration, use ordinary layer folders in place of animation folders.

| Layer or folder | Type | Contents |
|---|---|---|
| `90_REVIEW` | Ordinary folder, hidden on export | Corrections, artist notes, contact points, camera guides and light arrow. |
| `80_FOREGROUND` | Static layers or independent animation folder | Nearby post or passing wheel only when it crosses the action. |
| `70_LIGHT` | Masked layers | Local glints or controlled glow. Keep this removable. |
| `60_ACTOR_CLEAN` | Animation folder | Cel folders A01 through A08. Each includes the student, bag and moving contact shadow. |
| `50_ACTOR_ROUGH` | Animation folder, hidden on clean export | Rough poses with matching exposures. Preserve the artist’s keys. |
| `40_BENCH` | Ordinary folder | Seat, backrest, supports and fixed shadows. Split off a front edge only where it truly occludes the actor. |
| `30_WEATHER_REAR` | Optional animation folder | Distant effects, roof runoff or ripples behind the actor. |
| `20_BACKGROUND` | Ordinary folder | Road, architecture, trees, cloud bank and sky. |
| `10_LAYOUT` | Ordinary folder, hidden on export | Approved perspective, seat plane, pose construction and initial value study. |

Inside each clean cel folder use `INK`, `LIGHT`, `SHADE`, `FLATS` and `CONTACT` from top to bottom. Constrain light and shade to the painted silhouette. Keep the ground contact below the flats. A changing contact shadow belongs with the moving object for this exercise. Keep any shadow cast on the bench within its receiving surface.

**If you cannot draw on a cel**, check that its folder name matches the timeline assignment and that the drawing layer inside it is selected. A regular layer folder inside an animation folder can serve as one multilayer cel. CSP does not permit an animation folder inside another animation folder. See [CELSYS on folders and cels][cels].

### Match the task to the available tools

| If the MCP can do this | Use it for | If the capability is missing |
|---|---|---|
| Read canvas and layer state | Verify target document, frame, coordinates and visibility before a batch. | Limit work to a known blank target. If the destination is uncertain, provide a drawing plan and identify the missing state. |
| Draw pressure-aware paths | Long contour sweeps and tapered ends. Test what the brush actually produces. | Use a tested fixed-width stroke. Keep accents separate and editable. |
| Create and isolate layers | Keep roughs, corrections, paint and effects separate. | Work on an available dedicated duplicate. Never erase through the source to simulate isolation. |
| Capture a canvas preview | Compare the result at thumbnail scale and inspect a crop. | Use an available preview export. If there is no visual readback, mark the drawing unverified. |
| Assign cels and read timing | Build the exposure sheet and verify playback. | Prepare numbered drawings and a timing sheet for assembly. Report that timeline assignment remains manual. |
| Undo a known batch or restore a checkpoint | Revert failed work on the assistant’s own target. | Preserve the failed version and start the corrected pass separately. Avoid blind repeated undo. |

## Assistant instructions

The following passage is designed for use alongside an existing `SKILL.md`. Its terms describe drawing actions. Map them to the real tools available in the current session.

> Work in Clip Studio Paint on editable layers. Use strokes and paint operations for the requested artwork. Preserve all source artwork and artist revisions. Follow the artist’s requested stage, design sheet and established shot timing.
>
> Identify the action, subject, camera, support surfaces, light source and elements that must stay fixed. When the brief supplies no visual reference, draw a small original design study and a value thumbnail first. Treat the selected study as the reference for the rest of the cut. Mark an unapproved design as provisional.
>
> Verify the canvas and tool state. Execute the smallest complete visual unit that can be checked, such as the seat and pelvis, the entire head construction or the hand and strap together. Inspect the actual canvas after each unit.
>
> For a rough drawing, finish when weight, gaze, silhouette and intent read clearly. For cleanup, preserve the approved action and correct only unintended deviations. For color, evaluate the character against the background. For animation, compare earlier and later poses and play the cut at the intended rate.
>
> When a check fails, identify the first stage where the error appeared. Repair only the affected region on a separate layer or revision. Recheck against the same view. If two attempts make the same defect worse, restore the best recoverable version and document the unresolved issue for the artist.
>
> Keep creative alternatives separate from approved drawings. Deliver the requested stage with a short record of changed layers, frames inspected, unresolved problems and manual work still required. Only describe a visual check as passed if the result was visible.

### Route each request to one drawing task

| Request | Inputs to keep visible | Produce | Stop when |
|---|---|---|---|
| Design a character | Written brief and identity landmarks | Front, three-quarter, profile and two expressions | The turn preserves head volume and asymmetric features. |
| Draw a layout | Board, camera direction and prop scale | One perspective drawing with staged figure and camera bounds | The weight and contacts work in the whole frame. |
| Rough a performance | Layout, model sheet and timing cue | Keys plus the breakdown that explains the path | The intent reads in a silent pencil test. |
| Correct a drawing | Approved target and actual preview | A localized correction overlay | The stated issue is resolved and adjacent details remain intact. |
| Clean and in-between | Corrected keys and exposures | Clean cels, required intermediate poses and timing | Lines, volumes, contacts and motion survive playback. |
| Paint the shot | Approved layout, sky and local colors | Background, flats, shadow and accents | Character and setting share a believable light source. |
| Composite and review | Separate elements and adjacent shots | Reversible effects, review export and notes | The action survives with effects on and the cut joins cleanly. |

**Example request for a first trial**

> Draw C02, cel A07, from *The empty seat* as a rough in Clip Studio Paint. Use the original Nila design in this guide with no external image. Draw the seat plane, seated mannequin, bag and strap before the face. Her eyes have just lifted and her chin is still low. Keep the cleared seat visible. Inspect the drawing at thumbnail size and inspect the hand at full size. Preserve the construction layer. Finish at the corrected rough stage and report exactly what you could verify.

## Review and retakes

### Repair the earliest mistake

| Symptom | Inspect first | Smallest useful correction |
|---|---|---|
| The person looks pasted onto the bench | Pelvis, seat thickness, front lip and foot plane | Redraw the seat and pelvis together. Add contact shadow only when the shapes touch. |
| The three-quarter face looks unsettling | Centerline, far socket, iris coverage and brow tilt | Hide highlights. Rebuild the far lid around the turned skull, then align the gaze. |
| The face changes identity across drawings | Jaw width, fringe roots, feature heights and head volume | Align the skulls on a light table. Repair the drifting landmark and keep expression changes. |
| The hand slides over the strap | Thumb contact, wrist arc and slack | Mark a stitch on the strap and keep the same fingertip on that stitch throughout the pull. |
| Clean lines feel stiff | Shoulder angle, asymmetry, mouth corners and overlaps | Overlay the approved key and recover the gesture lost in cleanup. |
| A detailed background swallows the character | Contrast immediately behind the silhouette | Simplify a narrow region of competing detail. Keep the rest of the location specific. |
| A sunny sky looks disconnected from the street | Ground reflections, cast shadows and bounce | Repeat a patch of sky influence on the road and a nearby shaded surface. |
| Rain looks like a screen filter | Roof coverage, impact points, scale and depth | Remove streaks from sheltered areas. Add one timed drop and its impact. |
| The animation flickers | Cel assignment, exposure lengths, wandering line weight and fill holes | Step through the offending range. Check line-only and flat-color playback separately. |
| The drawing changes after zooming | Canvas-to-screen mapping | Stop the batch. Repeat the temporary registration test before touching the artwork. |

### Test whether the assistant actually saves time

Use the same brief, framing, output size and finish level. Run the three conditions on comparable poses, rotating their order across artists or sessions to reduce practice effects.

| Trial | Starting material | What it helps isolate |
|---|---|---|
| A · Artist baseline | Brief, ordinary CSP tools and the artist’s usual references | Time and quality under normal working conditions. |
| B · Assisted, text only | Brief and this guide, with the assistant creating a provisional model sheet | Whether the workflow supplies enough direction without an external image. |
| C · Assisted, approved design | Same brief plus an artist-approved model sheet | How much a stable visual reference reduces drift and cleanup. |

For a separate **skill comparison**, repeat trial B with the previous instructions and the new instructions on matched poses. Keep the model, available tools, brush, canvas, reference access and review criteria fixed. Save the first rough, corrected rough and final approved version. Compare several attempts because a single good result can be misleading.

Have the artist score each item **0** for redraw, **1** for a local repair or **2** for acceptable. Record the reasons alongside the score.

- [ ] **Acting.** A viewer understands that Nila made room for someone.
- [ ] **Identity.** Head shape, hair, clip and satchel survive changes of view.
- [ ] **Weight.** Hips, shoes and bag sit on their intended surfaces.
- [ ] **Contact.** Fingers hold the strap through the change in tension.
- [ ] **Timing.** The pull starts before the eyes lift. No accidental sliding or missing frames.
- [ ] **Light.** The figure, bench and street respond to one weather condition.
- [ ] **Editability.** The artist can change a hand, color or exposure without rebuilding the cut.

Only score criteria relevant to the requested finish. A single rough cannot demonstrate playback. Record untested items separately. An excellent sky cannot cancel a failed grip in a shot about moving a bag.

**Count the artist’s time through approval.** Add setup, direction, review, manual correction and finishing. Track unattended processing time separately, as well as total elapsed time. For example, a 30-minute manual rough compared with 6 minutes of direction, 5 minutes of review and 14 minutes of repair saves 5 artist-minutes. That is about 17% for this hypothetical case. If the first pass takes longer to fix than to draw, record the loss.

**Example retake note**

> C02 · A04–A06 · Hand and strap · Proposed correction<br>
> At A05, the thumb jumps to the far side of the repair stitch. Keep the wrist path and bag timing. Redraw only the thumb overlap and the two adjacent strap edges on a correction layer. Compare A04, A05 and A06 at full size, then play the cut with the correction on and off. The artist decides which grip to keep.

**Small-studio handoff.** Keep the source, assistant proposal and approved revision distinguishable. Record the responsible artist, the design revision, timing, reference permissions and any open corrections. Let the artist decide what is accepted. Use the trial results to choose which tasks to delegate and which skills need more practice.

## Study desk

These links open the underlying material. Japanese-language sources are marked **JA**. Start with the drawings, then read the explanation.

| Study session | Primary material or interview | What to examine |
|---|---|---|
| Trace a cut through departments | [Bandai Namco Pictures’ illustrated process][bnp] **JA** · [Toei’s production overview][toei] · [JAniCA workflow PDF][janica] **JA** | Locate the handoff into background art and where the separate elements meet again. |
| See what a layout contains | [Studio Ghibli layout PDF][layout] **JA** · [CELSYS digital layout tutorial][csp-lo] | Compare the visible frame with the paper or canvas required for camera movement. |
| Understand a retake | [Ghibli’s corrected keys][ghibli-keys] **JA** · [Ghibli’s clean drawings][ghibli-clean] **JA** · [CELSYS key animation tutorial][csp-keys] | Identify what the reviewer changed and what the cleanup artist kept. |
| Practice spacing | [CELSYS in-between tutorial][csp-between] | Compare equal spacing with an intermediate pose closer to one key. |
| Study a director’s rough cut | [Shinkai on storyboards and scratch sound][animatic] | Listen for where a breath, step or pause would change the pose duration. |
| Study weather and color | [Shinkai on observing clouds][skies] **JA** · [Takiguchi on greens and greys][takiguchi] **JA** · [Miki on color design][miki] **JA** | Write a one-sentence lighting intention, then paint a three-value study. |
| Inspect effects in layers | [Rain elements for *Weathering With You*][lee] **JA** · [CG layout][suzume-cg] **JA** · [Compositing for *Suzume*][suzume-comp] **JA** | Find one effect that changes a neighboring surface and one that an object blocks. |

**Best first milestone.** Produce two editable roughs of the same character, A01 and A07. Put them side by side at small size. Show them without the brief and ask what the student just did. If someone says she made room for another person, the assistant helped tell the story.

[kyoani]: https://www.kyotoanimation.co.jp/recruit/job/
[toei]: https://corp.toei-anim.co.jp/en/company/animation_production.html
[janica]: https://www.janica.jp/press/20170628_CJ-haifusiryo.pdf
[layout]: https://www.ghibli.jp/docs/layout.pdf
[ghibli-keys]: https://www.ghibli.jp/ged_01/30special/000594.html
[ghibli-clean]: https://www.ghibli.jp/ged_01/30special/000595.html
[bnp]: https://www.bn-pictures.co.jp/business/making.html
[bnfw]: https://www.bnfw.co.jp/recruit/jobs/making/
[animatic]: https://www.cartoonbrew.com/feature-film/suzume-director-makoto-shinkai-talks-about-writing-and-storyboarding-his-own-films-236380.html
[five-interview]: https://www.creators-station.jp/interview/seehim/11441
[suzume]: https://www.cwfilms.jp/en/products/article/suzume.html
[five]: https://www.cwfilms.jp/en/products/article/5cm.html
[your-name]: https://www.cwfilms.jp/en/products/article/kiminona.html
[weather]: https://www.cwfilms.jp/en/products/article/tenkinoko.html
[garden]: https://www.cwfilms.jp/en/products/article/kotonohanoniwa.html
[takiguchi]: https://febri.jp/topics/kotonohanoniwa02/
[suzume-comp]: https://cgworld.jp/article/202303-cgw294-szmcomp.html
[lee]: https://cgworld.jp/interview/201910-tenkinoko02.html
[bfi]: https://www.bfi.org.uk/sight-and-sound/interviews/trading-places-makoto-shinkai-your-name
[vfxvoice]: https://vfxvoice.com/suzume-is-hardly-disastrous-for-makoto-shinkai/
[miki]: https://cgworld.jp/interview/201909-tenkinoko01.html
[skies]: https://weathernews.jp/s/topics/201907/240055/
[lineup]: https://www.clipstudio.net/en/lineup/
[suzume-cg]: https://cgworld.jp/article/202303-cgw294-szmcg.html
[tamura-design]: https://www.animatetimes.com/news/details.php?id=1565336106&p=2
[tamura-rain]: https://www.animatetimes.com/news/details.php?id=1565336106&p=3
[tamura-acting]: https://www.animatetimes.com/news/details.php?id=1565336106&p=4
[ruler]: https://help.clip-studio.com/en-us/manual_en/510_ruler/Perspective_Rulers.htm
[vector]: https://help.clip-studio.com/en-us/manual_en/180_layers/Vector_layers.htm
[reference]: https://help.clip-studio.com/en-us/manual_en/180_layers/Reference_layers.htm
[fill]: https://help.clip-studio.com/en-us/manual_en/420_fill/Fill_Tool.htm
[cels]: https://help.clip-studio.com/en-us/manual_en/600_animation/Animation_folders_and_cels.htm
[light]: https://help.clip-studio.com/en-us/manual_en/600_animation/Animation_cels_palette_and_Light_table.htm
[onion]: https://help.clip-studio.com/en-us/manual_en/600_animation/Onion_skin.htm
[csp-lo]: https://tips.clip-studio.com/en-us/articles/1362
[csp-keys]: https://tips.clip-studio.com/en-us/articles/1364
[csp-between]: https://tips.clip-studio.com/en-us/articles/1421
