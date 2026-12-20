---
name: anime-csp-mcp
description: Control CLIP STUDIO PAINT via the anime_csp_mcp stdio MCP server to draw anime, rough sketches, lineart, in-betweens, frame-by-frame animation, coloring, and post-processing.
---

# Anime CSP MCP Agent Skill

Use this skill when controlling CLIP STUDIO PAINT (CSP) through the `anime_csp_mcp` MCP server to create anime illustrations, rough sketches, clean lineart, frame-by-frame animations, in-betweens, cel-shaded coloring, and post-processing effects.

## 1. Core Execution Loop (Mandatory)

`anime_csp_mcp` operates on visible-window inspection, screenshot-bound normalized coordinates (`[0.0, 1.0]`), preflight-approved atomic inputs, registered shortcut commands, and Auto Actions.

Always follow this loop:
1. **Health & Capabilities**: Call `csp_health` and `csp_capabilities` at session start.
2. **Focus & Capture**: Call `csp_focus` (or `csp_launch` if not running), then `csp_capture` to get a fresh `captureId` and inspect the UI.
3. **Preflight**: Before any atomic input (`csp_move_pointer`, `csp_click`, `csp_drag`, `csp_scroll`, `csp_type_text`, `csp_navigation_key`, `csp_run_command`, `csp_run_auto_action`, `csp_run_command_sequence`), call `csp_preflight` with the exact tool name and arguments.
4. **Re-capture**: After `csp_preflight` approves, call `csp_capture` again before executing the input tool (required by the server protocol).
5. **Execute & Verify**: Run the input tool, then verify the visual result with `csp_wait_visual_change`, `csp_compare_captures`, or `csp_capture`.

## 2. Anime Production Workflows

### A. Rough Sketches & Construction
- **Setup**: Open or create a canvas using `csp_open_document` (for whitelisted input assets) or registered New Canvas commands via `csp_run_command`.
- **Brush & Layer**: Click the Pencil/Rough brush and lower layer opacity in the Layer panel using `csp_click` with normalized coordinates from `csp_capture`.
- **Drawing Strokes**: Use `csp_drag` with smooth multi-point paths in normalized `[0, 1]` coordinates to sketch gesture lines, head/body construction (loomis/anime proportions), and pose silhouettes.
- **Iteration**: Use `csp_run_command` for Undo/Redo or `csp_cancel` if a modal dialog appears unexpectedly.

### B. Lineart & Clean-up
- Create a new raster or vector layer above the rough sketch.
- Select a G-Pen or Mapping Pen tool.
- Trace clean, confident anime linework over the rough sketch using `csp_drag`.
- Toggle rough sketch visibility by clicking its eye icon in the Layer panel (`csp_click`).

### C. Frame-by-Frame Animation & In-betweens
- **Timeline & Animation Folder**: Use `csp_list_commands` to find registered timeline/animation commands (e.g., New Animation Cel, Enable Onion Skin, Next/Previous Frame, Play/Stop).
- **Keyframes**:
  1. Draw Keyframe 1 (e.g., anticipation pose) on Cel 1.
  2. Advance on the timeline and create Cel 2, then draw Keyframe 2 (e.g., action/follow-through pose).
- **In-betweens**:
  1. Enable **Onion Skin** so both previous and next keyframes are visible.
  2. Insert a new Animation Cel between Keyframe 1 and Keyframe 2.
  3. Inspect the ghosted keyframes via `csp_capture` and draw the interpolated intermediate pose (`csp_drag`) halfway along the motion arc, preserving volume and anime proportions.
- **Timing Check**: Trigger playback or step through frames with `csp_run_command` and verify motion with `csp_capture`.

### D. Coloring & Cel Shading
- **Flat Colors**: Select the Fill (Bucket) tool or Lasso Fill, pick colors from the Color Wheel/Palette, and click/drag on a color layer below the lineart.
- **Color Verification**: Use `csp_sample_pixel` on `captureId` to verify exact RGBA values on the canvas.
- **Cel Shading & Highlights**:
  - Add a shadow layer (Multiply/Clip to Layer Below) and paint hard-edged anime shadows with `csp_drag`.
  - Add rim lights and eye/hair highlights on an Add (Glow) or Screen layer.

### E. Post-Processing & Export
- **Auto Actions**: Call `csp_list_auto_actions` to discover user-registered post-processing Auto Actions (e.g., chromatic aberration, bloom, vignette, paper texture, color grading) and run them with `csp_run_auto_action`.
- **Exporting**:
  - Trigger export via registered command/menu.
  - When a native `#32770` file dialog appears, use `csp_inspect_ui` to get the dialog `HWND` and `csp_native_file_dialog` with a validated path (`csp_validate_path`) in the `Exports` root.
  - Confirm completion with `csp_wait_for_file` and `csp_scan_exports`.

## 3. Rules & Constraints

- **No `Ctrl+S`**: The production policy blocks `Ctrl+S` and file-I/O Auto Actions. Always use the configured `Working`/`Exports` roots and `csp_native_file_dialog`.
- **Dialog Lock**: Any visible `#32770` dialog invalidates normal screenshot inputs. Handle it exclusively with `csp_native_file_dialog` or `csp_cancel`.
- **Coordinate Precision**: Always derive normalized `(x, y)` coordinates from the most recent `csp_capture` image. Never guess coordinates blindly.
