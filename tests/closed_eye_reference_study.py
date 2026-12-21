"""Private reference study through the same stroke-preview MCP as the original pilot."""
from __future__ import annotations

import asyncio
import base64
from io import BytesIO
from pathlib import Path
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from PIL import Image, ImageDraw, ImageFilter

from rough_sketch_pilot import make_payload, write_layered_psd

# Coordinates describe redrawn contours, not pixels copied from the reference.
# Major clumps first, then facial acting and overlapping sleeve seams.
CONTOURS = """
.69 .50 131 265 123 239 128 212 139 185 147 160 150 147 169 130 195 101 235 83 274 90 314 93 348 116 372 149 395 181 402 216 399 246 396 274 409 294 415 315 420 332 415 347 408 359
.46 .16 278 89 299 80 323 102 337 116 354 129 368 144 378 163
.67 .26 169 131 151 147 141 169 137 190 131 213 130 233 134 250
.55 .22 163 179 151 199 144 219 143 240 143 251 145 268 142 278
.57 .34 271 107 304 127 326 164 341 199 351 228 357 252 348 281 341 304 330 322 312 334
.51 .35 214 123 225 111 238 104 251 103
.57 .43 257 118 238 119 219 137 205 158 187 184 168 205 155 227 144 248 146 282 155 299 162 311 170 319 177 321
.59 .33 234 142 225 154 222 168 225 183 227 193 232 202 239 206 225 203 213 186 216 171
.55 .29 235 148 226 170 241 205 264 214 255 202 253 191 253 184
.61 .41 263 213 272 213 283 218 295 223 286 198 288 162 286 143
.56 .41 294 221 306 235 314 238 326 244 318 230 314 218 309 205
.60 .29 325 241 329 251 335 258 343 270
.49 .18 326 165 336 183 348 211 351 240
.68 .62 168 221 163 237 160 256 165 275 172 301 205 321 230 325 261 330 287 322 311 311
.42 .25 164 237 154 229 148 242 152 255 154 264 157 272 162 276
.67 .45 308 290 316 274 328 268 337 274 346 280 344 294 337 306 329 317 314 317 309 306
.47 .26 313 291 321 280 332 279 338 285
.52 .29 338 285 329 286 322 290 324 304
.67 .36 230 325 231 335 229 345 226 354
.58 .46 284 323 281 332 280 343 286 351
.68 .24 132 263 132 282 111 289 98 305 78 326 78 346 91 365 97 374 103 377 109 381
.52 .23 132 284 112 302 103 320 103 341 102 355 107 370 118 383
.52 .32 135 285 137 315 149 339 172 351
.56 .34 141 321 143 342 149 354 169 362
.67 .42 118 377 107 399 116 419 127 436 129 442 132 448 136 452
.56 .29 118 425 117 435 108 442 101 441 109 449 120 446 126 444
.62 .28 408 320 420 346 405 369 402 390 399 403 407 413 405 427 403 445 383 461 369 467
.62 .26 373 321 370 348 351 378 329 384
.53 .20 395 346 390 379 375 407 360 432 354 444 351 453 351 463
.56 .36 352 459 363 477 382 482 394 470 401 464 408 456 414 453 405 460 392 464 385 460
.43 .20 291 319 286 327 287 338 290 342
"""
FEATURES = """
.42 .22 170 205 180 198 198 195 208 201
.41 .23 258 227 270 225 283 230 289 235
.40 .95 168 245 177 236 189 232 202 243
.82 .35 171 243 181 239 193 237 202 243
.65 .20 168 244 166 243 164 241 163 239
.83 .34 250 251 263 240 279 243 291 261
.59 .20 252 250 265 246 279 249 291 262
.58 .18 289 259 291 261 293 263 295 264
.49 .20 215 253 215 254 217 256 218 257
.60 .48 206 274 214 274 224 275 236 279 235 287 229 296 220 297 208 298 201 288 206 274
.56 .36 199 350 207 350 216 350 225 354 241 359 256 354 274 346 283 342 294 340 303 342
.75 .59 194 354 178 354 168 371 160 393 149 416 135 451 129 476 130 487 140 494 147 498
.58 .31 129 478 137 471 146 471 157 470 168 470 178 468 186 471
.53 .22 145 421 150 405 154 395 161 390
.59 .36 181 383 177 407 180 432 184 459 187 476 186 507 191 548
.69 .57 220 482 224 466 234 427 255 393 268 371 282 358 298 354 314 351 326 365 332 390
.72 .44 332 390 342 426 347 464 353 500 356 521 362 543 364 552
.68 .42 230 452 248 448 270 455 284 468 296 480 302 496 302 509
.70 .42 220 480 233 468 250 470 267 479 279 485 294 498 302 509 289 513 274 506 265 499
.51 .26 213 449 204 448 195 448 184 448
.52 .23 186 469 195 469 208 470 221 470
.55 .29 194 354 191 362 194 374 202 382 212 391 224 383 234 379 242 388 251 389 260 385
.53 .27 194 367 200 387 219 392 234 382 242 391 251 393 261 389
.53 .28 274 347 264 350 256 356 259 377
.60 .28 150 483 155 504 154 530 158 554
.54 .23 150 504 145 523 140 534 132 550
.70 .31 234 476 221 497 205 532 201 553
.69 .34 269 486 263 509 251 534 241 558
.57 .25 351 497 360 521 375 539 385 553
"""
ACCENTS = """
.54 .28 111 185 108 176 117 176 119 181 128 180 127 188 121 190 123 197 116 198 112 193 105 200 98 192 103 187 105 185 108 185 111 185
.59 .36 89 250 89 240 102 240 103 250 112 253 107 264 99 261 103 274 92 278 88 267 78 271 73 260 81 255 83 254 86 255 89 250
.57 .30 428 188 428 181 435 181 437 187 446 184 446 194 439 195 444 204 435 210 430 200 423 206 414 200 420 193 420 189 424 187 428 188
.52 .22 424 249 423 242 431 242 432 248 439 246 441 255 434 258 440 266 431 271 426 263 419 269 410 263 416 256 417 252 420 250 424 249
.52 .24 432 351 435 342 443 347 439 354 448 355 447 362 439 361 441 369 431 376 431 365 422 365 420 357 429 357 427 352 429 350 432 351
"""


