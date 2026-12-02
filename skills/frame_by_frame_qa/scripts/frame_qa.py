#!/usr/bin/env python3
"""Difference gate for frame-by-frame pose sequences.

Measures how much each pose differs from the previous one (mean absolute
pixel difference on a small grayscale copy). Flags:
- exact duplicates (identical file hash)
- near-duplicates: diff below floor_ratio x median diff (motion stalled,
  the pose will read as a repeated image on screen)
- jumps: diff above jump_ratio x median diff (step too big, motion leaps)

Usage:
  python3 frame_qa.py <folder> [--pattern '*.png'] [--floor 0.25]
                      [--jump 2.5] [--out report.json]

Prints a summary and writes a JSON report beside the poses or at --out.
Exit code is 0 on a completed measurement, 1 on bad input.
"""
import argparse, glob, hashlib, json, os, statistics, sys
from PIL import Image, ImageChops


def pose_diff(path_a, path_b, width=128):
    a = Image.open(path_a).convert("L")
    b = Image.open(path_b).convert("L")
    h = max(1, int(a.height * width / a.width))
    a = a.resize((width, h))
    b = b.resize((width, h))
    hist = ImageChops.difference(a, b).histogram()
    total = sum(hist)
    return sum(i * c for i, c in enumerate(hist)) / total  # 0..255


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--pattern", default="*.png")
    ap.add_argument("--floor", type=float, default=0.25)
    ap.add_argument("--jump", type=float, default=2.5)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    files = sorted(glob.glob(os.path.join(args.folder, args.pattern)))
    if len(files) < 2:
        print("need at least 2 pose files", file=sys.stderr)
        return 1

    hashes = {}
    exact_dup = []
    for f in files:
        h = hashlib.md5(open(f, "rb").read()).hexdigest()
        if h in hashes:
            exact_dup.append([os.path.basename(hashes[h]), os.path.basename(f)])
        hashes.setdefault(h, f)

    diffs = []
    for i in range(1, len(files)):
        d = pose_diff(files[i - 1], files[i])
        diffs.append({"from": os.path.basename(files[i - 1]),
                      "to": os.path.basename(files[i]), "diff": round(d, 3)})
    vals = [d["diff"] for d in diffs]
    med = statistics.median(vals) if vals else 0.0
    for d in diffs:
        d["flag"] = ("near_duplicate" if d["diff"] < args.floor * med else
                     "jump" if d["diff"] > args.jump * med else "ok")

    near = [d for d in diffs if d["flag"] == "near_duplicate"]
    jumps = [d for d in diffs if d["flag"] == "jump"]
    report = {"folder": args.folder, "poses": len(files),
              "median_diff": round(med, 3),
              "min_diff": round(min(vals), 3) if vals else 0,
              "max_diff": round(max(vals), 3) if vals else 0,
              "exact_duplicate_pairs": exact_dup,
              "near_duplicate_pairs": near, "jump_pairs": jumps,
              "pairs": diffs}
    out = args.out or os.path.join(args.folder, "frame-qa-report.json")
    json.dump(report, open(out, "w"), indent=1)
    print(f"poses={len(files)} median_diff={med:.2f} "
          f"min={min(vals):.2f} max={max(vals):.2f}")
    print(f"exact_duplicates={len(exact_dup)} "
          f"near_duplicates={len(near)} jumps={len(jumps)}")
    for d in near:
        print(f"  NEAR-DUP {d['from']} -> {d['to']}  diff={d['diff']}")
    for d in jumps:
        print(f"  JUMP     {d['from']} -> {d['to']}  diff={d['diff']}")
    print(f"report: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
