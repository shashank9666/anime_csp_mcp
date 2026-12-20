"""Render proposed strokes without reading or changing a CSP document."""
from __future__ import annotations

from io import BytesIO
import math

from PIL import Image, ImageDraw
from pydantic import BaseModel, Field


class PreviewPoint(BaseModel):
    x: float = Field(ge=0, le=1)
    y: float = Field(ge=0, le=1)
    pressure: float = Field(default=0.5, ge=0, le=1)


class PreviewStroke(BaseModel):
    points: list[PreviewPoint] = Field(min_length=2, max_length=256)


def render_preview(strokes: list[PreviewStroke], width: int, height: int, brush_px: float) -> bytes:
    # Supersampling keeps small strokes legible; the MCP schema bounds allocations.
    scale = 2
    image = Image.new("RGBA", (scale * width, scale * height))
    draw = ImageDraw.Draw(image)
    ink = (28, 76, 155, 255)
    for stroke in strokes:
        previous = None
        for point in stroke.points:
            x = scale * (width - 1) * point.x
            y = scale * (height - 1) * point.y
            radius = scale * brush_px * (0.15 + 0.85 * point.pressure) / 2
            if previous is not None:
                px, py, pr = previous
                distance = math.hypot(x - px, y - py)
                if distance:
                    nx, ny = (py - y) / distance, (x - px) / distance
                    draw.polygon(
                        [(px + nx * pr, py + ny * pr), (x + nx * radius, y + ny * radius),
                         (x - nx * radius, y - ny * radius), (px - nx * pr, py - ny * pr)],
                        fill=ink,
                    )
            draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=ink)
            previous = x, y, radius
    out = BytesIO()
    image.resize((width, height), Image.Resampling.LANCZOS).save(out, format="PNG")
    return out.getvalue()