def payload(spec: str, brush: float):
    out = make_payload(spec, brush)
    # make_payload's generic grid is 600 x 700; remap this 493 x 621 study.
    out["width"], out["height"] = 986, 1242
    for stroke in out["strokes"]:
        for pt in stroke["points"]:
            pt["x"] *= 600 / 493
            pt["y"] *= 700 / 621
    return out


def tint(image: Image.Image, rgb, opacity=1):
    result = Image.new("RGBA", image.size, (*rgb, 0))
    result.putalpha(image.getchannel("A").point(lambda a: a * opacity))
    return result


async def main():
    root = Path(__file__).resolve().parents[1]
    dest = root / "tests" / "fixtures" / "closed-eye-reference-study"
    dest.mkdir(exist_ok=True)
    canvases = []
    async with asyncio.timeout(30):
        params = StdioServerParameters(command=sys.executable, args=["-B", str(root / "server.py")])
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                for spec, brush in [(CONTOURS, 5.6), (FEATURES, 5.8), (ACCENTS, 4.3)]:
                    result = await session.call_tool("csp_preview_strokes", payload(spec, brush))
                    if result.isError:
                        raise RuntimeError(result.content)
                    canvases.append(Image.open(BytesIO(base64.b64decode(result.content[1].data))).convert("RGBA"))
    contours, features, accents = canvases
    lines = tint(contours, (57, 46, 46))
    lines.alpha_composite(tint(features, (49, 40, 43)))
    # Round out the eyes without a hard graphic fill; these are also MCP strokes.
    decorations = tint(accents, (82, 66, 67), .9)
    blush_mask = Image.new("L", lines.size)
    mask = ImageDraw.Draw(blush_mask)
    for x, y, rx, ry, intensity in [(181, 267, 15, 9, 114), (273, 281, 17, 10, 108),
                                    (327, 292, 6, 8, 60)]:
        mask.ellipse(tuple(2 * v for v in (x-rx, y-ry, x+rx, y+ry)), fill=intensity)
    blush = Image.new("RGBA", lines.size, (229, 121, 113, 0))
    blush.putalpha(blush_mask.filter(ImageFilter.GaussianBlur(11)))
    paper = Image.new("RGBA", lines.size, (250, 245, 237, 255))
    preview = paper.copy()
    for layer in (blush, decorations, lines):
        preview.alpha_composite(layer)
    preview.convert("RGB").save(dest / "closed-eye-sketch.png")
    write_layered_psd(dest / "closed-eye-sketch.psd", [
        ("MCP - Pencil lines", lines), ("Flowers", decorations),
        ("Cheek color", blush), ("Paper", paper),
    ], preview)
    print("Verified three MCP stroke passes and a four-layer PSD.")


if __name__ == "__main__":
    asyncio.run(main())
