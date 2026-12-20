#!/usr/bin/env python3
"""Dò dấu hiệu AI slop máy móc trong mã giao diện. Chỉ in kết quả, không sửa file.

Dùng:  python scan.py <file|thư mục> [...] [--top N]

Mỗi dấu hiệu có mã (COL-01, TYP-01, ...). Tra mã đó trong references/tells.md.
Scan chỉ bắt thứ nhìn ra bằng regex. Hero, nhịp section, giọng copy vẫn phải đọc bằng mắt.
"""
import argparse
import os
import re
import sys
from collections import OrderedDict

EXTS = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".js", ".jsx",
        ".ts", ".tsx", ".vue", ".svelte", ".astro"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", ".nuxt",
             ".svelte-kit", "vendor", "coverage", "__pycache__", ".venv", "out"}
MAX_BYTES = 1_000_000
MAX_LINE = 2000
COMMENT_STARTS = ("//", "/*", "*", "<!--")

I = re.IGNORECASE


def R(rid, name, pats, min_count=1, mode="lines", flags=I, once=False):
    return {"id": rid, "name": name, "mode": mode, "min": min_count, "once": once,
            "rx": [re.compile(p, flags) for p in pats]}


RULES = [
    R("COL-01", "Gradient tím",
      [r"(?:from|via|to)-(?:indigo|violet|purple|fuchsia)-\d{3}",
       r"#(?:6366f1|8b5cf6|a855f7|7c3aed|9333ea|667eea|764ba2|4f46e5)\b",
       r"gradient\([^)]*\b(?:purple|violet|indigo)\b"]),
    R("COL-02", "Chữ gradient", [r"bg-clip-text", r"background-clip:\s*text"]),
    R("COL-03", "Nền gradient và glow (blob mờ)",
      [r"blur-(?:2xl|3xl)\b", r"blur-\[(?:[4-9]\d|\d{3,})px\]",
       r"blur\((?:[4-9]\d|\d{3,})px\)"]),
    R("COL-04", "Dark mode ba màu (gợi ý)",
      [r"\b(?:bg|from|via|to)-(?:slate|zinc|neutral|gray|stone)-950\b"], 3),
    R("COL-05", "Bảng semantic mặc định (gợi ý)",
      [r"bg-(?:blue|green|yellow|amber|red|emerald)-50\b[^\n]*"
       r"text-(?:blue|green|yellow|amber|red|emerald)-[67]00\b"], 3),

    R("TYP-01", "Inter toàn trang",
      [r"font[^\n]{0,80}\bInter\b", r"family=Inter\b",
       r"@fontsource(?:-variable)?/inter\b"]),
    R("TYP-04", "Chữ toàn đậm",
      [r"\bfont-(?:black|extrabold)\b", r"font-weight:\s*(?:800|900)\b"], 5),
    R("TYP-05", "Font mốt thay Inter",
      [r"(?:font|family)[^\n]{0,80}\b(?:Poppins|Montserrat|Space Grotesk|DM Sans|"
       r"Plus Jakarta Sans|Outfit|Sora|Manrope|Playfair Display|"
       r"Instrument Serif|Fraunces)\b",
       r"family=(?:Poppins|Montserrat|Space\+Grotesk|DM\+Sans|"
       r"Plus\+Jakarta\+Sans|Outfit|Sora|Manrope|Playfair\+Display|"
       r"Instrument\+Serif|Fraunces)\b"]),

    R("LAY-01", "Hero căn giữa (gợi ý)", [r"<h1[^>]*\btext-center\b"]),
    R("LAY-02", "Lưới ba cột đều (gợi ý)",
      [r"\bgrid-cols-3\b", r"repeat\(\s*3\s*,\s*1fr\s*\)"]),
    R("LAY-08", "Bảng giá có bậc giữa nổi bật",
      [r"most popular|phổ biến nhất|được chọn nhiều nhất|best value"]),
    R("LAY-09", "Hàng chỉ số khoe",
      [r"\b\d{1,3}(?:[.,]\d)?\s?[km]\+", r"99\.9\s?%", r"\b24\s?/\s?7\b"], 2),

    R("CMP-01", "Icon trong chip pastel (gợi ý)",
      [r"(?=[^\n]*\brounded-(?:full|lg|xl|2xl)\b)"
       r"(?=[^\n]*\bbg-[a-z]+-(?:50|100|500/10|500/20)\b)"
       r"(?=[^\n]*\b(?:w|h|size)-(?:8|9|10|11|12)\b)"], 3, once=True),
    R("CMP-02", "Emoji làm icon",
      [r"[\U0001F300-\U0001FAFF\u2728\u2B50\u26A1\u2705\u274C]"], flags=0),
    R("CMP-03", "Kính mờ", [r"backdrop-blur", r"backdrop-filter:\s*blur"]),
    R("CMP-04", "Glow màu quanh nút hoặc card",
      [r"\bshadow-(?:indigo|violet|purple|fuchsia|blue|pink|rose|cyan|emerald|sky)"
       r"-\d{3}(?:/\d+)?\b"]),
    R("CMP-06", "Một bán kính, một bóng cho mọi thứ (gợi ý)",
      [r"\brounded-(?:2xl|3xl)\b", r"\bshadow-(?:lg|xl|2xl)\b"], 8),
    R("CMP-07", "Bỏ focus ring (kiểm tra có kiểu thay thế)",
      [r"(?<!focus:)(?<!focus-visible:)\boutline-none\b(?![^\n]*focus)",
       r"outline:\s*(?:none|0)\b"]),

    R("MOT-01", "Bóng và transition cho mọi thứ",
      [r"\btransition-all\b", r"transition:\s*all\b",
       r"\bhover:shadow-(?:lg|xl|2xl)\b"], 4),
    R("MOT-02", "Animation vào trang đồng loạt",
      [r"fade-?in-?up|fade-?up|animate-fade", r"\bdata-aos\b", r"whileInView"], 2),
    R("MOT-03", "Mọi chạm đều búng",
      [r"\bactive:scale-9\d\b", r"\bhover:-translate-y-\d\b",
       r"\bhover:scale-1\d\d\b"], 3),
    R("MOT-04", "Chuyển động tự chạy",
      [r"\banimate-(?:pulse|bounce|ping|float)\b",
       r"animation:[^;\n]*\binfinite\b"], 2),

    R("IMG-02", "Ảnh stock hoặc placeholder từ xa",
      [r"images\.unsplash\.com|source\.unsplash\.com|pexels\.com|picsum\.photos|"
       r"pravatar\.cc|randomuser\.me|placehold\.co|placekitten|via\.placeholder"]),

    R("COP-01", "Giọng quảng cáo",
      [r"revolutioni[sz]e|supercharge|seamless(?:ly)?|unlock the power|"
       r"elevate your|cutting[- ]edge|game[- ]chang|effortless(?:ly)?|"
       r"in today'?s (?:fast[- ]paced|digital)",
       r"giải pháp toàn diện|nâng tầm|kiến tạo|đột phá|vượt trội|đồng hành cùng|"
       r"chuyển đổi số|kỷ nguyên số|bứt phá|không giới hạn|tiên phong"]),
    R("COP-02", "CTA chung chung",
      [r">\s*(?:learn more|get started(?: for free)?|explore|read more|sign up|"
       r"xem thêm|tìm hiểu thêm|bắt đầu ngay(?: bây giờ)?|khám phá(?: ngay)?|"
       r"đăng ký ngay)\s*(?:→|&rarr;|->)?\s*<"]),
    R("COP-03", "Nội dung placeholder",
      [r"lorem ipsum", r"\bjohn doe\b|\bjane doe\b",
       r"feature (?:one|two|three|1|2|3)\b",
       r"your (?:company|name|logo) here", r"\bacme(?: inc| corp)?\b"]),
    R("COP-04", "Bằng chứng xã hội (kiểm tra có thật)",
      [r"testimonial", r"trusted by|loved by|được tin dùng|được tin tưởng",
       r"★{4,}|⭐{3,}"]),
    R("COP-05", "Kiểu câu \"không phải X, mà là Y\"",
      [r"không\s+(?:chỉ\s+)?(?:là|phải)\s+[^.\n<>]{2,60}?(?:[,;—–]|\s-\s|\.\s)\s*"
       r"(?:mà\s+)?(?:còn\s+)?là\b",
       r"(?:it'?s|it is|this is|we'?re|we are)\s+not\s+(?:just\s+)?(?:a|an|about)\s+"
       r"[^.\n<>]{2,60}?[.,—–-]\s*(?:it'?s|it is|this is|we'?re|we are)\b"]),
    R("COP-08", "Dấu gạch dài trong copy", [r"—"], 6, flags=0),
    R("COP-09", "Lỗi hoặc trạng thái trống bằng giọng đáng yêu",
      [r"\boops\b|\bối\b|uh[- ]oh|something went wrong|có gì đó không ổn|"
       r"nothing (?:here )?yet|chưa có gì ở đây"]),

    R("GEN2-01", "Kem và đất nung",
      [r"#(?:f4f1ea|faf7f2|f5f1e8|faf8f5|fbf7f0|f7f3ec|faf9f6|f5f0e8|fdf8f0|"
       r"d97757|c96442|cc785c|e07a5f|c2623e|c4623f|b5543a)\b",
       r"\bbg-(?:stone|amber|orange)-(?:50|100)\b"], 2),
    R("GEN2-02", "Đen pha sắc",
      [r"#(?:0b0b0b|0a0a0a|111111|111)\b", r"\bbg-(?:neutral|zinc)-950\b"], 2),
    R("GEN2-03", "Nhãn HOA tracking rộng",
      [r"\buppercase\b[^\n]*\btracking-(?:wider|widest|\[0?\.\d+em\])",
       r"\btracking-(?:wider|widest|\[0?\.\d+em\])\b[^\n]*\buppercase\b",
       r"text-transform:\s*uppercase[^\n}]*letter-spacing:\s*0?\.\d+em",
       r"letter-spacing:\s*0?\.\d+em[^\n}]*text-transform:\s*uppercase"], 3),
    R("GEN2-04", "Đánh số 01 / 02 / 03",
      [r">\s*0[1-9]\s*<", r"\b0[1-9]\s*/\s*0[1-9]\b", r">\s*0[1-9]\s*[.—–]"], 3),
    R("GEN2-06", "Chrome nhỏ lặp lại (→, ·, mono nhãn)",
      [r"(?:→|&rarr;)\s*<", r"\S\s·\s\S",
       r"\bfont-mono\b[^\n]*\btext-(?:xs|\[1[0-2]px\])\b"], 4),

    R("VIE-02", "Line-height thấp, dễ cắt dấu (gợi ý)",
      [r"\bleading-none\b", r"\bleading-\[(?:0?\.\d+|1(?:\.0\d*|\.1)?)\]",
       r"line-height:\s*(?:0?\.\d+|1|1\.0\d*|1\.1)\s*[;}]"]),
    R("VIE-03", "Tracking âm (gợi ý)",
      [r"\btracking-tighter\b", r"letter-spacing:\s*-\s*\d*\.?\d+(?:em|px|rem)"]),
    R("VIE-05", "Xưng hô lẫn lộn trong một file", [
        r"quý khách", r"\bbạn\b", r"anh\s*/?\s*chị"], 1, mode="distinct"),
]
DISTINCT_NEED = 2


