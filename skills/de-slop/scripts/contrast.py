#!/usr/bin/env python3
"""Tính tỉ lệ tương phản WCAG 2.x giữa màu chữ và một hay nhiều màu nền.

Dùng:  python contrast.py '<chữ>' '<nền>' ['<nền khác>' ...]
(Bọc mã màu bằng nháy đơn: trên shell dấu # bắt đầu một comment.)

Nhiều nền (ví dụ các điểm dừng của một gradient): in từng cặp và cặp tệ nhất.
Màu viết dạng #rgb, #rrggbb hoặc #rrggbbaa. Màu có alpha được trộn lên nền
(chữ trộn lên từng nền; nền trộn lên trắng).

Ngưỡng AA: chữ thường 4.5, chữ lớn và thành phần UI 3. AAA chữ thường: 7.
"""
import re
import sys


def parse(color):
    h = color.strip().lstrip("#")
    if not re.fullmatch(r"[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8}", h):
        raise ValueError(f"Màu không hợp lệ: {color!r}")
    if len(h) in (3, 4):
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
    return (r, g, b), a


def blend(fg, a, bg):
    return tuple(round(a * f + (1 - a) * b) for f, b in zip(fg, bg))


def lum(rgb):
    def ch(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def mark(ok):
    return "đạt" if ok else "trượt"


def main(argv):
    if len(argv) > 1 and argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if len(argv) < 3:
        print("Thiếu tham số: cần ít nhất một màu chữ và một màu nền.\n"
              "Trên shell, bọc mã màu bằng nháy đơn vì dấu # mở comment:\n"
              "  python contrast.py '#1a1a1a' '#faf7f0'", file=sys.stderr)
        return 2
    try:
        fg_rgb, fg_a = parse(argv[1])
        bgs = []
        for c in argv[2:]:
            rgb, a = parse(c)
            bgs.append((c, blend(rgb, a, (255, 255, 255))))
    except ValueError as e:
        print(e)
        return 1

    results = []
    for label, bg in bgs:
        fg = blend(fg_rgb, fg_a, bg)
        results.append((ratio(fg, bg), label))
        r = results[-1][0]
        print(f"{argv[1]} trên {label}: {r:.2f}:1 | "
              f"chữ thường AA {mark(r >= 4.5)} | chữ lớn/UI AA {mark(r >= 3)} | "
              f"AAA {mark(r >= 7)}")
    if len(results) > 1:
        r, label = min(results)
        print(f"Tệ nhất: {label} ({r:.2f}:1)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))