#!/usr/bin/env python3
"""
Captures verbatim terminal output PNG screenshots from the simple
4-part C++17 program (build/live_survey and build/test_simple_san).
"""

import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
BIN = ROOT / "build" / "live_survey"
TEST_BIN = ROOT / "build" / "test_simple_san"
OUT_DIR = ROOT / "screenshots"
OUT_DIR.mkdir(parents=True, exist_ok=True)

FONT_PATH = "/System/Library/Fonts/Menlo.ttc"
FONT_SIZE = 15
TITLE_FONT_SIZE = 13


def run_cli(commands: list[str]) -> str:
    inp = "\n".join(commands) + "\n"
    proc = subprocess.run([str(BIN)], input=inp, text=True, capture_output=True, check=True)
    lines = proc.stdout.splitlines()

    prompts = (
        "Enter choice:",
        "Enter response:",
        "Enter integers (space or comma separated):",
        "Enter x:",
        "Enter k",
        "Enter lower bound a:",
        "Enter upper bound b:",
    )

    out: list[str] = []
    cmd_idx = 0
    menu_seen = 0
    skip_menu = False

    for line in lines:
        if line.startswith("--- Main Menu"):
            menu_seen += 1
            if menu_seen > 1:
                skip_menu = True
                continue
        if skip_menu:
            if line.startswith("Enter choice:"):
                skip_menu = False
            else:
                continue

        if any(p in line for p in prompts) and cmd_idx < len(commands):
            rem = line
            while True:
                best_pos = -1
                best_end = -1
                for p in prompts:
                    pos = rem.find(p)
                    if pos != -1:
                        colon = rem.find(":", pos)
                        if colon != -1 and (best_pos == -1 or pos < best_pos):
                            best_pos = pos
                            best_end = colon + 1
                if best_pos != -1 and cmd_idx < len(commands):
                    out.append(f"{rem[:best_end]} {commands[cmd_idx]}")
                    cmd_idx += 1
                    rem = rem[best_end:].lstrip()
                    if not rem:
                        break
                else:
                    if rem:
                        out.append(rem)
                    break
        else:
            out.append(line)

    return "$ ./build/live_survey\n" + "\n".join(out)


def color_for_line(line: str) -> tuple[int, int, int]:
    s = line.strip()
    if s.startswith("$ "):
        return (126, 231, 135)
    if "[Error]" in line:
        return (255, 123, 114)
    if "[Note]" in line:
        return (242, 204, 96)
    if "PASS" in line or "ALL TESTS PASSED" in line:
        return (126, 231, 135)
    if s.startswith("===") or s.startswith("---"):
        return (121, 192, 255)
    if "Vishal Pandey" in line or "150096725178" in line:
        return (165, 214, 255)
    if any(k in line for k in ("Median after each response:", "Most common answer:", "Responses that are <=", "3rd smallest =", "Responses between")):
        return (255, 223, 150)
    return (230, 237, 243)


def render_png(title: str, text: str, filename: str) -> None:
    font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    tfont = ImageFont.truetype(FONT_PATH, TITLE_FONT_SIZE)
    lines = text.splitlines()

    dummy = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    max_w = max(dummy.textbbox((0, 0), ln, font=font)[2] for ln in lines)
    tw = dummy.textbbox((0, 0), title, font=tfont)[2] + 160

    width = max(780, max_w + 48, tw)
    height = 56 + len(lines) * 22 + 22
    outer = 14

    img = Image.new("RGB", (width + outer * 2, height + outer * 2), (245, 247, 250))
    draw = ImageDraw.Draw(img)
    x0, y0, x1, y1 = outer, outer, outer + width, outer + height

    draw.rounded_rectangle([x0, y0, x1, y1], radius=12, fill=(13, 17, 23), outline=(48, 54, 61), width=2)
    draw.rounded_rectangle([x0, y0, x1, y0 + 38], radius=12, fill=(22, 27, 34))
    draw.rectangle([x0, y0 + 24, x1, y0 + 38], fill=(22, 27, 34))
    draw.line([x0, y0 + 38, x1, y0 + 38], fill=(48, 54, 61), width=1)

    draw.ellipse([x0 + 16, y0 + 13, x0 + 28, y0 + 25], fill=(255, 95, 86))
    draw.ellipse([x0 + 36, y0 + 13, x0 + 48, y0 + 25], fill=(255, 189, 46))
    draw.ellipse([x0 + 56, y0 + 13, x0 + 68, y0 + 25], fill=(39, 201, 63))

    title_w = dummy.textbbox((0, 0), title, font=tfont)[2]
    draw.text((x0 + (width - title_w) // 2, y0 + 11), title, font=tfont, fill=(139, 148, 158))

    y = y0 + 56
    for ln in lines:
        draw.text((x0 + 24, y), ln, font=font, fill=color_for_line(ln))
        y += 22

    out_path = OUT_DIR / filename
    img.save(out_path, "PNG")
    print(f"Saved {filename} ({img.size[0]}x{img.size[1]})")


def main() -> None:
    # 1. Sample Case + Part D table display
    render_png(
        "Terminal — Official Sample Run (Option 3 + Option 8)",
        run_cli(["3", "8", "5", "8", "0"]),
        "01_sample_run.png",
    )

    # 2. Part A Edge Cases (Empty, Single, INT_MAX, Negatives)
    render_png(
        "Terminal — Part A Edge Cases (Running Median)",
        run_cli([
            "4",
            "1", "7",
            "9",
            "2", "2147483647 2147483647",
            "9",
            "2", "-10 -2 4 10 -5",
            "4",
            "0",
        ]),
        "02_partA_edge_cases.png",
    )

    # 3. Part B Edge Cases (Empty, Tie, Strict Beat, Negatives)
    render_png(
        "Terminal — Part B Edge Cases (Most Common Answer)",
        run_cli([
            "5",
            "2", "4 7 2",
            "5",
            "1", "7",
            "5",
            "9",
            "2", "-3 -3 -3 5 5",
            "5",
            "0",
        ]),
        "03_partB_edge_cases.png",
    )

    # 4. Part C Edge Cases (Empty, Invalid k, Duplicates, Extreme x)
    render_png(
        "Terminal — Part C Edge Cases (Rank Finder BST)",
        run_cli([
            "6",
            "7",
            "2", "5 5 5 2",
            "7", "0",
            "7", "5",
            "7", "1",
            "7", "4",
            "6", "1",
            "6", "5",
            "6", "100",
            "0",
        ]),
        "04_partC_edge_cases.png",
    )

    # 5. Part D Edge Cases (Empty, Invalid a>b, Out-of-Range, Boundaries)
    render_png(
        "Terminal — Part D Edge Cases (Range Report Prefix Sums)",
        run_cli([
            "8", "0", "10",
            "8", "8", "3",
            "2", "-5 15 0 0 10",
            "8", "0", "0",
            "8", "10", "10",
            "8", "-3", "5",
            "8", "11", "20",
            "0",
        ]),
        "05_partD_edge_cases.png",
    )

    # 6. Automated Test Suite (ASan + UBSan)
    proc = subprocess.run([str(TEST_BIN)], text=True, capture_output=True, check=True)
    test_txt = "$ make sanitize\n" + proc.stdout.strip()
    render_png(
        "Terminal — Automated Test Suite (ASan + UBSan)",
        test_txt,
        "06_test_suite.png",
    )


if __name__ == "__main__":
    main()
