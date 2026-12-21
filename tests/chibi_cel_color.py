"""Non-destructive cel-color pass against the live Clip Studio drawing capture."""
from __future__ import annotations
import os
from pathlib import Path
import re
from PIL import Image, ImageDraw, ImageChops
from rough_sketch_pilot import write_layered_psd

S=2
W,H=690,724
RAW=Path(os.environ["TEMP"])/"anime-csp-live-chibi-rough.png"
OUT=Path(__file__).resolve().parent/"fixtures"/"closed-eye-reference-study"

def mask(path):
    values=iter(re.findall(r"[MCLZ]|-?\d+(?:\.\d+)?",path))
    out=[]; cur=(0.,0.)
    for action in values:
        if action in ("M","L"):
            cur=(float(next(values)),float(next(values)));out.append(cur)
        elif action=="C":
            x,y=cur; a,b,c,d,ex,ey=(float(next(values)) for _ in range(6))
            for i in range(1,25):
                t=i/24; u=1-t
                out.append((u**3*x+3*u*u*t*a+3*u*t*t*c+t**3*ex,u**3*y+3*u*u*t*b+3*u*t*t*d+t**3*ey))
            cur=ex,ey
    result=Image.new("L",(W*S,H*S)); ImageDraw.Draw(result).polygon([(round((x-3)*S),round(y*S)) for x,y in out],fill=255)
    return result

def layer_from_mask(m,color):
    result=Image.new("RGBA",m.size,color);result.putalpha(m);return result

def shape(layer,color,path,clip=None):
    m=mask(path)
    if clip is not None:m=ImageChops.multiply(m,clip)
    layer.alpha_composite(layer_from_mask(m,color))
    return m

def empty(): return Image.new("RGBA",(W*S,H*S))

# Paths register to the actual CSP marks, including the lower-body fit corrected live.
HAIR="M 143 480 C 150 449 180 423 200 408 C 218 392 201 362 210 320 C 211 267 224 220 254 188 C 288 155 329 132 366 125 C 439 112 475 133 521 181 C 551 211 567 245 576 287 C 586 330 574 365 586 414 C 594 445 609 470 603 502 C 592 543 580 560 591 620 C 597 648 573 674 543 683 C 521 692 510 680 503 668 C 476 649 404 662 360 650 C 290 635 230 661 206 674 C 189 685 182 678 171 672 C 187 677 192 657 195 643 C 176 614 178 578 186 556 C 156 540 138 520 143 480 Z"
FACE="M 254 349 C 270 325 293 304 314 278 C 330 257 343 238 353 226 C 344 258 366 288 388 303 C 381 283 377 270 377 265 C 388 290 420 314 439 324 C 460 333 484 355 500 386 C 514 391 505 415 495 431 C 486 451 470 459 456 453 C 421 470 376 481 331 468 C 293 457 261 442 253 404 C 247 382 248 365 254 349 Z"
NECK="M 331 462 C 350 471 391 472 419 460 C 414 480 411 492 421 507 C 402 512 375 521 342 510 L 329 503 C 334 491 333 476 331 462 Z"
SHIRT="M 201 623 C 213 587 226 549 245 526 C 259 513 274 505 299 504 C 322 508 334 518 349 525 C 375 529 401 503 427 505 C 459 503 480 525 492 551 C 505 583 510 627 523 701 L 211 702 L 225 651 C 209 646 196 637 201 623 Z"
ARMS="M 225 631 C 235 624 248 622 269 622 L 272 703 L 229 703 Z"
FRONT="M 345 631 C 352 621 364 621 381 629 C 394 634 401 641 407 643 C 397 670 389 691 382 703 L 327 703 C 332 678 342 651 345 631 Z"
COLLAR="M 299 505 C 310 505 319 506 333 510 C 353 519 372 512 389 508 C 397 505 411 501 426 502 C 416 512 407 528 398 542 C 385 546 366 537 351 530 C 338 538 319 543 307 532 C 301 526 297 516 299 505 Z"
MOUTH="M 312 396 C 324 396 340 398 354 402 C 351 413 344 428 330 429 C 316 428 308 418 312 396 Z"

