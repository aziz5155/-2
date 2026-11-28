#!/usr/bin/env python3
"""NEXAI 2026 submission helper. Three separate steps. The input file is never modified.

  inspect <image> [--offset PX]
      Report pixel size, aspect ratio, color profile and file size, and write a preview JPG
      that shows the proposed 5:7 crop (the area that would be cut is darkened). Nothing is cropped.

  crop <image> <out.png> [--offset PX]
      Only after the preview has been looked at and approved: write a lossless 5:7 crop.
      --offset is the start of the crop, in pixels, along the axis being trimmed (default: centered).

  export <image> <out.jpg>
      Final file. Requires a 5:7 image. Converts to sRGB through its ICC profile, fits it to
      5906x8268 px (50x70 cm at 300 dpi) and writes a JPG, then re-opens it and checks format,
      sRGB, pixel size and the 5 MB minimum. It refuses to enlarge by more than 10%: upscaling is
      its own step, done with an AI upscaler and logged, between crop and export.

The 300 dpi value is print metadata only. Real quality comes from the pixels, so look at the
exported file at 100% zoom before approving it. File size is never padded: if a clean JPG at
quality 95-98 is under 5 MB, the export fails and the image needs more real detail.

  note <input> <output> "<what was done>"
      Record a step done in another tool (AI upscale, inpainting) with the hashes of both files.

Every step appends a line to processing_log.tsv next to this script.
"""
import argparse
import datetime
import hashlib
import io
import os
import sys

from PIL import Image, ImageCms, ImageDraw

TARGET_W, TARGET_H = 5906, 8268
MIN_BYTES = 5 * 1024 * 1024
MAX_UPSCALE = 1.10
RATIO_TOLERANCE = 0.003
HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "processing_log.tsv")
SRGB = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB"))

Image.MAX_IMAGE_PIXELS = None


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def log(step, inp, out, notes):
    new = not os.path.exists(LOG)
    with open(LOG, "a", encoding="utf-8") as f:
        if new:
            f.write("utc\tstep\tinput\tinput_sha256\toutput\toutput_sha256\tnotes\n")
        stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        f.write("\t".join([stamp, step, os.path.basename(inp), sha256(inp),
                           os.path.basename(out) if out else "", sha256(out) if out else "", notes]) + "\n")


def fail(msg):
    sys.exit(f"STOP: {msg}")


def check_output(inp, out):
    if os.path.realpath(inp) == os.path.realpath(out):
        fail("the output path is the input file; the original is never overwritten.")
    if os.path.exists(out):
        fail(f"{out} already exists. Choose a new name so earlier versions stay intact.")


def profile_name(im):
    icc = im.info.get("icc_profile")
    if not icc:
        return None
    try:
        return ImageCms.getProfileDescription(ImageCms.ImageCmsProfile(io.BytesIO(icc))).strip()
    except Exception:
        return "unreadable profile"


def crop_box(w, h, offset):
    if w * 7 > h * 5:
        cw, ch, axis = round(h * 5 / 7), h, "width"
        spare = w - cw
    else:
        cw, ch, axis = w, round(w * 7 / 5), "height"
        if ch > h:
            ch = h
        spare = h - ch
    off = spare // 2 if offset is None else offset
    if not 0 <= off <= spare:
        fail(f"--offset must be between 0 and {spare} for this image.")
    box = (off, 0, off + cw, ch) if axis == "width" else (0, off, cw, off + ch)
    return box, axis, spare, off


def describe(path, im):
    w, h = im.size
    print(f"File: {path}")
    print(f"  {w}x{h} px, ratio {w / h:.4f} (5:7 = {5 / 7:.4f}), mode {im.mode}, "
          f"format {im.format}, {os.path.getsize(path) / 1048576:.1f} MB")
    print(f"  ICC profile: {profile_name(im) or 'none (treated as sRGB)'}")


def cmd_inspect(a):
    im = Image.open(a.image)
    describe(a.image, im)
    w, h = im.size
    box, axis, spare, off = crop_box(w, h, a.offset)
    pct = 100 * spare / (w if axis == "width" else h)
    if spare == 0:
        print("  Already 5:7. No crop needed.")
    else:
        print(f"  A 5:7 crop trims {spare} px ({pct:.1f}%) of the {axis}: "
              f"{off} px from the {'left' if axis == 'width' else 'top'}, "
              f"{spare - off} px from the {'right' if axis == 'width' else 'bottom'}.")
    scale = TARGET_W / (box[2] - box[0])
    print(f"  Enlargement needed after the crop to reach {TARGET_W}x{TARGET_H}: x{scale:.2f}"
          + ("  -> use an AI upscaler before export" if scale > MAX_UPSCALE else ""))
    prev = im.convert("RGB")
    prev.thumbnail((1400, 1400))
    k = prev.size[0] / w
    shade = Image.new("RGB", prev.size, (0, 0, 0))
    mask = Image.new("L", prev.size, 150)
    pb = tuple(round(v * k) for v in box)
    ImageDraw.Draw(mask).rectangle(pb, fill=0)
    prev = Image.composite(shade, prev, mask)
    ImageDraw.Draw(prev).rectangle(pb, outline=(255, 210, 0), width=3)
    stem = os.path.splitext(a.preview or a.image)[0]
    out = (a.preview or stem + ".preview-5x7.jpg")
    if os.path.realpath(out) == os.path.realpath(a.image):
        fail("the preview path is the input file.")
    prev.save(out, quality=88)
    print(f"  Preview written: {out}  (yellow frame = what would be kept)")
    log("inspect", a.image, None, f"{w}x{h}; crop {axis} offset {off}/{spare}; preview {os.path.basename(out)}")


