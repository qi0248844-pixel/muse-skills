#!/usr/bin/env python3
"""Smooth extracted line art: thin the stroke mask to a skeleton, trace each
stroke path, Chaikin-smooth the path, and redraw with a uniform round stroke.
Keeps every line where the source put it while removing pixel wobble and
JPEG jaggedness. Small filled details (pupils, dots) are kept as filled
shapes from the original mask.
"""
import argparse
import sys

import cv2
import numpy as np


def neighbours(y, x, image):
    return [image[y - 1, x], image[y - 1, x + 1], image[y, x + 1], image[y + 1, x + 1],
            image[y + 1, x], image[y + 1, x - 1], image[y, x - 1], image[y - 1, x - 1]]


def zhang_suen(img):
    img = img.copy()
    changed = True
    while changed:
        changed = False
        for step in (0, 1):
            P = np.pad(img, 1)
            P2 = P[:-2, 1:-1]; P3 = P[:-2, 2:]; P4 = P[1:-1, 2:]; P5 = P[2:, 2:]
            P6 = P[2:, 1:-1]; P7 = P[2:, :-2]; P8 = P[1:-1, :-2]; P9 = P[:-2, :-2]
            neighbours_sum = P2 + P3 + P4 + P5 + P6 + P7 + P8 + P9
            seq = [P2, P3, P4, P5, P6, P7, P8, P9, P2]
            transitions = np.zeros_like(img)
            for a, b in zip(seq[:-1], seq[1:]):
                transitions += ((a == 0) & (b == 1)).astype(np.uint8)
            if step == 0:
                cond = (P2 * P4 * P6 == 0) & (P4 * P6 * P8 == 0)
            else:
                cond = (P2 * P4 * P8 == 0) & (P2 * P6 * P8 == 0)
            remove = (img == 1) & (neighbours_sum >= 2) & (neighbours_sum <= 6) & (transitions == 1) & cond
            if remove.any():
                changed = True
                img[remove] = 0
    return img


def neighbour_count(skel):
    kernel = np.ones((3, 3), np.uint8)
    count = cv2.filter2D(skel, -1, kernel) - skel
    return count


def trace_paths(skel):
    count = neighbour_count(skel)
    special = ((count != 2) & (skel == 1))
    visited = np.zeros_like(skel, bool)
    paths = []
    ys, xs = np.where(skel == 1)
    skel_set = set(zip(ys.tolist(), xs.tolist()))
    special_set = set(zip(*np.where(special))) if special.any() else set()
    special_set = {(int(y), int(x)) for y, x in special_set}

    def neighbours_of(p):
        y, x = p
        return [(y + dy, x + dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1)
                if (dy or dx) and (y + dy, x + dx) in skel_set]

    def walk(start, first):
        path = [start, first]
        visited[start] = True
        visited[first] = True
        prev, cur = start, first
        while cur not in special_set:
            nxt = [q for q in neighbours_of(cur) if q != prev]
            if not nxt:
                break
            nxt = nxt[0]
            path.append(nxt)
            visited[nxt] = True
            prev, cur = cur, nxt
        return path

    for p in sorted(special_set):
        for q in neighbours_of(p):
            if not visited[q] or q in special_set:
                if q in special_set and visited[q] and len(neighbours_of(q)) <= 2:
                    continue
                path = walk(p, q)
                if len(path) >= 2:
                    paths.append((path, False))
    # remaining loops with no special points
    for p in sorted(skel_set):
        if not visited[p]:
            path = [p]
            visited[p] = True
            prev, cur = None, p
            while True:
                nxt = [q for q in neighbours_of(cur) if q != prev and not visited[q]]
                if not nxt:
                    break
                nxt = nxt[0]
                path.append(nxt)
                visited[nxt] = True
                prev, cur = cur, nxt
            if len(path) >= 3:
                paths.append((path, True))
    return paths


def chaikin(points, iterations=2, closed=False):
    pts = [np.array(p, float) for p in points]
    for _ in range(iterations):
        new = []
        if closed:
            seq = pts + [pts[0]]
        else:
            seq = pts
            new.append(seq[0])
        for a, b in zip(seq[:-1], seq[1:]):
            new.append(0.75 * a + 0.25 * b)
            new.append(0.25 * a + 0.75 * b)
        if not closed:
            new.append(seq[-1])
        pts = new
    return [(float(p[1]), float(p[0])) for p in pts]  # to (x, y)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input", help="line art PNG (black on white)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--thickness", type=int, default=3)
    ap.add_argument("--scale", type=int, default=2)
    args = ap.parse_args()

    im = cv2.imread(args.input, cv2.IMREAD_GRAYSCALE)
    if im is None:
        print("cannot read input", file=sys.stderr)
        return 1
    mask = (im < 128).astype(np.uint8)
    skel = zhang_suen(mask)
    paths = trace_paths(skel)
    print(f"skeleton paths: {len(paths)}")

    s = args.scale
    h, w = mask.shape
    canvas = np.full((h * s, w * s), 255, np.uint8)
    for path, closed in paths:
        if len(path) < 3:
            pts = [(x * s, y * s) for y, x in path]
        else:
            pts = [(x * s, y * s) for x, y in chaikin(path, 2, closed)]
        arr = np.array(pts, np.int32).reshape(-1, 1, 2)
        cv2.polylines(canvas, [arr], closed, 0, args.thickness * s // 2 + 1, cv2.LINE_AA)
        for x, y in pts[:: max(1, len(pts) // 60)]:
            cv2.circle(canvas, (int(x), int(y)), (args.thickness * s // 2 + 1) // 2, 0, -1, cv2.LINE_AA)
    # keep small filled details (pupils, dots) from the original mask
    n, labels, stats, _ = cv2.connectedComponentsWithStats(mask, 8)
    small = np.zeros_like(mask)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] <= 220:
            small[labels == i] = 1
    small_big = cv2.resize(small, (w * s, h * s), interpolation=cv2.INTER_NEAREST)
    canvas[small_big == 1] = 0
    cv2.imwrite(args.out, canvas)
    print(f"wrote {args.out} {canvas.shape}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
