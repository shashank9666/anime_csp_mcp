---
name: anime-csp-mcp
description: Control CLIP STUDIO PAINT via the anime_csp_mcp stdio MCP server using an authentic Japanese anime studio production pipeline (Storyboard, Layout, Genga, Douga, Lineart, Coloring, and Satsuei/Compositing).
---

# Anime CSP MCP Agent Skill

Use this skill when controlling CLIP STUDIO PAINT (CSP) through `anime_csp_mcp` to produce anime illustrations and frame-by-frame animations following a **Japanese anime studio pipeline**.

## 1. Core Execution Loop (Mandatory)

`anime_csp_mcp` operates on visible-window inspection, screenshot-bound normalized coordinates (`[0.0, 1.0]`), preflight-approved atomic inputs, registered shortcut commands, and Auto Actions.

Always follow this loop:
1. **Health & Capabilities**: Call `csp_health` and `csp_capabilities` at session start.
2. **Focus & Capture**: Call `csp_focus` (or `csp_launch` if not running), then `csp_capture` to get a fresh `captureId` and inspect the UI.
3. **Preflight**: Before any atomic input (`csp_move_pointer`, `csp_click`, `csp_drag`, `csp_scroll`, `csp_type_text`, `csp_navigation_key`, `csp_run_command`, `csp_run_auto_action`, `csp_run_command_sequence`), call `csp_preflight` with the exact tool name and arguments.
4. **Re-capture**: After `csp_preflight` approves, call `csp_capture` again before executing the input tool.
5. **Execute & Verify**: Run the input tool, then verify the visual result with `csp_wait_visual_change`, `csp_compare_captures`, or `csp_capture`.

---

## 2. Japanese Anime Studio Production Pipeline

### Stage 1: Storyboard (*Ekonte* / 絵コンテ)
- **Goal**: Establish camera framing, cut composition, character placement, and rough timing.
- **CSP Actions**:
  - Open or create a canvas (`csp_open_document` or registered New Canvas command via `csp_run_command`).
  - Select a rough pencil brush (`csp_click`) and sketch loose thumbnail panels, camera arrows, and action beats (`csp_drag`).

### Stage 2: Layout (*Reiauto* / レイアウト)
- **Goal**: Define exact 16:9 camera framing, perspective grids, and character-to-background scale.
- **CSP Actions**:
  - Create a **Layout** folder/layer above the storyboard.
  - Draw perspective lines, horizon, and character placement boxes (`csp_drag`).

### Stage 3: Rough Key Animation (*Genga* / 原画)
- **Goal**: Draw the primary storytelling poses (anticipation, action, follow-through) on the timeline.
- **CSP Actions**:
  - Use `csp_list_commands` to find registered timeline commands (New Animation Folder, New Animation Cel, Next/Previous Frame, Play/Stop).
  - Sketch loose, expressive keyframes on separate cels (`csp_drag`) using a colored pencil (e.g., red/blue) for construction and shadow-line indicators.

### Stage 4: In-betweens (*Douga* / 動画)
- **Goal**: Smooth out motion between *Genga* keyframes while preserving character volume and arcs.
- **CSP Actions**:
  - Enable **Onion Skin** via `csp_run_command` so previous and next keyframes are visible.
  - Insert new Animation Cels between keyframes.
  - Inspect ghosted frames via `csp_capture` and draw interpolated poses (`csp_drag`) along the motion arc.
  - Scrub or play back the timeline (`csp_run_command`) to verify timing.

### Stage 5: Clean-up & Lineart (*Shiage* Prep / 線画)
- **Goal**: Convert rough *Genga* and *Douga* into crisp, closed, studio-grade anime lineart.
- **CSP Actions**:
  - Lower rough layer opacity (`csp_click` on Layer panel) and create a clean Vector/Raster lineart layer above it.
  - Select G-Pen or Mapping Pen and trace clean, closed contours (`csp_drag`) so flat fills do not leak.
  - Mark shadow/highlight boundaries with thin colored guide lines (e.g., red/blue) if needed.