def cmd_crop(a):
    check_output(a.image, a.out)
    im = Image.open(a.image)
    w, h = im.size
    box, axis, spare, off = crop_box(w, h, a.offset)
    if spare == 0:
        fail("the image is already 5:7; export it directly.")
    icc = im.info.get("icc_profile")
    res = im.crop(box)
    kw = {"icc_profile": icc} if icc else {}
    res.save(a.out, format="PNG", **kw)
    print(f"Cropped {w}x{h} -> {res.size[0]}x{res.size[1]} ({axis} offset {off} of {spare}). Written: {a.out}")
    log("crop", a.image, a.out, f"{w}x{h} -> {res.size[0]}x{res.size[1]}; {axis} offset {off}/{spare}")


def cmd_export(a):
    check_output(a.image, a.out)
    if not a.out.lower().endswith((".jpg", ".jpeg")):
        fail("the export file name must end in .jpg")
    im = Image.open(a.image)
    describe(a.image, im)
    w, h = im.size
    if abs((w / h) / (5 / 7) - 1) > RATIO_TOLERANCE:
        fail(f"{w}x{h} is not 5:7. Run inspect, approve a crop, then crop first.")
    scale = TARGET_W / w
    if scale > MAX_UPSCALE:
        fail(f"this needs x{scale:.2f} enlargement. Upscale with an AI upscaler first (and log it), then export.")
    notes = []
    if im.mode not in ("RGB",):
        if "A" in im.mode:
            notes.append("alpha channel dropped")
        im = im.convert("RGB") if im.mode != "CMYK" else im
    src_name = profile_name(im)
    if src_name and "srgb" not in src_name.lower():
        src = ImageCms.ImageCmsProfile(io.BytesIO(im.info["icc_profile"]))
        im = ImageCms.profileToProfile(im, src, SRGB, renderingIntent=ImageCms.Intent.PERCEPTUAL, outputMode="RGB")
        notes.append(f"converted from '{src_name}' to sRGB (perceptual)")
    else:
        im = im.convert("RGB")
        notes.append("source already sRGB" if src_name else "no profile; treated as sRGB")
    if (w, h) != (TARGET_W, TARGET_H):
        im = im.resize((TARGET_W, TARGET_H), Image.LANCZOS)
        notes.append(f"Lanczos {'downscale' if scale < 1 else 'resize'} x{scale:.3f} from {w}x{h}")
    size = 0
    for q in (95, 98):
        im.save(a.out, format="JPEG", quality=q, subsampling=0, optimize=True,
                dpi=(300, 300), icc_profile=SRGB.tobytes())
        size = os.path.getsize(a.out)
        if size >= MIN_BYTES:
            break
    notes.append(f"JPEG quality {q}, 4:4:4")
    chk = Image.open(a.out)
    ok = {
        "format JPEG": chk.format == "JPEG",
        f"{TARGET_W}x{TARGET_H} px": chk.size == (TARGET_W, TARGET_H),
        "sRGB profile embedded": "srgb" in (profile_name(chk) or "").lower(),
        "RGB mode": chk.mode == "RGB",
        "at least 5 MB": size >= MIN_BYTES,
    }
    print(f"Written: {a.out}  {size / 1048576:.1f} MB")
    for k, v in ok.items():
        print(f"  [{'OK' if v else 'FAIL'}] {k}")
    print("  300 dpi is metadata only. Open the file at 100% zoom and check faces, hands, joints and edges before approving.")
    log("export", a.image, a.out, "; ".join(notes) + f"; {size} bytes; checks {'passed' if all(ok.values()) else 'FAILED'}")
    if not all(ok.values()):
        if not ok["at least 5 MB"]:
            print("  Under 5 MB at quality 98: the image lacks real detail. Revisit the upscale; the file is not padded.")
        sys.exit(1)


def cmd_note(a):
    for f in (a.image, a.out):
        if not os.path.exists(f):
            fail(f"{f} not found.")
    log("note", a.image, a.out, a.text)
    print(f"Logged: {os.path.basename(a.image)} -> {os.path.basename(a.out)}: {a.text}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("inspect"); s.add_argument("image"); s.add_argument("--offset", type=int); s.add_argument("--preview")
    s.set_defaults(fn=cmd_inspect)
    s = sub.add_parser("crop"); s.add_argument("image"); s.add_argument("out"); s.add_argument("--offset", type=int)
    s.set_defaults(fn=cmd_crop)
    s = sub.add_parser("export"); s.add_argument("image"); s.add_argument("out")
    s.set_defaults(fn=cmd_export)
    s = sub.add_parser("note"); s.add_argument("image"); s.add_argument("out"); s.add_argument("text")
    s.set_defaults(fn=cmd_note)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