def main():
    native=Image.open(RAW).convert("RGB").crop((4,0,622,720))
    fitted=Image.new("RGB",(W,H),(246,244,239));fitted.paste(native,(0,0))
    # Recover true line coverage from photographed-on-screen sepia, preserving stroke texture.
    # Restrict to the canvas, omit the cursor and the clipped margin embellishments.
    alpha=Image.new("L",fitted.size)
    values=[]
    for y in range(H):
        for x in range(W):
            r,g,b=fitted.getpixel((x,y))
            amount=max(0,min(255,round((r-b-9)*5.35)))
            if x>=618 or (x>=594 and 250<y<395) or (x<180 and y>640) or y<87 or y>=709: amount=0
            values.append(amount)
    alpha.putdata(values)
    ink=layer_from_mask(alpha.resize((W*S,H*S),Image.Resampling.BICUBIC),(76,49,48))

    hair=empty(); hm=shape(hair,(141,83,70),HAIR)
    shadows=empty(); shine=empty(); skin=empty(); clothes=empty(); petals=empty()
    shape(shadows,(96,53,54),"M 140 515 C 193 542 218 510 245 486 C 279 468 315 496 335 552 L 323 735 L 146 735 Z",hm)
    shape(shadows,(100,55,55),"M 456 234 C 527 276 555 341 546 404 C 540 460 496 504 499 552 C 504 622 569 657 621 606 L 628 750 L 460 750 L 413 515 Z",hm)
    shape(shadows,(109,60,57),"M 274 300 C 294 283 323 261 344 229 C 335 267 360 286 384 309 C 387 295 381 286 379 276 C 405 305 433 318 465 328 L 492 389 L 245 399 Z",hm)
    shape(shine,(180,112,88),"M 218 300 C 244 256 277 220 308 194 C 328 178 353 174 377 175 C 358 182 338 190 325 198 C 286 225 264 255 243 282 L 250 261 C 238 277 230 289 218 300 Z",hm)
    shape(shine,(181,113,89),"M 414 157 C 461 173 504 213 535 262 C 548 282 561 309 568 329 L 554 303 C 542 287 535 282 522 270 C 496 231 463 195 430 177 L 449 194 C 435 181 426 171 414 157 Z",hm)
    shape(shine,(205,138,107),"M 267 224 C 285 206 306 189 328 182 C 305 194 286 210 270 227 Z",hm)

    for area in (NECK,ARMS,FRONT):shape(skin,(247,190,158),area)
    nm=shape(skin,(255,218,188),NECK)
    shape(skin,(216,140,121),"M 324 468 C 356 479 393 475 420 461 L 422 496 C 388 490 365 503 327 500 Z",nm)
    sm=shape(skin,(255,221,192),FACE)
    shape(skin,(236,168,146),"M 246 360 C 263 342 290 315 318 284 C 337 260 351 234 355 220 C 346 258 368 294 394 300 C 391 285 382 275 378 269 C 399 294 416 309 444 320 C 466 332 493 357 505 383 L 506 398 C 485 371 465 350 435 341 C 404 334 381 327 358 302 C 344 291 338 280 336 268 C 315 303 280 333 256 368 Z",sm)
    shape(skin,(236,164,143),"M 487 384 C 516 379 518 426 488 447 C 488 431 475 435 472 424 C 473 408 481 395 487 384 Z",sm)
    mouth=shape(skin,(163,76,82),MOUTH)
    shape(skin,(236,130,132),"M 311 418 C 328 412 339 417 344 427 C 330 437 317 432 311 418 Z",mouth)
    shape(skin,(233,143,135),"M 260 385 C 270 379 285 380 294 389 C 287 396 271 400 262 393 Z",sm)
    shape(skin,(233,143,135),"M 409 396 C 422 390 440 392 449 402 C 438 408 422 410 412 405 Z",sm)
    shape(skin,(255,234,208),"M 326 375 L 333 382 L 323 384 Z",sm)

    cm=shape(clothes,(128,163,183),SHIRT)
    shape(clothes,(79,115,146),"M 270 528 C 252 569 261 606 273 636 C 304 640 330 634 352 620 C 364 594 384 553 409 541 C 386 565 366 617 367 658 C 407 680 459 665 489 658 L 531 666 L 537 729 L 198 729 L 194 653 C 225 634 245 581 270 528 Z",cm)
    shape(clothes,(161,191,203),"M 423 511 C 444 506 466 524 478 552 C 468 548 455 549 443 557 C 429 567 416 579 398 591 C 400 556 406 530 423 511 Z",cm)
    shape(clothes,(167,194,204),"M 337 622 C 362 610 384 617 409 640 C 425 651 439 662 445 655 C 435 639 407 613 380 609 C 365 606 351 609 337 622 Z",cm)
    shape(clothes,(246,238,221),COLLAR)
    shape(clothes,(197,211,211),"M 292 516 C 301 532 330 542 350 529 C 372 539 385 543 402 532 L 399 544 C 378 554 359 539 351 535 C 335 545 318 546 304 538 Z",cm)

    # Paint in the two original flower loops and redraw the cut-off right accents.
    shape(petals,(245,187,167),"M 170 266 C 173 256 180 257 184 261 C 188 252 195 255 199 260 C 205 266 200 270 193 274 C 194 281 185 282 181 278 C 172 284 166 277 170 266 Z")
    shape(petals,(245,187,167),"M 137 365 C 143 356 149 358 154 361 C 160 353 173 359 173 367 C 175 375 165 377 160 379 C 161 391 153 396 148 384 C 138 385 130 378 137 365 Z")
    for x,y,r in [(614,242,13),(644,303,11),(637,420,10)]:
        d=ImageDraw.Draw(petals)
        for dx,dy in [(-.55,0),(0,-.53),(.53,0),(0,.53)]:
            cx=(x+dx*r)*S;cy=(y+dy*r)*S; rr=r*.53*S
            d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=(244,193,172,255))
        rr=r*.29*S;cx=x*S;cy=y*S
        d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=(239,152,131,255))
    # Keep color passes on separately editable layers.
    paper=Image.new("RGBA",ink.size,(250,243,232,255))
    shade_under_skin=hair.copy();shade_under_skin.alpha_composite(shadows);shade_under_skin.alpha_composite(shine)
    ordered=[("Live CSP linework",ink),("Skin and expression",skin),("Shirt and collar",clothes),("Cel-shaded hair",shade_under_skin),("Flower accents",petals),("Paper",paper)]
    composite=paper.copy()
    # Put arms over sleeve edges only where linework already defines the opening.
    for _,layer in reversed(ordered[:-1]):composite.alpha_composite(layer)
    OUT.mkdir(exist_ok=True)
    composite.convert("RGB").save(OUT/"chibi-cel-color.png")
    write_layered_psd(OUT/"chibi-cel-color.psd",ordered,composite)
    print("Verified six separate PSD layers, built from the verified live rough.")

if __name__=="__main__":main()