def iter_files(paths):
    for p in paths:
        if not os.path.exists(p):
            print(f"Không tìm thấy: {p}", file=sys.stderr)
            continue
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for f in sorted(files):
                if os.path.splitext(f)[1].lower() in EXTS and ".min." not in f:
                    yield os.path.join(root, f)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--top", type=int, default=4, help="số ví dụ in cho mỗi mã")
    args = ap.parse_args()

    hits = OrderedDict((r["id"], []) for r in RULES)
    scanned = 0
    for path in iter_files(args.paths):
        try:
            if os.path.getsize(path) > MAX_BYTES:
                continue
            with open(path, encoding="utf-8", errors="ignore") as fh:
                lines = fh.read().splitlines()
        except OSError:
            continue
        scanned += 1
        text = "\n".join(lines)
        for rule in RULES:
            if rule["mode"] == "distinct":
                found = [rx.pattern for rx in rule["rx"] if rx.search(text)]
                if len(found) >= DISTINCT_NEED:
                    hits[rule["id"]].append((path, 1, f"{len(found)} cách xưng hô khác nhau", 1))
                continue
            for n, line in enumerate(lines, 1):
                s = line.strip()
                if not s or len(line) > MAX_LINE or s.startswith(COMMENT_STARTS):
                    continue
                if rule["once"]:
                    w = 1 if any(rx.search(line) for rx in rule["rx"]) else 0
                else:
                    w = sum(len(rx.findall(line)) for rx in rule["rx"])
                if w:
                    hits[rule["id"]].append((path, n, s, w))

    shown = 0
    for rule in RULES:
        found = hits[rule["id"]]
        total = sum(h[3] for h in found)
        if total < rule["min"]:
            continue
        shown += 1
        print(f"[{rule['id']}] {rule['name']}: {total} chỗ")
        for path, n, snippet, _ in found[: args.top]:
            snippet = snippet if len(snippet) <= 110 else snippet[:107] + "..."
            print(f"    {path}:{n}: {snippet}")
        if len(found) > args.top:
            print(f"    ... và {len(found) - args.top} dòng nữa")
    print()
    if shown:
        print(f"{shown} mã có dấu hiệu, trong {scanned} file. Tra mã trong references/tells.md.")
    else:
        print(f"Không thấy dấu hiệu máy móc nào trong {scanned} file.")
    print("Scan chỉ bắt thứ nhìn ra bằng regex. Hero, nhịp section, giọng copy: đọc bằng mắt.")


if __name__ == "__main__":
    main()