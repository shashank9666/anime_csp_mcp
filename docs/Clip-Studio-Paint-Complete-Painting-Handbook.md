# Clip Studio Paint — Complete Painting Handbook

*A practical reference for digital painters, anime background artists and painting assistants*

Edition 1 · 20 December 2026

## How to use this handbook

This handbook covers the path from an empty canvas to a finished painting in Clip Studio Paint (CSP). It includes character coloring, painterly illustration, environments, lighting, atmospheric effects, materials, revision and delivery. The background projects emphasize luminous skies, observed architecture and weather, qualities often associated with cinematic Japanese animation backgrounds.

Use it as a desk reference or give it to an assistant working through CSP. Begin with the brief and select the relevant recipe. Work on editable layers, inspect the canvas between stages and record the result. The procedures and numerical settings are suggested starting points. Adjust them to the canvas, brush, input device and intended appearance.

CSP interfaces and available features vary by version, edition and device. The official manual is the authority for a particular feature. Some tools may be absent from an unofficial MCP. Check the actual tool list before acting. This handbook does not install brushes, change settings or operate CSP by itself.

## Contents

1. [Project setup](#1-project-setup)
2. [CSP tools and brushes](#2-csp-tools-and-brushes)
3. [Layers and masks](#3-layers-and-masks)
4. [Color and value](#4-color-and-value)
5. [Light and shadow](#5-light-and-shadow)
6. [Edges and paint handling](#6-edges-and-paint-handling)
7. [Perspective and composition](#7-perspective-and-composition)
8. [Skies and clouds](#8-skies-and-clouds)
9. [Architecture and streets](#9-architecture-and-streets)
10. [Nature and materials](#10-nature-and-materials)
11. [Weather and atmosphere](#11-weather-and-atmosphere)
12. [Character painting](#12-character-painting)
13. [Painting methods](#13-painting-methods)
14. [Complete projects](#14-complete-projects)
15. [Compositing and finishing](#15-compositing-and-finishing)
16. [Assistant operating guide](#16-assistant-operating-guide)
17. [Quality tests and troubleshooting](#17-quality-tests-and-troubleshooting)
18. [Export and archive](#18-export-and-archive)
19. [Practice curriculum](#19-practice-curriculum)
20. [Reference library](#20-reference-library)

## 1. Project setup

### 1.1 Write a paintable brief

Before drawing, specify the subject, intended use, crop, camera, light, mood, finish level and deliverables. A useful brief names the dominant shape and the first thing a viewer should notice. For a street after rain, the focal point might be a sunlit doorway reflected in a shallow puddle.

Record the following in a note beside the canvas.

| Field | Example |
|---|---|
| Subject | Quiet railway crossing after a summer shower |
| Format | Landscape 16:9 |
| Delivery | Layered CSP document and flattened PNG |
| Camera | Eye-level view from the pavement, looking toward the crossing |
| Light | Low sun from screen right, cooler open-sky fill |
| Focal point | Crossing sign against a quiet patch of sky |
| Mood | The stillness just after rain |
| Style | Painted animation background with selective crisp edges |
| Restrictions | No characters, no text unless verified, no global glow wash |
| Review | Layout, value study, color block, detailed painting, final export |

A brief can be short. If a decision is missing, choose a reversible working assumption and note it. Ask for direction when the missing decision would substantially change the picture.

### 1.2 Canvas and resolution

Create a new illustration canvas using File > New. Choose pixel dimensions for screen delivery. A 1920 × 1080 canvas is convenient for exercises. For a more detailed landscape, try 3840 × 2160 if memory and performance permit. These are examples. Choose the actual output dimensions from the brief.

For print, calculate pixels from the physical size and target pixels per inch. A 10-inch wide print at 300 ppi needs 3000 pixels across. Confirm bleed, trim, color profile and printer requirements with the printer. Changing the resolution metadata alone does not create detail. Resampling can change pixel dimensions and may soften edges.

Save an editable .clip file early. Use descriptive revision names and keep a backup outside the working file. Large canvases and many layers use more memory. If strokes lag, test a smaller brush, hide heavy effects, reduce unnecessary layers in a duplicate, or work at a lower study resolution before starting the delivery canvas.

### 1.3 Workspace

Keep the Layer, Tool Property, Color Wheel, Color Slider or Color Set, and Sub View palettes visible. Open Sub Tool Detail for advanced brush settings. Use the Navigator to inspect the whole composition while working on details. Put the reference in Sub View or on a clearly named locked layer. Keep an uncluttered area for painting.

Use the application’s palette menus to restore a workspace if a panel disappears. Menu names may differ by platform and language. Verify the active layer and tool before each new pass. A hidden layer, locked layer or active selection can make a brush appear broken.

### 1.4 Calibration strip

On a separate test canvas, draw five strokes with each candidate brush. Test a slow line, a fast line, a soft edge, a hard edge and overlapping strokes. With a stylus, vary pressure gradually. Record brush name, size, opacity, pressure response and any mixing setting. Judge the marks at the intended viewing scale.

| Test | What to observe | Adjustment |
|---|---|---|
| Constant pressure | Width and density remain stable | Reduce unwanted pressure dynamics or adjust the pressure curve |
| Light to firm | The mark changes smoothly | Adjust minimum size or opacity dynamics |
| Overlap | Paint covers or mixes as expected | Inspect Color mixing, Amount of paint and Color stretch |
| Edge | Shape remains crisp or soft as intended | Change brush tip or hardness where available |
| Speed | Fast stroke follows the pointer acceptably | Review stabilization and stroke settings |

A mouse has no pressure sensor. Use brush size, opacity, selections or supported starting and ending settings to create deliberate variation. An MCP may send pointer events without pressure even when a tablet is connected. Test the actual input path before relying on pressure.

## 2. CSP tools and brushes

### 2.1 Choose tools by the mark

| Task | Starting tool | What to inspect |
|---|---|---|
| Construction | Pencil or mechanical pencil | Light readable guides |
| Clean contour | Pen or G-pen | Smooth edge and consistent taper |
| Flat shapes | Fill, selection fill or opaque brush | No holes or leaks |
| Broad value | Opaque painting brush | Large coherent masses |
| Soft transition | Airbrush or soft brush | Limited, intentional softness |
| Texture | Dry media or textured paint brush | Scale and direction of marks |
| Blend | Blend tool or mixing brush | No accidental muddy edge |
| Geometry | Figure, ruler and perspective ruler | Alignment and correct vanishing points |
| Local correction | Selection, mask, correction layer | Only the intended region changes |

Default subtool names can vary with version, language and installed materials. Duplicate a brush before changing its defaults. Save the duplicate with a descriptive name such as Opaque_Block_In or Cloud_Soft_Edge. Keep a note of the original preset.

### 2.2 Brush parameters

Brush size controls the nominal width. Opacity controls how strongly a mark covers underlying color. Brush density and brush tip settings influence how individual stamps accumulate. Texture introduces variation from the tip or material. Stabilization smooths the input path and can introduce lag. Pressure and speed can drive size or opacity through supported dynamics.

Open Tool Property and Sub Tool Detail to inspect the available settings. Change one parameter at a time. Test at the actual canvas scale and record the result. A 20 px mark occupies a different fraction of a 1920 px canvas and a 3840 px canvas.

| Suggested experiment | Starting values | Purpose |
|---|---|---|
| Opaque blocking | 80–100% opacity, brush diameter 3–8% of canvas width | Establish large shapes |
| Edge refinement | 80–100% opacity, diameter 0.2–1% of width | Cut a readable silhouette |
| Soft glaze | 10–30% opacity, diameter 5–15% of width | Shift light gently |
| Small accents | 70–100% opacity, diameter 0.05–0.3% of width | Add selected crisp marks |
| Texture | 30–70% opacity, diameter matched to feature | Break uniform surfaces |

These ranges are experiments. Some brushes accumulate opacity during one stroke, and others respond differently to repeated passes. Check the sample strip before choosing a setting.

### 2.3 Color mixing

A blending tool moves or blurs existing color. A painting brush with Color mixing can add color while dragging existing pigment. The official manual describes Blend, Running color and Smear modes where supported. Mixing works on raster paint. It does not produce the same blending effect on vector layers.

To blend two areas, first paint adjacent opaque swatches on the same raster layer. Choose a mixing brush, make one short pass across the boundary and inspect it. If the color drags too far, reduce Color stretch. If too much new color covers the surface, reduce Amount of paint or adjust density. Preserve an unblended edge elsewhere to keep the form readable.

### 2.4 Brush library hygiene

Group brushes by task and keep a small working set. Test downloaded materials on a blank canvas before using them in a production document. Check their license and whether redistribution is permitted. Record the material ID, creator, settings and version when a team depends on a custom brush. Avoid relying on a material unavailable to collaborators.

### 2.5 Mouse, stylus and MCP input

A stylus can supply pressure and sometimes tilt through a compatible device and driver. A mouse usually supplies position and button state. An MCP may support only clicks and drags. Inspect its capabilities and measure the resulting mark. Test five strokes with the same size and varying pressure if pressure is supported. If all look identical, inspect brush dynamics and the input path. Never report pressure control as verified from a successful tool call alone.

For pointer-driven painting, keep zoom and pan fixed during a batch. Use canvas coordinates where supported. If the tool accepts screen coordinates, verify mapping with temporary marks on a new layer, then remove the layer. Recalibrate after zooming, rotating, mirroring or resizing the canvas.


## 3. Layers and masks

### 3.1 A reusable layer stack

Read this list from top to bottom. Create only the layers the current picture needs. Keep major decisions reversible.

| Layer or folder | Mode | Contents |
|---|---|---|
| CHECKS | Hidden on export | Value check, crop guides, notes |
| FINISH | Normal or correction layer | Final tonal adjustments |
| ATMOSPHERE | Normal or Screen | Local haze and restrained light |
| FOREGROUND | Normal | Near objects and overlaps |
| SUBJECT_LIGHT | Clipped Normal | Light on the subject |
| SUBJECT_SHADOW | Clipped Normal or Multiply | Designed shadow shapes |
| SUBJECT_FLATS | Normal | Base local colors |
| INK | Normal | Clean lines or selected edges |
| ENVIRONMENT | Folder | Architecture, vegetation, ground |
| SKY | Normal | Sky gradient and clouds |
| ROUGH | Hidden on export | Construction and layout |

Use raster layers for paint. Vector layers are useful for editable linework. Brush behavior and some tools differ on vector layers. Keep a copy of the approved rough before cleanup. If a layer is clipped, confirm that the base has visible opaque pixels beneath the intended marks.

### 3.2 Clipping exercise

Paint a solid circle on a raster layer. Create a raster layer directly above and enable Clip to Layer Below. Paint a darker curved band across the circle. The band should remain within the base silhouette. Toggle clipping off to see the excess paint, then restore it. Add a small reflected-light accent on another clipped layer.

If paint vanishes, check the base layer’s transparency, visibility, order and folder structure. If paint appears outside the circle, inspect whether clipping is enabled on the intended layer. Clip to Layer Below is useful for surfaces that share a silhouette.

### 3.3 Masks and selections

A layer mask hides or reveals parts of a layer without removing the original paint. Select the mask thumbnail before editing it. Paint with an opaque color to reveal and with transparency to hide. Check the thumbnail and toggle the mask to verify the operation. On a duplicate, use a soft mask to fade distant scenery toward the horizon.

Use a selection for a temporary boundary. Lasso selections suit irregular silhouettes, polygonal selections suit hard architecture, and rectangular selections suit crop studies. Clear the selection when finished. An unnoticed active selection can prevent painting elsewhere.

### 3.4 Fill without leaks

1. Put clean boundary lines on their own layer.
2. Set the intended line layer as a reference layer.
3. Select a raster paint layer below the ink.
4. Configure Fill to refer to the reference layer or other appropriate layers.
5. Test one enclosed shape. Inspect at 100% for gaps and halos.
6. If paint leaks, repair the boundary or adjust Close gap cautiously. A large setting may close legitimate narrow spaces.
7. Adjust area scaling where appropriate to extend under the line. Check neighboring colors for overlap.

Use a temporary contrasting background to reveal unfilled pixels. For painterly open edges, select and fill a larger silhouette, then paint internal shapes by hand.

## 4. Color and value

### 4.1 Separate the variables

Hue identifies the color family. Saturation describes chromatic intensity. Value describes relative lightness. A warm grey can have the same value as a cool grey. A saturated yellow and saturated blue can appear very different in lightness. Inspect the actual painting in grayscale to see the value grouping.

Make a nine-step grayscale strip. Paint three larger swatches at the dark, middle and light groups. Place a small light shape on a dark background, then on a light one. Compare the apparent brightness. Surrounding values change how the same swatch reads.

### 4.2 Make a limited palette

For a daylight environment, start with a sky blue, a pale warm light, a cool shadow, a muted earth and a foliage green. Mix intermediate colors by choosing nearby hues and values. Keep a small palette on a separate layer or in a Color Set. Use the eyedropper to retrieve the intended swatch.

| Suggested sRGB swatch | Role |
|---|---|
| `#4B8FC1` | Upper sky |
| `#BDDDE8` | Horizon haze |
| `#FFF1CF` | Sunlit cloud edge |
| `#8497B3` | Cloud shadow |
| `#59616B` | Cool pavement shadow |
| `#AE967C` | Warm masonry |
| `#587B62` | Mid-distance foliage |
| `#D59757` | Small warm accent |

These are original practice swatches. They can be changed freely. Do not use the darkest swatch everywhere. Build variations within each material while keeping the larger value group stable.

### 4.3 Local color and illumination

Local color is the perceived material color under a chosen neutral light. A white wall under blue skylight may look cool. A white wall under warm sun may appear cream. Paint a white cup in daylight, then under a warm desk lamp. Identify the light-facing plane, form shadow, cast shadow and reflected light. Keep the shape unchanged between studies.

### 4.4 Color keys

A color key is a small study of the overall lighting and mood. Duplicate the same thumbnail three times. Paint morning, overcast and evening versions. Use broad shapes with no texture. Compare the focal point at thumbnail size. Select one key before rendering the final canvas.

### 4.5 Avoiding muddy color

If the picture looks muddy, inspect value separation first. Check whether every area has been blended to the same middle value. Restore a clear light plane and shadow plane. Reduce saturation in supporting areas and reserve stronger chroma for a few accents. Test the result in grayscale and in color. Warm and cool colors can coexist at similar values when that is intentional.

### 4.6 Color correction

Use a duplicate or a tonal correction layer for broad changes where supported. Try Levels for endpoint and midtone control, Tone Curve for a shaped tonal response, and Hue/Saturation/Luminosity for color adjustment. Use the mask to restrict the effect. Gradient Map remaps values to a color gradient. It can produce a useful color study or subtle grade. Check skin and neutral surfaces carefully after applying it.

## 5. Light and shadow

### 5.1 Identify the light

Draw an arrow from the light source on the layout. Specify direction, apparent size and color. A small distant sun gives relatively crisp cast shadows in clear conditions. A large cloudy sky creates softer illumination. A nearby lamp can produce strong falloff and a distinct pool of light.

### 5.2 Paint a sphere study

1. Draw a circle and mark the light direction.
2. Fill the local midtone.
3. Separate light and form shadow along the turning surface.
4. Add a cast shadow on the ground in the direction away from the light.
5. Place a small contact shadow where the sphere touches the ground.
6. Add restrained reflected light inside the shadow family.
7. Add a highlight only if the material and viewing angle justify one.

The terminator is the boundary between direct light and form shadow. On a matte sphere it can transition softly. A cast shadow can sharpen near contact and soften farther away. Compare the sphere with a box under the same light. The box has more abrupt changes between planes.

### 5.3 Cel shading

For cel shading, make a clean shadow shape following the surface turn and the occlusion of other forms. Use a hard selection or opaque brush. Keep the main shadow coherent. Add a second darker shape only at a contact or deep overlap. Use a small highlight family for glossy material. Inspect the silhouette with the shade layers hidden and visible.

### 5.4 Painterly shading

Block a light and shadow family with a large opaque brush. Place intermediate planes where the surface turns. Blend only selected transitions. Keep a sharp edge near a focal overlap and allow another edge to soften into the background. Restore color variation after the value structure reads.

### 5.5 Cast shadows in perspective

Determine where the light reaches the ground. Project a vertical object’s top away from the source onto the ground plane. Keep the shadow attached at the base. On steps or walls, the shadow changes direction according to the receiving plane. Use a perspective guide and check the shadow of a nearby object under the same light.

### 5.6 Rim light and reflected light

A rim appears where a surface facing away from the camera catches light from behind. Paint it on the lit-facing edge only. Reflected light borrows color from a nearby surface and remains subordinate to the direct light in a simple diffuse study. Toggle the accents off. The underlying form should still read.

## 6. Edges and paint handling

### 6.1 Hard, soft and lost edges

Paint three overlapping shapes. Give the nearest one a sharp edge, soften part of the middle one, and allow a portion of the far shape to share its value with the background. Edge quality communicates focus, material and atmosphere. A lost edge becomes visible again where neighboring values separate.

### 6.2 Brush economy

Use the largest brush that can place a useful shape without creating excessive cleanup. Block broad masses first. Reduce size for a plane change, overlap or focal detail. Zoom out after each pass. If the image only works when enlarged, simplify and restore the major shapes.

### 6.3 Texture scale

Texture follows the form. Wood grain runs along the board, brick joints recede toward vanishing points, and water marks flatten with distance. Make a broad base before adding texture. Vary clusters and leave quiet areas. Avoid stamping an identical texture at equal intervals.

### 6.4 Blending practice

Place two adjacent swatches on one raster layer. Compare a soft airbrush transition, a mixing-brush pass and a deliberately hard boundary. Label each. Use the edge that fits the surface. Airbrush can soften an area quickly but may flatten structure if used across every boundary.

### 6.5 Brush cleanup

Erase on the working layer only when the source is preserved. For a correction that may need revision, use a mask. To repair a shape, select the silhouette or paint back the neighboring color. Inspect the full contour after changing one part.

## 7. Perspective and composition

### 7.1 Thumbnail before detail

Make six small rectangles with the delivery aspect ratio. In each, place only three to five value groups. Change the horizon, focal point and camera distance. Choose the clearest arrangement and enlarge it as a guide. Keep the thumbnails available for comparison.

### 7.2 One-point perspective

Set the eye level and one vanishing point. For a view facing a wall squarely, lines receding perpendicular to that wall converge toward the point. Vertical edges remain vertical in the usual level-camera setup. Draw the road edges and building depth first. Add doors and windows aligned to the wall plane. Check that repeated windows diminish in depth.

### 7.3 Two-point perspective

Place two vanishing points on the horizon for two horizontal directions of a box. They can lie outside the canvas. Draw the nearest vertical edge, then project its ends toward the points. Add receding planes and close the box. Use the same vanishing directions for parallel edges across the scene.

### 7.4 Three-point perspective

When looking steeply up or down, verticals can also converge. Establish a third vanishing point above or below the frame. Test a simple building before adding windows. Avoid mixing level verticals and converging verticals on objects that share the same orientation unless the scene requires it.

### 7.5 CSP perspective ruler

Use Ruler > Perspective ruler or the appropriate Layer > Ruler/Frame command to create a ruler. Choose the number of vanishing points, adjust the guides with the Object tool and check snapping. Paint a test box. Turn snapping off for foliage, clouds and irregular contours. Keep a separate guide layer for the horizon and camera notes.

### 7.6 Composition checks

Use the Navigator to inspect the complete image. Check the largest light and dark masses, tangencies, leading edges and focal point. Move a pole that appears to emerge from a character’s head. Break a distracting high-contrast edge behind the focal point. Preserve negative space when it supports the mood.

## 8. Skies and clouds

### 8.1 Clear daylight sky

Paint a large gradient from a deeper blue overhead toward a lighter, less saturated horizon. Keep the transition broad. Choose the horizon color from the scene’s haze and light. Place a separate layer for clouds. In a simple view, distant cloud shapes tend to be smaller and flatter than nearby towering clouds.

### 8.2 Cumulus clouds

1. Sketch the overall bank as one large silhouette.
2. Divide it into a few overlapping masses of different sizes.
3. Establish a cool underside and a sunlit upper region.
4. Add smaller lobes where they explain volume.
5. Keep some edges crisp against blue sky and soften selected interior transitions.
6. Paint a few thin wisps on a separate layer.
7. Inspect at thumbnail scale. Remove repetitive scallops.

Use an opaque brush for the large shapes and a soft or mixing brush selectively. The sunlit side should agree with the rest of the scene. A cloud can cast broad shade below or create a darker underside through reduced direct light.

### 8.3 Sunset and twilight

Start with the sun’s direction, including whether it is outside the frame. Build a warm band near the light source and a cooler upper sky. Place clouds on separate layers. Warm edges facing the sun and keep their undersides related to the surrounding sky. Repeat warm light on roofs or water. Avoid a uniform orange glaze across all surfaces.

### 8.4 Overcast sky

Compress the contrast of the sky, use broad grey-blue masses and soft transitions. Keep the brightest region broad and directional. Ground shadows soften. Wet surfaces can retain clear reflections even under diffuse light. Test the scene with the sun layer hidden.

### 8.5 Sky study test

Paint four small skies with the same horizon and camera. Use clear noon, cumulus afternoon, overcast rain and sunset. Add a simple box at the horizon to each study. Give the box a lighting treatment that matches its sky. Review the studies together before adding any architecture.


## 9. Architecture and streets

### 9.1 Build a believable location

Choose a real place you can observe or invent a coherent plan. Record the ground slope, floor heights, road width, building depth and the direction of the main light. A location photograph can clarify scale, but the artist should decide the composition and avoid copying identifiable copyrighted artwork wholesale.

Draw the footprint of the street. Add the largest building boxes. Place the curb, crossing, poles and a few doors. Divide each facade into floors before placing windows. Project the corners of repeated elements toward the relevant vanishing point. Check the scale with a door, a bicycle or a human-height guide.

### 9.2 Paint a facade

1. Fill the whole building silhouette with a middle value.
2. Separate the front and side planes according to the light.
3. Draw the roof overhang and its shadow on the wall.
4. Place window and door openings in perspective.
5. Add frames and a few reflections that relate to the sky.
6. Break large wall areas with restrained material variation.
7. Add bolts, signage or weathering near the focal region.
8. Inspect the building at delivery size. Simplify detail that becomes noise.

Glass can reflect the sky and nearby structures while revealing some interior. Paint the broad reflection as a shape. Interrupt it with frames, then add a few small interior values. Avoid identical bright highlights in every window.

### 9.3 Roads and paths

Lay down a broad plane that narrows toward the horizon. Place lane markings and curb joints on the same perspective grid. Use larger, lower-frequency texture in the foreground and compress it with distance. Paint dry and wet regions separately. Wet patches often have irregular edges and reflect the environment at the viewing angle.

For a wet road, first paint the dry material. Add darker patches where water collects. Place broken reflections under their sources, respecting the ground plane. Add a few bright glints near the strongest light. Reflections are not a perfect vertically flipped copy when the surface is uneven.

### 9.4 Wires, rails and repeated objects

Establish the pole heights and locations. Draw wires as gentle hanging curves between attachment points. Keep each wire connected to its support. Repeated fence posts or railings follow the perspective rhythm. Use a ruler for construction and turn snapping off when drawing organic sag or irregular damage.

A railway crossing needs a coherent ground plan. Mark track direction, crossing surface, barrier pivot and sign position. Check the tracks and road independently because they need not share a vanishing point. Keep the sign silhouette readable against the sky.

### 9.5 Indoor spaces

Sketch the floor and ceiling planes. Place the largest furniture as boxes and check the contact shadows. Windows establish a light source. Show the window’s projected light on the floor or wall only where it can reach. A warm lamp and cool window can coexist if each affects nearby surfaces consistently.

### 9.6 City at night

Start with a dark but varied value structure. Group buildings into silhouettes, then place windows in clusters of different brightness and color. Leave many windows dark. Add light spill on nearby surfaces and broken reflections on wet pavement. Keep the sky and far buildings separated by atmosphere. Use glow on a separate layer around only the strongest lights.

## 10. Nature and materials

### 10.1 Trees and bushes

Begin with the silhouette of the whole canopy. Divide it into a few major light and shadow masses. Show the trunk and branches where visible. Add grouped leaf shapes along selected edges and gaps. Use smaller, quieter marks toward the interior. A tree should retain volume when seen as a thumbnail.

For repeated bushes, vary the height, silhouette and overlap. Near leaves can have distinct highlights. Distant vegetation usually reads as larger masses with lower contrast. A texture brush can help, but rotate or repaint obvious repeated stamps.

### 10.2 Grass

Paint the ground color and its light direction first. Add overlapping patches of darker and lighter grass. Draw a small number of individual blades near the foreground and along selected silhouettes. Lean the blades with the wind and slope. Keep their thickness and length consistent with distance.

### 10.3 Water

Identify the surface plane, light direction and objects reflected in it. Use broad horizontal bands for calm water viewed at a distance. Break them with ripples aligned to perspective. Near a splash, place an expanding ring around the impact. On flowing water, follow the flow around obstacles. Add bright highlights sparingly where the surface faces the light.

### 10.4 Metal

Metal often shows strong value changes and reflections of the surrounding environment. Paint the base plane, then design bands or shapes that follow the surface. Sharpen the boundary of a bright reflection on polished metal. Broaden and soften it for brushed metal. Add edge wear only where contact or abrasion makes sense.

### 10.5 Glass and transparent objects

Draw the shape and background first. Distort or shift the visible background where refraction is noticeable. Add reflection shapes and edge accents that follow the object’s curvature. Use a separate layer for highlights. Check the glass against both light and dark backgrounds.

### 10.6 Fabric

Mark tension points at seams, shoulders, elbows and knees. Place broad folds that follow gravity and movement. Use a shadow shape on the turned plane and a narrow dark accent in compressed creases. For satin, make highlights sharper and more directional. For cotton, use broader, quieter transitions.

### 10.7 Wood and stone

For wood, establish plank direction and perspective. Paint broad grain variation and a few knots or worn edges. For stone, group the material into planes and cracks. Let the scale of texture change with distance. Add texture after the form is readable.

### 10.8 Material comparison

Paint six identical boxes under the same light. Render them as matte plaster, polished metal, wood, wet stone, cloth and glass. Keep the silhouette and lighting fixed. Compare the width of highlights, edge hardness and contrast. If every box looks alike, change the reflection structure before adding texture.

## 11. Weather and atmosphere

### 11.1 Rain

Plan the weather depth. Paint distant rain as a low-contrast veil, middle rain as thin grouped streaks and foreground rain as a few larger marks. Use one wind direction with slight variation. Mask rain under roofs and inside rooms. Add impacts on exposed surfaces, then create wet patches and reflections on the ground.

### 11.2 After rain

A wet scene can work without falling rain. Paint darkened patches, a few puddles and drips from roof edges. Reflect patches of sky and nearby structures in the water. Leave sheltered ground comparatively dry. Add narrow warm light on wet edges when sunlight returns.

### 11.3 Fog and distance

Separate foreground, middle distance and background. Blend distant values toward the atmospheric color with a masked layer. Reduce contrast and saturation progressively where the air is thick. Keep the nearest focal shapes crisp. Toggle the haze layer to verify that it supports depth.

### 11.4 Snow

Establish the underlying objects. Place snow on upward-facing surfaces and sheltered ledges according to wind. Paint cool shadows under the snow. Break the silhouette with a few irregular clumps. Falling flakes vary in size and sharpness by depth. Avoid covering the whole picture with evenly spaced white dots.

### 11.5 Wind and movement

Show a consistent direction through leaves, flags, grass and cloud wisps. Flexible elements lag behind their attachment. Vary the scale of the response. In a still image, one bent branch and a few displaced leaves may be enough.

### 11.6 Light effects

Paint the light source and its effect on surfaces before adding bloom. On a separate layer, use a soft brush and a restrained light blend mode such as Screen or Add (Glow) where available. Mask the glow behind objects. Compare the image with the effect off. If the light has no effect on nearby surfaces, revise those surfaces.

### 11.7 Cinematic color study

A luminous sky, detailed everyday setting and carefully directed light can evoke the atmosphere seen in many Japanese animated films. In *The Garden of Words*, art director Hiroshi Takiguchi discussed the role of colored greys around greens and of choosing the sky before the ground. In a *Suzume* compositing interview, the team described local color changes and effects adjusted to individual cuts. See [Takiguchi’s interview][shinkai-garden] and [the compositing breakdown][shinkai-comp].

For an original study, select a location and a dramatic but plausible weather event. Make three thumbnails with different sky-to-ground value relationships. Choose one light direction. Carry the sky color into shadows, windows and water. Keep the strongest contrast near the intended focal point. Add bloom only after the scene reads without it.

These are transferable observations. The study does not claim to reproduce a particular film frame or the exact production settings of any studio.

## 12. Character painting

### 12.1 Choose the finish

Cel coloring uses deliberate boundaries between broad light and shadow shapes. Painterly coloring uses more transitions and visible brush handling. A mixed approach can keep the face and eyes crisp while allowing softer transitions in hair or clothing. Choose the finish before rendering.

### 12.2 Flat color workflow

1. Preserve the approved lineart.
2. Make a raster layer for skin and another for hair, clothing and props as needed.
3. Set the lineart as a reference layer.
4. Fill the enclosed regions using a tool configured to reference the intended layer.
5. Inspect narrow gaps near hair, fingers and accessories.
6. Put a contrasting temporary background under the flats to expose missing pixels.
7. Lock transparent pixels or use clipping for subsequent paint.

### 12.3 Skin

Choose a base color appropriate to the character and light. Separate the shadow under the fringe, nose, jaw and clothing. Keep the shadow edges consistent with the light source. Place reflected light subtly in the shadow family. Use a warmer accent near cheeks, ears and fingers where it supports the design. Inspect at normal size to avoid excessive blush.

### 12.4 Eyes

Preserve the approved lid shape. Fill the iris and place a shadow cast by the upper lid. Add a lighter lower region if the design calls for it. Place highlights that agree with the light direction. Keep the whites slightly influenced by the scene lighting. Compare both eyes for gaze direction and avoid mechanically mirroring every highlight.

### 12.5 Hair

Block the entire hair silhouette. Separate major locks and the underside mass. Paint a broad light band that follows the volume and breaks across individual locks. Add only a few fine strands. Keep the shadow under overlapping locks and near the neck. Test the hair with highlights hidden to ensure the form still reads.

### 12.6 Clothes

Fill the local color. Place shadow shapes at overlap and compression points. Use a crisp boundary for a cast shadow and a softer transition for a broad turn when appropriate. Give accessories a material response distinct from the cloth. Check the silhouette and avoid equally dark outlines on every fold.

### 12.7 Character in an environment

Paint the background light key first. Adjust the character’s flats or shadows to match. Add a contact shadow under the feet and any object being held. Let the environment contribute reflected color. Compare with the background hidden and visible. The character should retain identity while belonging to the scene.

## 13. Painting methods

### 13.1 Cel shading

Work from flat shapes. Add one shadow family on a clipped layer, then a small deeper accent at contact points. Keep the shadow silhouette clear. Use a separate light layer for sharp highlights. Inspect the image at thumbnail size and check the light direction across every object.

### 13.2 Soft painting

Start with opaque shapes. Use a larger brush for broad transitions and a smaller brush for plane changes. Blend only where form turns gradually. If the surface becomes airbrushed, restore a few crisp planes and material accents. Work from the shadow family toward the light.

### 13.3 Gouache-like painting

Use an opaque or textured brush with controlled opacity. Lay down broad strokes that describe the shape. Overlap strokes to make plane changes. Leave a few visible edges. Use a smaller opaque brush for the focal detail. Avoid blending every patch into a uniform gradient.

### 13.4 Watercolor-like painting

Use a light ground and transparent washes. Plan the lightest areas before painting. Build color in successive passes, allowing some edges to remain visible. Use texture and controlled wet edges if supported by the brush. Test mixing on a separate layer. Digital brushes simulate selected watercolor behaviors and may respond differently from physical paint.

### 13.5 Ink and wash

Keep the line drawing on a separate layer. Place broad transparent color beneath it. Add a few shadow shapes and texture accents. Preserve some unpainted or lightly painted space. Adjust the line color locally if the dark contour overwhelms the wash.

### 13.6 Grayscale to color

Paint a clear value study. On a duplicate, use a color blending mode or Gradient Map to explore a first palette. Check saturation and value after the conversion. Paint missing color variation on Normal layers. A grayscale base may constrain the brightness of saturated colors, so verify the final color image independently.

### 13.7 Photographic reference studies

Use photographs you have permission to use. Identify the horizon, light direction, value groups and material cues. Hide the reference and reconstruct the scene from your notes. Compare the result for perspective and light. Repaint selected sections with your own shapes. Document the source and license when distributing the study.

### 13.8 Texture and pattern

Paint or import a permitted texture on a separate layer. Transform it to the receiving plane and mask it to the surface. Reduce opacity until the texture supports the form. Break the repetition with painted variation. Check the texture at delivery scale and at 100% for distracting artifacts.


## 14. Complete projects

Each project is an original exercise. Start with a small study, then use the larger delivery canvas. The layer names are suggestions. Save a checkpoint at each review. The steps assume a color-capable raster workflow in CSP.

### 14.1 Project A — Railway crossing after rain

**Goal.** A cinematic outdoor background with a luminous sky, believable perspective and wet pavement. Use a 16:9 landscape. A 1920 × 1080 study is sufficient to test the composition.

**Layer plan**

| Folder | Layers from back to front |
|---|---|
| Sky | Gradient, cloud masses, wisps |
| Distance | Hills, distant buildings, haze |
| Street | Ground, curb, rails, wet patches, reflections |
| Architecture | Building flats, planes, windows, roof, details |
| Vegetation | Canopies, shadows, lit clusters |
| Light | Cast shadows, local glints, atmosphere |
| Review | Horizon, perspective guides, focal notes |

**Step 1 — Plan the view.** Draw three thumbnails. Put the crossing sign near a third of the frame in one, near the center in another and partly framed by a roof in the third. Choose the version with a readable silhouette and a route for the eye from the foreground to the crossing. Record the horizon and light direction.

**Step 2 — Construct.** Draw the road plane, building boxes and track direction. Use perspective guides for each family of parallel edges. Check that windows are scaled to a plausible floor height. Save a layout checkpoint. Hide the construction layer before painting.

**Step 3 — Block values.** Paint the sky, distant hills, building silhouette and road using four or five values. Keep the foreground distinct from the far distance. Check the image in grayscale. If the crossing disappears, change the value immediately behind it.

**Step 4 — Choose color.** Make two small color keys. In the first, a warm sun returns from screen right. In the second, clouds cover the sun. Choose one. Use a cool sky family, muted masonry and a restrained warm accent. Carry the same light into each object.

**Step 5 — Paint clouds.** Put the sky gradient on its own layer. Shape the largest cloud bank with an opaque brush. Paint a cool underside, broad midtone and sunlit tops. Use a soft brush only at selected transitions. Add smaller distant wisps along the horizon.

**Step 6 — Paint buildings.** Fill the front and side planes. Place the roof shadow. Draw the window rhythm, frame thickness and a few interior values. Reflect some sky in the glass. Add a downpipe and an awning near the focal region. Keep the distant structures simpler.

**Step 7 — Paint the road.** Lay the dry pavement first. Make irregular darker wet shapes. Paint broken reflections of the sky and near building. Align the marks with the ground plane. Add a narrow glint where the water catches the sun. Keep the sheltered ground drier.

**Step 8 — Add vegetation.** Establish large foliage masses. Separate the lit canopy from its underside. Paint selected leaf clusters along the silhouette. Add a few near blades of grass. Check the shape at thumbnail scale.

**Step 9 — Finish.** Add a soft masked atmosphere to the far hills. Place restrained warm bounce on the near wall and small wet glints. Check the image with all effects hidden. Restore only the effects that improve the light or depth.

**Review.** Check the road convergence, contact of poles with the ground, wire attachment, light direction, reflection placement and sky-to-ground color relationship. Save a layered file and an export.

### 14.2 Project B — Rainy garden shelter

**Goal.** Paint wet foliage and colored greys under diffuse light. Use a garden path, a bench and a small roof. Keep the scene original.

1. Sketch a path curving toward the shelter. Place a near branch along one edge to frame the view.
2. Choose a cloudy sky with a brighter opening. Paint the sky and use its color as a guide for the shaded ground.
3. Group foliage into three distance bands. Give the far band less contrast. Leave irregular gaps showing sky.
4. Paint the shelter roof and its shadow. Establish the dry patch beneath it.
5. Mix a cool grey and a warm grey. Place them around selected greens and compare their apparent saturation.
6. Paint damp stone and a shallow depression. Add broken reflections of nearby plants inside it.
7. Place roof runoff at one edge. Add a small impact ring on a separate layer. If rain is falling, mask streaks beneath the roof.
8. Review at thumbnail size. Preserve the shelter as the focal point and simplify the nearest competing leaves.

**Retake test.** Hide the rain layer. The scene should still look damp. If it looks dry, revise the surfaces and reflections. Compare the warm and cool greys before adding more saturated green.

### 14.3 Project C — Summer sky above rooftops

**Goal.** Study cloud volume and aerial perspective with minimal architecture.

1. Draw three horizon placements. Choose one that gives the sky enough room to carry the scene.
2. Paint a sky gradient and a large cloud silhouette. Reserve a quiet area around the focal roof.
3. Separate the cloud into overlapping volumes. Place broad cool undersides and warm lit tops.
4. Paint the roof as a simple box. Add railings and a water tank with correct ellipses.
5. Carry warm light onto the roof’s upper planes and cool light into shaded recesses.
6. Add a distant skyline in large grouped shapes. Reduce contrast as buildings recede.
7. Paint fine wisps and a few edge transitions. Check that the clouds do not resemble identical round stamps.
8. Inspect in grayscale and at small size. Remove an accent if it competes with the cloud or roof silhouette.

**Variation.** Change the time to sunset while preserving the geometry. Shift the sky, cloud shadows and roof light together. Save the two versions as separate layer folders.

### 14.4 Project D — Night street and neon

**Goal.** Control multiple light sources and readable dark values.

1. Plan a street with one dominant sign, one shop window and distant traffic. Keep the signs fictional and check any lettering.
2. Paint the base scene in dark but distinguishable value groups. Leave enough separation to read the curb and building.
3. Add each light on its own layer. Paint the surfaces it illuminates before adding glow.
4. Place a broad reflected color on wet pavement beneath each source. Break the reflection with perspective-aligned texture.
5. Keep unlit areas cool or neutral according to the environment. Add small highlights only where a surface catches light.
6. Use a masked soft layer around the brightest source. Try Screen or Add (Glow) at low opacity and inspect the result.
7. Toggle every effect. If the scene becomes unreadable, repair the base values. If it becomes too bright, reduce the effect opacity.
8. Export a proof and inspect on a second display if available.

### 14.5 Project E — Interior with window light

**Goal.** Paint a quiet room with a clear light path.

1. Construct the floor, walls and ceiling with a consistent perspective setup.
2. Block a desk, chair, window and one object. Use a familiar scale reference.
3. Draw the window light direction onto the floor. Break the light shape at furniture and wall boundaries.
4. Fill local colors for wood, plaster and cloth. Separate light and shadow planes.
5. Paint the window view with reduced detail relative to the focal object.
6. Add reflected light from the floor under the desk. Keep contact shadows tight at the feet.
7. Refine material cues. Wood grain follows the board, metal reflects broad light shapes and cloth has softer folds.
8. Check the projected window shape against the frame. Adjust its geometry before adding atmosphere.

### 14.6 Project F — Cel-painted character portrait

**Goal.** Finish an original anime portrait using editable flats and controlled shadow shapes. Use an approved sketch or draw one on a separate construction layer.

1. Establish the skull, jaw, neck and hair masses. Check the chosen expression at thumbnail size.
2. Clean the contours on a separate layer. Keep the eyes and mouth readable with selective line weight.
3. Set the clean lineart as a reference. Fill skin, hair, eyes, clothes and accessories on separate raster layers.
4. Add a clipped shadow layer to each major material. Choose one light direction and draw the shadow boundaries.
5. Put deeper accents under the fringe, jaw and overlapping collar. Keep these small.
6. Add a restrained iris light and a highlight where the eye design calls for it. Check gaze alignment.
7. Paint the hair’s broad light band across the skull volume. Break it where locks overlap.
8. Add a simple background color key and reflected light. Toggle the highlights. If the face loses form, correct the shadow shapes.
9. Inspect the line edges and fill gaps at 100%, then check the portrait at delivery size.

### 14.7 Project G — Painterly still life

**Goal.** Render several materials under one lamp.

1. Arrange a ceramic cup, folded cloth and metal spoon on a table.
2. Draw the cup axis and ellipses, the cloth’s main folds and the spoon’s silhouette.
3. Paint the background and table as broad shapes. Establish the lamp direction.
4. Lay in local colors and separate light from shadow on each object.
5. Use broad transitions on the cup, crisp reflection shapes on the spoon and directional folds on the cloth.
6. Add contact shadows and reflected light from neighboring surfaces.
7. Refine only the focal object. Keep supporting objects quieter.
8. Compare edges and highlights across materials. If the spoon looks like plastic, reconsider its reflection shapes.

### 14.8 Project H — Original wide cinematic background

**Goal.** Apply the whole process to a personally designed location, such as a Hyderabad bus stop after a monsoon shower.

1. Gather permitted location references or make on-site sketches. Record perspective, light and distinctive local details.
2. Write the story beat. For example, a bus has just left and a bag remains on the bench.
3. Draw six thumbnails, varying camera height and negative space. Select one with clear staging.
4. Develop a perspective layout with the bench, shelter, road and distant buildings.
5. Paint a value key and two color keys. Choose the weather and light direction.
6. Paint sky, distance, middle ground and foreground on separate layers.
7. Add a small number of locally specific details. Verify visible lettering and signs.
8. Paint wet surfaces and shadows consistently. Add light effects only where the source and occlusion support them.
9. Review the image at thumbnail, normal and pixel scale. Record revisions.
10. Save the layered file and export the requested size. Keep a source note for all external materials.

### 14.9 Project I — Re-light an existing painting

**Goal.** Learn how much of an image can change while preserving geometry.

1. Duplicate an original daytime painting.
2. Hide the original lighting and effects layers where possible.
3. Choose a new light source, such as a warm streetlamp at dusk.
4. Repaint the sky and adjust the broad values of the environment.
5. Change the direction and shape of shadows. Preserve object contact.
6. Add local light spill and reflections on surfaces facing the lamp.
7. Use a masked correction for subtle overall color adjustment.
8. Compare the versions side by side. Check that the new light reads with glow hidden.

### 14.10 Project J — Weather variants

**Goal.** Produce three weather keys from one layout.

Create a locked layout and three independent paint folders. For clear weather, use crisp sun shadows and a broad sky gradient. For overcast weather, soften the shadows and reduce direct contrast. For rain, add depth-separated streaks, runoff and wet surfaces. Keep geometry unchanged while adjusting the light and atmospheric contrast. Save each key at the same dimensions and review them side by side.

### 14.11 Project K — Small object illustration

**Goal.** Paint a single object with convincing material and clean delivery.

1. Draw the object’s major volume and a ground plane.
2. Choose a focal view and one light source.
3. Fill the base silhouette and distinguish the lit and shaded planes.
4. Paint a cast shadow on the ground and a tighter contact shadow.
5. Add material-specific reflection or texture shapes.
6. Inspect against both light and dark backgrounds if transparency is requested.
7. Export a PNG with transparency only when the brief calls for it. Check the edge on a contrasting background.

### 14.12 Project L — Color script for a sequence

**Goal.** Plan several related shots with a controlled emotional arc.

Make five small paintings of the same street at different story beats. Keep the design and spatial anchors stable. Start with cool morning shade, move to clear light, introduce cloud cover, show the rain and finish with a warm break. Record the dominant value, light direction and focal point of each. Arrange the keys in order. If the sequence feels abrupt, add an intermediate color study or revise the transition.


## 15. Compositing and finishing

### 15.1 Separate paint from effects

Keep the painting readable with effects hidden. Put atmospheric depth, glints, light spill and color corrections on separate layers or folders. Label each by its purpose and receiving surface. A light effect should be blocked by foreground objects and should influence nearby surfaces when appropriate.

### 15.2 Local glow

Paint the source first. On a new layer, use a soft brush with a color related to the source. Try Screen or Add (Glow) and reduce opacity until the source remains the brightest local accent. Mask areas behind walls or silhouettes. Add a weaker reflection to nearby material. Toggle the layer and compare at normal size.

### 15.3 Depth pass

Group the scene into foreground, middle distance and far distance. Select or mask the far group. Add a low-opacity atmospheric color sampled from the horizon. Preserve some contrast in the far silhouette. Repeat more subtly in the middle distance if needed. Keep the nearest focal edges unaffected.

### 15.4 Final grade

Use a correction layer or a duplicate. Make one small change to contrast or color balance. Compare before and after with the same display zoom. Check neutral surfaces and skin if present. Save the ungraded painting intact. A grade should support the chosen light key.

### 15.5 Review at three scales

At thumbnail size, check the focal point and value groups. At fit-to-window, check perspective, light and silhouettes. At 100%, check paint gaps, edge artifacts, stray marks and texture. Flip the view if useful, then restore the original orientation. Confirm that all review layers are hidden before export.

## 16. Assistant operating guide

### 16.1 Establish available capabilities

An unofficial CSP MCP can expose different tools from the application’s full interface. Inspect the actual tool descriptions. Record whether it can read screenshots, inspect layer state, create layers, change brushes, draw paths, fill, undo and save. Check whether coordinates are canvas-relative or screen-relative. A successful tool result establishes execution only. Inspect the canvas to assess the painting.

| Capability | If available | If unavailable |
|---|---|---|
| Canvas screenshot | Inspect after each major pass | State that visual validation remains unverified |
| Layer creation | Separate sketch, flats, shading and effects | Work on a known duplicate or provide a layer plan |
| Brush selection | Test a preset and record its settings | Use the verified active brush and report its limits |
| Pressure input | Verify changes with a calibration strip | Use explicit width, opacity or supported taper settings |
| Fill | Check reference layers and leakage | Paint silhouettes manually with controlled boundaries |
| Selection or mask | Constrain local paint and effects | Use a separate layer and carefully inspect edges |
| Undo | Revert a known failed batch | Preserve the failed layer and make a corrected copy |
| Save | Save to the requested working path | Report unsaved state and provide a handoff |

### 16.2 Before every painting pass

1. Confirm the document and target layer.
2. Check canvas dimensions, visible bounds, zoom, rotation and mirroring.
3. Verify that the brush, color, opacity and blend mode match the task.
4. Check for active selections, locks and clipping.
5. Confirm the current stage and the approved reference.
6. Draw a small test mark on a temporary layer if input behavior is uncertain.
7. Inspect the mark and remove the temporary layer after the test.

### 16.3 Stage-by-stage execution

| Stage | Action | Evidence to inspect |
|---|---|---|
| Brief | Record subject, camera, light, mood and output | A concise plan with any assumptions |
| Thumbnail | Block large shapes and values | Focal point readable at small scale |
| Layout | Establish perspective and contacts | Box edges converge correctly |
| Flats | Paint broad local colors | Silhouettes complete and clean |
| Light | Place shadow and light families | Consistent source and readable volume |
| Detail | Refine only meaningful surfaces | No excessive texture or repeated stamps |
| Effects | Add masked atmosphere or glow | Effects improve depth with no unwanted spill |
| Review | Compare against brief and references | Specific corrections logged |
| Delivery | Save layered work and export | File path and visible export checked |

### 16.4 Correct mistakes locally

Name the defect and location. Determine whether it began in layout, value, color, edge or detail. Fix the earliest responsible layer. Keep the source revision available. Inspect the same crop and the full image after the change. If a correction makes the defect worse twice, restore the best version and document the uncertainty for the artist.

### 16.5 Reference records

For each reference, record its title, creator, source URL or user-provided path, permission status, relevant features and intended use. Separate observed facts from inferred lighting. Record whether a reference is a photograph, production artwork or original study. Use authorized material for production and respect the applicable license.

A reference record can contain the following fields.

```json
{
  "reference_id": "railway_study_01",
  "title": "Original railway crossing study",
  "creator": "Project artist",
  "source_type": "original_sketch",
  "source_location": "references/railway_study_01.png",
  "permission": "Created for this project",
  "observed_features": ["road narrows toward horizon", "roof casts a hard shadow"],
  "intended_use": ["perspective", "shadow placement"],
  "limitations": ["lighting direction is a proposed interpretation"]
}
```

This is an example data record. The path describes a proposed project structure and must be replaced by an actual verified file when used.

### 16.6 Assistant instructions

> Work in the active CSP document only after confirming the intended target. Preserve existing artist layers. Follow the approved composition and lighting brief. Create editable layers for major painting stages where the tool supports them. Inspect the real canvas after each stage. Keep reference sources and decisions available to the artist. Repair local defects at the earliest responsible stage. Save only to the authorized destination and report the actual result, including unverified features.

For a background request, begin with a small value study and a perspective layout. Establish the sky and light direction before local color. Paint broad shapes before details. Match surface reflections to their sources. Keep effects removable. Finish with a full-view and detail review.

For a character request, preserve approved anatomy and expression. Use flat colors, clipped shadows and selective highlights. Check lineart and fill boundaries. Keep the character’s design consistent with the approved sheet. Do not invent a new face during a color correction.

### 16.7 Batch work

A batch may include several separate studies in one document if each has a named folder and clear boundary. Plan the canvas layout first. Confirm that marks cannot cross into adjacent studies. Capture each result at readable scale and inspect the full canvas. Keep a checkpoint before beginning the next batch.

## 17. Quality tests and troubleshooting

### 17.1 Review checklist

- [ ] Composition matches the brief and crop.
- [ ] Perspective and scale agree across objects.
- [ ] The focal point reads at thumbnail size.
- [ ] Light direction is consistent.
- [ ] Cast shadows attach to their objects.
- [ ] Material highlights match the material.
- [ ] Edges vary intentionally.
- [ ] Colors remain coherent under the chosen illumination.
- [ ] Effects are masked and reversible.
- [ ] Construction and review layers are hidden for export.
- [ ] The editable document opens with its layers intact.
- [ ] The exported image has the requested dimensions.

### 17.2 Diagnose the symptom

| Symptom | Likely cause | Test | Repair |
|---|---|---|---|
| Fill floods the canvas | Open contour or wrong reference | Fill one small enclosed shape | Repair line gap or reference settings |
| Paint appears outside a shape | Clipping or mask on wrong layer | Toggle clipping and inspect base | Reorder layers or repair mask |
| Brush leaves no mark | Locked layer, selection or transparent color | Test on new raster layer | Unlock, clear selection or choose opaque color |
| Colors smear unexpectedly | Mixing brush or wrong mode | Paint two test swatches | Adjust mixing or switch to an opaque brush |
| Lines wobble | Input lag or unstable mapping | Test short strokes at fixed zoom | Adjust stabilization or recalibrate |
| Pressure has no effect | Input path lacks pressure or dynamics off | Compare light and firm marks | Inspect dynamics and input support |
| Clouds look like repeated circles | Uniform shapes and values | Hide detail layers | Group masses and vary edges |
| Buildings lean inconsistently | Mixed perspective systems | Extend major parallel edges | Rebuild the relevant planes |
| Wet road looks like a mirror | Reflections too uniform | Hide glints and compare | Break reflections and vary wet patches |
| Everything looks flat | Values too close or no contact | Inspect grayscale | Separate planes and add contact shadows |
| Scene looks muddy | Excess blending or weak value groups | Toggle blend layers | Restore broad light and shadow families |
| Glow obscures detail | Effect too broad or intense | Toggle finish layer | Mask and reduce opacity |
| Export looks different | Profile, size or hidden layers | Reopen the exported image | Verify export settings and profile |
| MCP paints in wrong place | Zoom, pan or rotation changed | Test three temporary marks | Recalibrate coordinates before continuing |

### 17.3 Score a study

Score each relevant criterion from 0 to 2. Zero means substantial rework, one means a local correction, and two means acceptable for the brief. Record composition, geometry, light, color, materials, edges, editability and delivery separately. An untested item should be marked untested. The artist makes the final decision.

### 17.4 Retake record

Record the document revision, layer, region, observed defect, intended correction and result. For example, the crossing sign loses contrast against a bright cloud. Move the cloud boundary on the sky layer or adjust the sign’s local value. Compare the two versions at thumbnail size. Preserve the selected version and note why it reads better.


## 18. Export and archive

### 18.1 Preserve the master

Save the layered .clip document before exporting. Keep a version before major revisions. Reopen a backup to check that the file is readable and that important folders remain editable. Keep external references and permissions in a project directory. A flattened image cannot preserve the original layer structure.

### 18.2 Screen delivery

1. Hide construction, reference and review layers.
2. Check the crop and canvas pixel dimensions.
3. Use File > Export (Single Layer) or the equivalent export command for the device.
4. Choose PNG for lossless delivery or JPEG when a smaller opaque file is required.
5. Inspect the export settings for scale, transparency and color profile.
6. Export to the requested location, reopen the result and compare it with the canvas.
7. Check dimensions and edges against the brief. Keep the master intact.

For general web delivery, sRGB is a common choice. Verify the recipient’s requirements. A color profile preview helps assess a target profile, but display calibration and viewer support also influence appearance. Keep an embedded profile when the target format and workflow support it.

### 18.3 Print delivery

Confirm trim size, bleed, resolution, accepted format and the printer’s profile. Use the requested proof settings. Keep important content within the safe area specified by the printer. Check dark detail and saturated colors in the proof. Export a separate delivery file. Verify the result with the printer’s workflow when possible.

### 18.4 Transparent assets

Hide the paper or background layer and inspect the transparency grid. Check the silhouette over a light and a dark test background. Export to a format that supports transparency, such as PNG. Reopen the export and inspect for halos. Keep the background test layers hidden.

### 18.5 Hand-off checklist

- [ ] Editable master saved and reopened
- [ ] Approved version identified
- [ ] Export matches intended dimensions and format
- [ ] Reference permissions recorded
- [ ] Hidden guides absent from delivery
- [ ] Alternate lighting versions labeled
- [ ] Known limitations and remaining revisions documented

## 19. Practice curriculum

### 19.1 Foundations

| Lesson | Exercise | Deliverable | Review |
|---|---|---|---|
| 1 | Brush calibration | Swatch sheet with size, opacity and pressure notes | Repeatable marks |
| 2 | Value control | Nine-step scale and three thumbnails | Clear value separation |
| 3 | Color relationships | Warm and cool versions of the same shapes | Coherent light color |
| 4 | Form | Sphere, box, cylinder and cone under one light | Consistent shadow direction |
| 5 | Edges | Hard, soft and lost edges in one study | Clear focal area |
| 6 | Perspective | One-point room and two-point building | Converging edges and scale |
| 7 | Materials | Six boxes with different surface responses | Distinct highlights and texture |
| 8 | Sky | Four weather keys | Readable cloud volume and depth |
| 9 | Environment | Street with foreground, middle and distance | Clear spatial hierarchy |
| 10 | Final project | Original background with editable layers | Brief, light, structure and delivery |

### 19.2 Suggested practice schedule

Use the sequence at your own pace. Repeat a lesson when the criterion is unclear. The time blocks are suggestions for an individual practice session.

- 5 minutes to review the reference and set the brief
- 10 minutes to make thumbnails or swatches
- 20 minutes to paint the main shapes
- 10 minutes to refine and compare
- 5 minutes to record corrections and save

For an assistant, record actual tool time and artist review time separately. Faster brush execution can still produce more repair work. Measure the time to an approved result.

### 19.3 Advanced studies

1. Paint the same street at three times of day.
2. Paint a wet and dry version with identical perspective.
3. Paint a forest from the ground and from a rooftop.
4. Paint a room with mixed warm and cool light.
5. Paint a character against a detailed background with clear separation.
6. Paint one scene using only five value groups.
7. Repaint a focal object in cel, gouache and soft styles.
8. Build a color script for a sequence of five shots.
9. Paint a moving-camera background wider than the visible frame.
10. Export a clean master and two delivery sizes, checking both.

### 19.4 Final assessment

Choose an original scene. Submit a brief, three thumbnails, a perspective layout, a color key, the layered painting and a flattened proof. Explain the light source and the intended focal point. Identify one correction made after review. The artist approves the result against the brief.

### 19.5 Reusable painting brief

```json
{
  "subject": "Quiet street after rain",
  "format": "Landscape 16:9",
  "canvas_pixels": [1920, 1080],
  "camera": "Level view from pavement",
  "light": "Warm sun from upper right",
  "mood": "Quiet anticipation",
  "focal_point": "Sunlit crossing sign",
  "finish": "Painterly animation background",
  "references": ["Original location sketch"],
  "deliverables": ["Layered CLIP", "PNG proof"],
  "review_stages": ["Layout", "Values", "Color", "Lighting", "Finish"]
}
```

This example is a planning record. Change the values to match the actual project. The record does not directly control CSP or an MCP.

## 20. Reference library

### 20.1 Official CSP manual

Use these pages to verify tool behavior and edition restrictions. The manual may describe features added after the version installed on your device. Check the version selector and the actual UI. Links are public documentation.

### 20.2 Artist tutorials

CLIP STUDIO TIPS includes community tutorials. Their settings and artistic methods are examples from individual creators. Check each author’s instructions and material licenses. The studies in this handbook are original exercises inspired by general painting principles.

### 20.3 Studio and art-direction studies

Use studio interviews to understand decisions about composition, light and atmosphere. These sources provide context for the background exercises. The films and production artwork belong to their respective rights holders. Use permitted references and create original studies for distribution.


## Appendix A — Brush experiments and parameter records

### A.1 Make a brush test sheet

Use a separate 2000 × 1400 pixel canvas. Divide it into rows for opaque, soft, textured, mixing and line brushes. For each brush, record the actual subtool name and the device used. Paint a broad patch, a narrow mark, an overlapping stroke, a hard boundary and a tapered stroke. Save the sheet with the brush settings visible in a note layer.

| Parameter | Suggested starting experiment | Change when |
|---|---|---|
| Size | 120 px for blocks, 30 px for planes, 5 px for accents on a 2000 px wide canvas | A mark is too large for the local shape |
| Opacity | 100% for flats, 20% for a glaze | The underlying color should show through |
| Brush density | Start at the preset default | Repeated passes build up too rapidly |
| Hardness | Hard for a cut edge, soft for a broad transition | The form or material changes |
| Stabilization | Compare off, low and medium | Input wobble or lag changes the intended stroke |
| Color mixing | Off for clean flats, on for a tested blend | Overlap should drag existing paint |
| Texture | Start at the preset default | The pattern becomes visible as repetition |
| Pressure dynamics | Compare fixed size with a pressure-controlled duplicate | The real input path supports pressure |

These values are starting experiments, not universal CSP presets. Brush size behavior depends on resolution and zoom. Record the actual brush tip and dynamics because two brushes at the same nominal size can produce different marks.

### A.2 Test opacity and accumulation

Paint four rectangles using the same brush at 25%, 50%, 75% and 100% opacity. On each, make one pass, then three overlapping passes. Observe whether the brush builds opacity within a stroke or only after lifting. Compare with a flat opaque brush. Use this result to decide whether a glaze or a solid shape will be easier to control.

### A.3 Test pressure and taper

Draw a row of strokes with a consistent pressure, followed by a row that increases pressure toward the end. Add a third row that starts and ends lightly. Check both width and darkness. If using pointer automation, compare actual pressure events with a fixed-width drag. A software taper setting may approximate the visual result without measuring pressure.

### A.4 Test color mixing

Place a warm and a cool swatch side by side on one raster layer. On a duplicate, cross the border once using a blending tool. On another duplicate, cross it with a painting brush with Color mixing enabled. Compare how much new pigment appears and how far the existing color drags. Consult [Blending tools][R63] and [Drawing and painting][R9].

### A.5 Troubleshoot brush response

If a stroke stops at a boundary, inspect selections, masks and ruler snapping. If color changes unexpectedly, inspect the layer and brush blending modes, subcolor and mixing. If a stroke appears faint, check opacity, pressure and layer opacity independently. If a large brush lags, test a smaller brush and hide heavy folders in a duplicate document. Preserve the original before flattening anything.

## Appendix B — Lighting and palette studies

### B.1 Build a color key for each time of day

Paint the same simple house and tree five times. Keep the silhouette and camera fixed. Change the sky, light direction, shadow shape and reflected colors together.

| Study | Light | Shadow family | Test |
|---|---|---|---|
| Early morning | Low warm sun | Long cool shadows | Does the roof cast a believable shadow? |
| Noon | Higher, relatively neutral sun | Shorter shadow shapes | Are planes separated without heavy outlines? |
| Overcast | Broad diffuse sky | Soft low-contrast shadows | Can the scene read without a sunbeam? |
| Sunset | Warm directional source | Cooler or neutral shade | Do surfaces respond to the source direction? |
| Night | Local lamps and ambient sky | Deep but readable values | Are light pools attached to actual sources? |

For each key, write down the brightest shape, darkest shape and most saturated accent. Examine the key at small size. If the brightest shape is irrelevant to the story, reduce it or move the focal point.

### B.2 Sample colors responsibly

Use a permitted reference and sample several points within each material. Name the swatches by role, such as roof light, roof shadow, sky near horizon and reflected sky. Compare their values in grayscale. Adjust the sampled palette for the new scene’s light and materials. A single sampled pixel can contain compression, texture or reflected color, so compare neighboring areas.

### B.3 Warm and cool at equal value

Make two grey swatches with similar perceived lightness. Tint one warm and the other cool. Place both beside a saturated green. Observe how the green changes in appearance. Repeat with a blue sky and a warm wall. Check the grayscale view to distinguish hue contrast from value contrast.

### B.4 Light source consistency

On a guide layer, draw arrows from the main source toward a box, sphere and cylinder. Mark which planes face the source. Project cast shadows onto the same ground plane. Add a nearby colored wall and a subtle bounce from it. Hide the guide. If the objects appear to be lit from different directions, revise the shadow shapes.

## Appendix C — Cinematic background studies

### C.1 Cloud morphology

Start with a few distinct cloud families. A cumulus bank has overlapping masses and varied edges. Thin high clouds can appear as broad directional streaks. A low overcast can form a continuous field with subtle value variation. A distant bank can merge into horizon haze. Observe actual skies or permitted photographs for structure.

Paint a five-minute study of each. Use a large opaque brush to establish the silhouette. Place the shadow family, then lit masses. Add small breaks along only some edges. Compare the result at thumbnail size. If every cloud has the same scalloped outline, repaint the large mass.

### C.2 Sunlight through a gap

Paint a shaded street with a gap between buildings. Mark the sun direction on a guide. Project the opening onto the ground and wall. Interrupt the light where a roof, pole or railing blocks it. Repeat a subdued warm bounce in nearby shade. Add a masked glow only around a visible bright source. Check the image with the glow hidden.

### C.3 Wet glass

Draw a window frame and the scene beyond it. Put a subtle reflection of the interior on a separate layer. Add a few droplets with a light edge and small shadow, changing size with depth. Distort what is visible through larger drops. Keep some clear areas. If the glass looks opaque, reduce the droplet density and restore the view beyond it.

### C.4 Rain on a street

Paint exposed and sheltered ground separately. Place runoff beneath gutters and roof edges. Add irregular puddles and broken reflected shapes. Use a few impact rings aligned to the ground perspective. Place distant rain behind objects and a smaller number of near streaks in front. Mask streaks beneath roofs. Review without streaks first to confirm that the environment already feels wet.

### C.5 Distant city and mountain layers

Use at least three overlapping silhouettes. Place the highest contrast in the nearest group. Shift the distant groups toward the atmospheric color while retaining enough separation to read their shapes. Keep skyline scale credible by comparing door and floor heights. Use a few recognizable landmarks in the middle distance. Avoid equal detail across the entire frame.

### C.6 Reflection direction

For a still water plane, identify the reflected object and the water surface. Use the perspective of the plane to place the reflection. Ripple the shape with thin interruptions, broader where the water moves. For rough wet asphalt, use irregular patches and fragmented brightness. Check whether a reflection would be blocked by an intervening object.

### C.7 Foliage under backlight

Group the canopy into a few large shadow masses. Place warm light on selected outer clusters facing the source. Use thinner transmitted light on a small number of leaves where plausible. Keep trunk and branch structure visible through gaps. Paint the sky through the canopy rather than outlining every leaf. Compare near and far foliage edge density.

### C.8 Windows at dusk

Place windows on a perspective grid. Choose which rooms are occupied. Group warm and cool light in irregular clusters. Add depth with dark frames and curtains. Paint restrained light on the facade and wet ground. Keep the strongest illuminated windows subordinate to the focal story point.

### C.9 Scene continuity

For two shots in the same location, record the sun direction, time, weather, palette, major object colors and camera location. Draw a simple overhead plan. When the camera turns, project the same light direction into the new view. Compare the shots side by side. A bright wall in one view should have a plausible relationship to its appearance in the next.

## Appendix D — Detailed correction examples

### D.1 The cloud looks like a collection of balloons

Inspect the silhouette at thumbnail scale. Merge neighboring lobes into a few broad masses. Vary the size and spacing of the remaining lobes. Paint a shared cool underside and a few connected lit planes. Keep the smallest marks near the most complex edge. Recheck against the sky gradient.

### D.2 The building looks tilted

Extend the roof, sill and curb edges on a guide layer. Group lines by their world direction. Check their vanishing points. Verify whether the camera is level or pitched. Repair the main box first, then reposition windows on its planes. Repaint only affected surfaces.

### D.3 The image has too much blue

Inspect the value structure in grayscale. Identify whether the blue comes from the sky, a global correction or repeated local colors. Toggle the grade. Restore distinct material colors under the chosen illumination. Introduce warm or neutral surfaces where the source supports them. Compare with the original color key.

### D.4 The painting looks airbrushed

Hide the soft-effect layers. Locate the major planes and overlaps that lost their boundaries. Restore a few opaque shapes with controlled edges. Keep a soft transition where the surface turns gradually. Add texture at the focal area and review at normal size.

### D.5 The background overwhelms the character

Check contrast behind the face and hands. Simplify or soften the competing region. Adjust the local background value or move a high-contrast edge away from the silhouette. Keep detail elsewhere when it supports the setting. Check the combined image at the size viewers will see.

### D.6 The character looks pasted on

Check the contact points and cast shadow. Compare light direction on the face, clothing and nearby environment. Add a restrained reflected color from the surroundings. Adjust the silhouette’s edge contrast where atmospheric depth warrants it. Review with all glow layers hidden.

### D.7 The image has fill halos

Inspect the edge at 100% against a contrasting background. Check which layers the Fill tool references. Adjust area scaling to extend beneath the line where appropriate. Repair gaps manually on a separate layer. Verify adjacent regions before repeating the fill.

### D.8 The perspective is right but scale feels wrong

Use a door, stair or human-height guide as a scale reference. Compare the widths of windows, floor heights and street width. Place repeated elements at intervals along the ground plane. Adjust the inconsistent object while preserving the horizon and main vanishing points.


## Appendix E — A detailed painting session

This session expands Project A into reviewable passes. The example uses a 1920 × 1080 canvas and a level camera. The coordinates below are normalized fractions from the top left. They are composition suggestions, not pixel instructions for a specific brush.

### E.1 Layout coordinates

| Element | Suggested location | Check |
|---|---|---|
| Horizon | y = 0.43 | Buildings share an eye level consistent with the camera |
| Road vanishing point | x = 0.59, y = 0.43 | Road edges recede toward the point |
| Near building | Left edge to x = 0.31 | Roof and base converge along the building’s depth |
| Crossing sign | x = 0.76, base near y = 0.66 | Silhouette clear against the sky or hills |
| Main cloud bank | Upper right half | Lit tops share the sun direction |
| Wet patches | Lower third | Width and spacing compress with distance |
| Focal region | Crossing and illuminated road | Highest local contrast supports the story |

These placements describe a hypothetical scene. Use an additional vanishing point for any horizontal direction not perpendicular to the picture plane. Adjust the placements when the ground slope changes.

### E.2 Pass A — Thumbnail and composition

Create a folder named 00_Layout. On a raster layer make three thumbnail rectangles. Fill each with a mid-grey. In the first, use dark foreground shapes framing a bright road. In the second, make the crossing a dark silhouette in front of a bright cloud. In the third, place the road in shadow with a bright building edge. Choose the strongest version. Save the alternatives hidden.

Paint with a large opaque brush. Use a maximum of five value groups. Avoid small windows, wires and grass. Check the thumbnail at the scale of a phone preview. If the focal point cannot be identified, change the distribution of the large shapes.

### E.3 Pass B — Perspective

Create a new layer above the chosen thumbnail. Set the horizon and one road vanishing point. Add a second point if the building turns toward the camera. Draw the ground plane and the near building’s box. Add the roof overhang as a separate shape. Construct the crossing posts and check their bases against the ground.

With the perspective ruler active, draw a test edge. Verify that it follows the intended direction. Disable snapping for free curves such as cables and vegetation. Save the layout and hide the guides before painting.

### E.4 Pass C — Local color

Create separate folders for sky, distance, architecture and road. Fill large silhouettes on raster layers. Pick local colors from the palette strip. Keep the sky relatively light and the near building more contrasted. Place a neutral temporary background under the paint to expose gaps. Inspect each boundary at 100%.

Do a grayscale check. If the road and distant hill merge, separate their values. If the sky dominates every edge, lower the contrast of nonfocal clouds. Save a color-block checkpoint.

### E.5 Pass D — Sky

Choose the sun direction outside the upper right of the frame. Fill the sky with a broad gradient. Sketch one cloud silhouette, with a few large masses rather than a row of equal bumps. Paint a cool underside. Place the lit upper planes facing the source. Use a smaller opaque brush for selected lobes.

Keep thin wisps on a separate layer. Let some edges dissolve into haze. Compare with the horizon and the illumination on the building. If the cloud looks solid and metallic, soften selected interior transitions. If it looks like smoke, restore a coherent silhouette and a readable lit side.

### E.6 Pass E — Buildings and wires

Paint the front facade as a broad shape. Add the side plane at a value consistent with its orientation. Draw the roof edge and its projected shadow. Place windows on the established grid. Vary the interior shapes and reflect the sky in selected panes.

Paint utility poles with a few structural planes. Add attachment points and connect them with shallow hanging curves. Check the full view for accidental tangencies. Remove or move a wire that crosses the focal sign awkwardly.

### E.7 Pass F — Ground and vegetation

Establish the dry pavement color. Draw irregular darker wet areas and leave sheltered areas relatively dry. Place reflected colors beneath their sources. Break reflections with flat marks that follow the ground plane. Add small highlights only where the light angle supports them.

Paint foliage in masses. Separate the lit canopy from its underside. Add branch structure and a few leaf clusters at the near edge. Reduce distant texture. Check that the plants meet the ground and do not float above it.

### E.8 Pass G — Light and atmosphere

Project the roof shadow onto the facade and ground. Use the light direction from the sky pass. Add subtle bounce from the road beneath the eaves. Put distant haze on a masked layer. Add a few wet glints near the focal point. Compare with the effect layers hidden.

If the lighting looks disconnected, check the shadow direction and the receiving planes. A glow pass will not repair a misplaced cast shadow. Make the correction on the layer responsible for the geometry.

### E.9 Pass H — Delivery

Hide layout and test layers. Inspect the full view, then the focal sign and road at 100%. Check for paint leaks, stray marks, broken wires and repetitive texture. Save the layered master. Export a PNG and reopen it. Compare dimensions and colors with the canvas. Record any remaining issue in the handoff note.

### E.10 Example revision record

| Revision | Observation | Change | Result to check |
|---|---|---|---|
| Layout 01 | Sign merges with roof | Shift the camera framing slightly | Clear silhouette |
| Color 02 | Far hills compete with the sign | Reduce distant contrast | Sign reads first |
| Light 03 | Roof shadow points the wrong way | Reproject on the ground plane | One consistent sun direction |
| Finish 04 | Glow covers wire detail | Mask the glow behind wires | Wire attachment remains clear |

This record illustrates possible revisions. Actual results require inspection.

## Appendix F — Reference use and review

### F.1 Collect a reference board

Gather a small set of permitted references with distinct jobs. One can establish the location, another the sky, another wet material and another the color key. Label each with its source and purpose. Keep an original note describing the intended composition. A reference board is most useful when the relationship between each image and the painting is explicit.

| Reference | Observe | Apply |
|---|---|---|
| Location photograph | Horizon, scale, roof structure | Construct the layout |
| Sky photograph | Cloud mass, light direction, color at horizon | Design the sky |
| Wet pavement study | Dry patches, reflections, roughness | Paint the road |
| Studio interview | Decisions described by the artist | Understand a process choice |
| Original color key | Chosen value and light relationships | Maintain the approved mood |

### F.2 Compare painting against reference

Open the reference beside the canvas. Compare one variable at a time. For perspective, check horizon and parallel edges. For values, compare in grayscale. For color, compare the role of each swatch under the chosen light. For materials, inspect reflection shape and edge softness. Record what was observed and what was inferred.

### F.3 Review a reference without copying its composition

Identify the general technique, such as a warm light-facing cloud edge above a cool underside. Design a new cloud silhouette, location and camera. Use the technique in the new painting. Check permissions before including source artwork in a distributed project. Link to official galleries where appropriate.

### F.4 Review an AI-painted canvas

Capture a full view and one crop of the focal area. Compare with the brief. Identify at most three high-impact defects. Fix geometry before surface texture. Capture the same views after the correction. Keep the original and revised layers. State which checks were visual and which were unavailable.

### F.5 Acceptance matrix

| Check | Pass | Revise |
|---|---|---|
| Composition | Viewer identifies intended focal region | Several unrelated areas compete |
| Perspective | Major edges and contact points agree | Roof, road or furniture use inconsistent geometry |
| Lighting | Shadows and lit planes support the source | Different objects imply conflicting sources |
| Atmosphere | Depth groups read clearly | Haze covers the entire image evenly |
| Color | Materials remain distinct under shared light | Global tint erases local differences |
| Editability | Major decisions can be revised independently | Effects are baked over the only source layer |
| Delivery | Export matches requested dimensions and crop | Guides, wrong crop or transparency remain |

### F.6 Stop and resume

Save the working document at a reviewed stage. Record active canvas, layer names, brush preset, zoom, selected reference, completed checks and the next intended action. On resume, verify the actual canvas state. Recalibrate pointer mapping if the view changed. Preserve the artist’s edits since the last session.


## Appendix G — Choosing a painting approach

### G.1 Match the brief to the method

| Brief | Begin with | Preserve | Check before finish |
|---|---|---|---|
| Clean animation background | Perspective layout and value key | Architectural edges and depth | Painted surfaces share the sky light |
| Painterly illustration | Large opaque masses | Varied edges and color shifts | Brush texture follows the form |
| Cel character | Clean lineart and flats | Design and expression | Shadow shapes support the pose |
| Soft portrait | Form and light study | Facial landmarks | Soft transitions retain planes |
| Watercolor study | Light ground and transparent washes | Light areas and selected edges | Washes do not erase the silhouette |
| Graphic poster | Large value and color shapes | Readable hierarchy | Text and image have clear space |

### G.2 Layer and mode experiments

| Mode | Trial | Warning |
|---|---|---|
| Normal | Paint a designed shadow color directly | Choose the shadow hue deliberately |
| Multiply | Put a colored shadow on a clipped layer | Saturated bases may become too dark |
| Screen | Test a soft local light | Broad use can flatten contrast |
| Add (Glow) | Add a small bright accent | Strong use can clip color detail |
| Color | Explore a hue and saturation shift | Check the resulting perceived value |
| Overlay | Test a subtle contrast and color change | Neutral values can shift unexpectedly |

Check mode availability and behavior in the current manual. Modes interact with underlying colors and opacity. A mode name alone does not establish a physically correct light. Compare with a Normal-layer paint alternative.

### G.3 Make a reusable palette

Create named swatches for local light, local shadow, reflected light and a focal accent. Arrange them beside the value scale. Paint a test strip over light and dark backgrounds. Save the palette in the project and record the color profile. Adjust the swatches when the illumination changes.

### G.4 Record reproducible brush choices

For each major pass, record the exact subtool name, size, opacity, blending mode, mixing state, stabilization, pressure response and layer type. Add the canvas size and zoom. Describe the intended mark. Keep a sample stroke in a hidden calibration folder.

## Appendix H — Additional exercises by material

### H.1 Ceramic and glass

Paint a ceramic mug beside a transparent glass. Draw each rim as an ellipse aligned to its axis. Paint the mug’s solid body and broad highlight. For the glass, shift the visible background through the curved sides and add narrow reflections. Place the two contact shadows. Hide highlights to compare the underlying silhouettes.

### H.2 Skin under colored light

Use an approved face drawing. Paint a neutral-light version first. Duplicate the color layers and introduce a warm lamp from one side. Shift the lit planes and retain cooler ambient light on the opposite side. Keep the same facial design. Compare in grayscale to verify that the light direction remains legible.

### H.3 Cloth and folds

Draw a hanging sleeve, a bent elbow and a loose hem. Mark the anchor points. Place tension folds from those points and compression folds in the bent area. Paint a broad shadow group, then a few narrow accents at overlaps. Compare cotton and satin versions under the same source.

### H.4 Stone and concrete

Block the main planes. Place joints on the perspective grid. Add a few chipped edges and moisture marks where water collects. Use texture at the appropriate scale. Inspect the foreground and background at the same zoom to check that distant texture has not become too large.

### H.5 Water surface studies

Paint a still pond reflecting a tree. Sketch the reflected mass on the water plane. Duplicate the study and introduce broad shallow ripples. Break reflected shapes with narrow horizontal interruptions in the projected surface. Add a small impact ring in perspective. Compare calm and moving versions.

## Appendix I — Shot continuity

### I.1 Make a location sheet

Draw a simple overhead plan showing the camera, main structures, focal object and light direction. Record the time of day, weather, palette and scale references. Name the shots. Keep the plan available beside each canvas.

### I.2 Paint a reverse view

Place the camera on the opposite side of the location. Recompute the visible planes and vanishing directions. Carry the light direction from the plan into the new view. Check which objects now block the light. Compare the two images as a pair.

### I.3 Track changes

Record changes to signs, doors, props and weather between shots. If a shadow moves, identify the cause. If a puddle changes shape, check the elapsed time and rainfall. Let the director approve deliberate continuity changes.

### I.4 Review a sequence

Arrange small exports in order. Look for unintended jumps in horizon, brightness, dominant color and focal position. Compare neighboring cuts at equal display size. Correct the underlying paint or timing and regenerate the proofs.

## Appendix J — Source index and reading paths

The links below are public references. The handbook’s numerical settings and exercises are original suggestions. The manual documents application behavior. Community tutorials demonstrate individual approaches and may rely on optional materials.

### Official CSP documentation

- [Canvas creation][R26] for dimensions and setup.
- [Drawing and painting][R9], [brush customization][R20] and [brush sizes][R40] for tool calibration.
- [Layers][R4], [layer settings][R5], [layer masks][R3] and [reference layers][R65] for reversible work.
- [Fill tool][R7] for boundaries, reference settings and gap handling.
- [Gradient layers][R2] for editable gradients.
- [Blending tools][R63] and [blending modes][R64] for color mixing and layer interactions.
- [Perspective rulers][R8], [drawing along a ruler][R25] and [ruler basics][R8] for construction.
- [Selection from layer][R16] for isolated adjustments.
- [Tonal correction][R19] and [correction effects][R41] for grading.
- [Color profile preview][R24] and [color settings][R59] for output decisions.
- [Saving][R46], [exporting][R39] and [timelapse][R37] for delivery and process records.

### Illustrated painting tutorials

- [Light and color, part 1][R1] and [part 2][R0] for studying value, hue and illumination.
- [Clouds with simple tools][R10] and [painting sky with clouds][R13] for shape and light studies.
- [Clear blue sky][R12] and [sky in backgrounds][R35] for sky exercises.
- [Beach background process][R11] for a painted environment example.
- [Floral backgrounds][R15] for vegetation and layer studies.
- [Character with a full background][R18] for integrating a subject.
- [Grayscale color and value checks][R62] for diagnosing muddy color.
- [Sky assets][R27] for optional materials-based experiments. Check each material’s license.

### Japanese animation art direction

- [Hiroshi Takiguchi on The Garden of Words][shinkai-garden] discusses colored greys, foliage, rain and sky relationships.
- [CGWORLD on Suzume compositing][shinkai-comp] describes shot-specific color, occlusion and light effects. Read the Japanese article or use a translation.
- The examples above describe particular productions. The exercises in this handbook adapt general principles to original scenes. Film artwork remains the property of its rights holders.

### Suggested reading paths

For a first painting, read Chapters 1 through 6, then Project G. For a cinematic background, read Chapters 7 through 11 and Project A. For character coloring, read Chapters 3, 4, 5 and 12, then Project F. For an MCP assistant, begin with Chapter 16 and Appendix F, then use the relevant project.

[R0]: https://tips.clip-studio.com/en-us/articles/2350
[R1]: https://tips.clip-studio.com/en-us/articles/2349
[R2]: https://help.clip-studio.com/en-us/manual_en/180_layers/Gradient_layers.htm
[R3]: https://help.clip-studio.com/en-us/manual_en/180_layers/Layer_masks.htm
[R4]: https://help.clip-studio.com/en-us/manual_en/180_layers/What_are_layers__63_.htm
[R5]: https://help.clip-studio.com/en-us/manual_en/180_layers/Other_layer_settings.htm
[R7]: https://help.clip-studio.com/en-us/manual_en/420_fill/Fill_Tool.htm
[R8]: https://help.clip-studio.com/en-us/manual_en/510_ruler/Perspective_Rulers.htm
[R9]: https://help.clip-studio.com/en-us/manual_en/240_brushes/Drawing_and_painting.htm
[R10]: https://tips.clip-studio.com/en-us/articles/6969
[R11]: https://tips.clip-studio.com/en-us/articles/5451
[R12]: https://tips.clip-studio.com/en-us/articles/3513
[R13]: https://tips.clip-studio.com/en-us/articles/3612
[R15]: https://tips.clip-studio.com/en-us/articles/12113
[R16]: https://help.clip-studio.com/en-us/manual_en/330_selection/Selection_from_layer.htm
[R18]: https://tips.clip-studio.com/en-us/articles/2450
[R19]: https://help.clip-studio.com/en-us/manual_en/390_filters/Tonal_Correction.htm
[R20]: https://help.clip-studio.com/en-us/manual_en/240_brushes/Customizing_brush_tools.htm
[R21]: https://help.clip-studio.com/en-us/manual_en/180_layers/Using_layers.htm
[R24]: https://help.clip-studio.com/en-us/manual_en/210_file/Preview_of_color_profile.htm
[R25]: https://help.clip-studio.com/en-us/manual_en/510_ruler/Drawing_along_a_perspective_ruler.htm
[R26]: https://help.clip-studio.com/en-us/manual_en/210_file/Creating_a_New_Canvas.htm
[R27]: https://tips.clip-studio.com/en-us/articles/3598
[R33]: https://tips.clip-studio.com/en-us/articles/3594
[R35]: https://tips.clip-studio.com/en-us/articles/3506
[R36]: https://help.clip-studio.com/en-us/manual_en/060_pc/Using_layers.htm
[R37]: https://help.clip-studio.com/en-us/manual_en/210_file/Timelapse.htm
[R39]: https://help.clip-studio.com/en-us/manual_en/210_file/Exporting_files.htm
[R40]: https://help.clip-studio.com/en-us/manual_en/240_brushes/Brush_Size_palette.htm
[R41]: https://help.clip-studio.com/en-us/manual_en/390_filters/Tonal_Correction_Effects.htm
[R46]: https://help.clip-studio.com/en-us/manual_en/210_file/Save_file.htm
[R59]: https://help.clip-studio.com/en-us/manual_en/300_color/Color_Settings_Dialog.htm
[R62]: https://tips.clip-studio.com/en-us/articles/17015
[R63]: https://help.clip-studio.com/en-us/manual_en/240_brushes/Blending_tools.htm
[R64]: https://help.clip-studio.com/en-us/manual_en/180_layers/Blending_modes.htm
[R65]: https://help.clip-studio.com/en-us/manual_en/180_layers/Reference_layers.htm
[shinkai-garden]: https://febri.jp/topics/kotonohanoniwa02/
[shinkai-comp]: https://cgworld.jp/article/202303-cgw294-szmcomp.html

