"""Original rough-sketch pilot. Run from the repo: python -B tests/rough_sketch_pilot.py."""
from __future__ import annotations

import asyncio
import base64
from io import BytesIO
from pathlib import Path
import re
import sys
from struct import pack

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from PIL import Image

# Each row is an authored gesture: pressure endpoints, start, and cubic segments.
# 3/4 view facing right; the right eye is narrower and the near cheek wider.
ROUGH = """
.32 .16 185 362 174 328 172 280 180 257 184 235 193 218 205 204
.43 .27 418 265 421 280 416 304 413 319 412 338 426 348 435 360 443 371 428 377 415 376
.40 .27 422 378 418 398 412 422 403 436 388 452 361 471 342 474 308 476 273 451 249 440 223 426 204 407 195 387
.62 .32 191 365 180 348 158 346 157 367 155 385 170 413 190 414 201 413 205 403 204 396
.42 .18 166 370 173 357 186 363 189 377 194 389 183 382 185 395
.48 .58 177 327 158 298 132 270 126 241 137 246 143 243 150 241 146 192 165 160 200 135 224 118 258 107 289 109
.62 .36 248 112 277 92 317 89 353 103 386 116 414 134 426 153 438 170 441 192 439 210 433 191 421 182 408 174
.68 .34 385 145 412 164 434 198 432 235 431 252 426 263 417 276 413 252 401 237 387 228
.72 .23 380 158 387 186 377 223 360 243 337 270 309 285 274 294 293 275 306 255 313 229
.68 .19 336 145 330 191 300 233 246 253 232 260 219 268 202 285 207 261 215 243 222 230
.64 .17 271 138 247 157 229 174 218 199 201 230 193 270 196 321 194 333 191 347 183 352
.47 .16 206 182 185 207 175 246 176 280 175 298 178 314 183 328
.38 .13 302 123 281 134 265 153 255 172
.35 .14 398 204 400 219 398 231 393 242
.53 .21 243 319 260 310 283 305 307 310 315 312 323 315 325 315
.55 .23 374 306 383 300 394 300 405 305
.85 .38 246 343 263 327 287 324 305 332 312 335 319 342 323 346
.32 .14 254 350 270 357 286 358 303 353 310 351 317 349 321 346
.60 .32 372 340 380 326 396 324 408 329
.31 .13 374 345 383 351 394 350 402 347
.48 .37 283 329 267 331 270 355 284 355 300 354 303 331 290 329
.52 .34 393 326 383 327 383 347 391 348 401 350 405 333 400 328
.92 .92 287 337 293 338 294 346 289 347 283 347 282 338 287 337
.87 .85 395 333 400 334 400 342 395 343 390 343 391 334 395 333
.44 .18 389 369 392 363 398 365 402 368
.51 .22 356 403 366 406 377 399 385 400 394 401 400 398 406 397
.30 .14 373 413 384 414 392 413 396 411
.57 .33 250 448 256 476 252 495 238 509 219 524 195 530 165 539 122 551 88 577 76 619
.51 .28 359 476 355 493 356 510 372 522 390 537 420 537 449 551 474 563 495 589 512 629
.56 .23 237 512 249 534 272 558 319 573 342 567 369 547 373 524
.46 .21 198 531 210 575 254 605 309 626 361 602 395 574 405 537
.28 .12 320 574 319 595 313 605 311 618
"""
GUIDES = """
.25 .21 184 290 176 210 221 141 300 136 378 131 428 188 431 263 434 333 395 382 326 390 253 398 193 357 184 290
.25 .18 341 145 377 197 389 262 390 318 390 363 376 428 351 477
.24 .15 200 349 255 322 335 322 418 333
.22 .14 216 403 270 422 341 423 409 407
.24 .13 245 482 276 506 318 522 362 528
"""