### Stage 6: Coloring & Cel Shading (*Saishoku* / 彩色)
- **Goal**: Apply flat base colors, hard-edged anime shadows, and specular highlights.
- **CSP Actions**:
  - Create a **Color** layer below the lineart (or set Lineart as a Reference Layer).
  - Use the Fill (Bucket) tool (`csp_click`) to lay down flat base colors.
  - Use `csp_sample_pixel` on `captureId` to verify exact RGBA values.
  - Add a **Shadow** layer (Multiply / Clip to Layer Below) and paint crisp cel-shaded shadows (`csp_drag`), followed by eye/hair highlights on an **Add (Glow)** or **Screen** layer.

### Stage 7: Compositing & Post-Processing (*Satsuei* / 撮影)
- **Goal**: Add studio camera polish—bloom, chromatic aberration, color grading, and atmospheric effects—then export.
- **CSP Actions**:
  - Call `csp_list_auto_actions` to discover registered post-processing Auto Actions and run them with `csp_run_auto_action`.
  - Export the finished illustration or animation sequence via registered export command + `csp_inspect_ui` + `csp_native_file_dialog` into the `Exports` root.
  - Verify output with `csp_wait_for_file` and `csp_scan_exports`.

---

## 3. Rules & Constraints

- **No `Ctrl+S`**: The production policy blocks `Ctrl+S` and file-I/O Auto Actions. Always use the configured `Working`/`Exports` roots and `csp_native_file_dialog`.
- **Dialog Lock**: Any visible `#32770` dialog invalidates normal screenshot inputs. Handle it exclusively with `csp_native_file_dialog` or `csp_cancel`.
- **Coordinate Precision**: Always derive normalized `(x, y)` coordinates from the most recent `csp_capture` image.

## Drawing References & Pressure-Sensitive Workflow

When drawing characters, poses, or anatomy in Clip Studio Paint, use the direct pressure-sensitive tools (`csp_set_canvas_bounds` + `csp_quick_draw` with `region="canvas"`, `csp_pen_stroke`, `csp_pen_curve`, `csp_pen_tap`) and refer to these local guides as needed:

- **Quick Guide & Pressure Cheat Sheet**: `docs/ANIME_DRAWING_REFERENCE.md` (head/face construction, shiny eyes, expressions, proportions, hands/feet, poses, shading, and `PT_PEN` pressure ranges).
- **Full Pose & Anatomy Reference**: `docs/references/draw_amazing_manga_characters.md` (extracted 226-page reference book).
- **Real Studio Pipeline**: `docs/ANIME_STUDIO_PIPELINE.md` (Otsu Animation Pre-production → Layout (LO) → Enshutsu → Sakkan → Douga → Compositing).

## Brush, Size, Opacity & Color Settings (per Stage)

Use `csp_quick_shortcut` with CSP's default shortcuts (`[` / `]` = decrease/increase brush size, `1`–`0` = opacity 10%–100%, `X` = swap main/sub color) before drawing each layer:

| Stage | Layer | Tool / Brush | Size | Opacity | Color | Pressure (`PT_PEN`) |
|---|---|---|---|---|---|---|
| **1. Layout (LO)** | New layer (`csp_new_layer`) | Pencil / Rough pen | `2–4 px` | `30–50%` | Light blue or gray | `0.14 – 0.25` |
| **2. Douga (Line Art)** | New layer (`csp_new_layer`) | G-pen / Mapping pen | `3–5 px` | `100%` | Black / dark brown | `0.25 – 0.92` (tapered) |
| **3. Flat Color** | Layer below Douga | Fill (`G`) / Round brush | `20–40 px` | `100%` | Base palette | `0.60 – 0.85` |
| **4. Cel Shading** | New clipped layer | G-pen / Watercolor | `10–25 px` | `60–100%` | Cool/warm shadow | `0.30 – 0.70` |
| **5. Highlights** | Top layer | G-pen / `csp_pen_tap` | `2–6 px` | `100%` | White / pale tint | `0.40 – 0.85` |

> **Tip**: Avoid calling `csp_select_tool('pen')` repeatedly—in CSP, pressing `P` cycles through the Pen/Pencil/Sketch tool group (which can land on Chalk or a thick brush). Select your intended brush once or click its sub-tool slot explicitly.