def make_payload(spec: str, brush=4):
    strokes = []
    for row in spec.strip().splitlines():
        start_p, end_p, x, y, *coordinates = map(float, row.split())
        assert coordinates and len(coordinates) % 6 == 0
        samples = [(x, y)]
        for i in range(0, len(coordinates), 6):
            a, b, c, d, ex, ey = coordinates[i:i + 6]
            for k in range(1, 17):
                t = k / 16
                s = 1 - t
                samples.append((s**3*x + 3*s*s*t*a + 3*s*t*t*c + t**3*ex,
                                s**3*y + 3*s*s*t*b + 3*s*t*t*d + t**3*ey))
            x, y = ex, ey
        points = []
        for n, (x, y) in enumerate(samples):
            u = n / (len(samples) - 1)
            p = ((1 - u) * start_p + end_p * u) * (0.68 + 1.15 * u * (1-u))
            points.append({"x": x / 600, "y": y / 700, "pressure": p})
        strokes.append({"points": points})
    return {"width": 1200, "height": 1400, "strokes": strokes, "brush_px": brush}


def write_layered_psd(path, layers, composite):
    """Write a minimal 8-bit RGB PSD, preserving each handoff layer as raster."""
    records, pixels = [], []
    for name, original in reversed(layers):  # PSD records are bottom to top.
        left, top, right, bottom = original.getchannel("A").getbbox()
        cropped = original.crop((left, top, right, bottom))
        channels = [pack(">H", 0) + band.tobytes() for band in cropped.split()]
        label = name.encode("ascii")
        pascal = bytes([len(label)]) + label
        pascal += b"\0" * (-len(pascal) % 4)
        extra = pack(">II", 0, 0) + pascal
        records.append(
            pack(">iiiiH", top, left, bottom, right, 4)
            + b"".join(pack(">hI", channel, len(data))
                       for channel, data in zip((0, 1, 2, -1), channels))
            + b"8BIMnorm" + bytes([255, 0, 0, 0]) + pack(">I", len(extra)) + extra
        )
        pixels.extend(channels)
    layer_info = pack(">h", len(layers)) + b"".join(records + pixels)
    layer_info += b"\0" * (len(layer_info) % 2)
    layer_section = pack(">I", len(layer_info)) + layer_info + pack(">I", 0)
    width, height = composite.size
    header = pack(">4sH6xHIIHH", b"8BPS", 1, 3, height, width, 8, 3)
    merged = b"".join(channel.tobytes() for channel in composite.convert("RGB").split())
    path.write_bytes(header + pack(">III", 0, 0, len(layer_section)) + layer_section
                     + pack(">H", 0) + merged)
    with Image.open(path) as check:
        assert check.size == (width, height) and check.n_frames == len(layers)
        assert [item[0] for item in check.layers] == [name for name, _ in reversed(layers)]


async def main():
    folder = Path(__file__).resolve().parent / "fixtures" / "three-quarter-rough"
    folder.mkdir(exist_ok=True)
    root = folder.parents[2]
    async with asyncio.timeout(20):
        args = StdioServerParameters(command=sys.executable, args=["-B", str(root / "server.py")])
        async with stdio_client(args) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                rendered = []
                for name, spec, brush in [("rough-strokes", ROUGH, 7), ("construction-guides", GUIDES, 4)]:
                    response = await session.call_tool("csp_preview_strokes", make_payload(spec, brush))
                    if response.isError:
                        raise RuntimeError(response.content)
                    data = base64.b64decode(response.content[1].data)
                    png = Image.open(BytesIO(data)).convert("RGBA")
                    assert png.size == (1200, 1400) and png.getpixel((0, 0))[3] == 0
                    assert png.getbbox() is not None
                    (folder / f"{name}.png").write_bytes(data)
                    rendered.append(png)
    rough, guides = rendered
    teal = Image.new("RGBA", rough.size, (57, 146, 172, 255))
    teal.putalpha(guides.getchannel("A").point(lambda x: x * 0.36))
    paper_layer = Image.new("RGBA", rough.size, (248, 246, 241, 255))
    paper = paper_layer.copy()
    paper.alpha_composite(teal)
    paper.alpha_composite(rough)
    paper.convert("RGB").save(folder / "rough-sketch-review.png")
    write_layered_psd(folder / "three-quarter-rough-pilot.psd",
                      [("AI Assist - Rough", rough), ("Construction guides", teal),
                       ("Paper", paper_layer)], paper)
    print("MCP verified: 32 rough strokes, 5 guide strokes; three 1200x1400 PNGs.")


if __name__ == "__main__":
    asyncio.run(main())
