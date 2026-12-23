#!/usr/bin/env python3
"""
Builds a single, polished, print-ready PDF case study report using
HTML + CSS rendered via headless Google Chrome.

Includes:
  - Full cover page (Vishal Pandey | Roll No: 150096725178)
  - Problem statement & 4-member code split
  - ALL 7 mandatory screenshots embedded at full crispness
  - Complete Complexity Analysis & Justification Report
  - Dedicated Teacher Presentation & Viva Explanation Guide
    (how to explain every single part + traces + Q&A + 5-min script)
"""

import base64
import html
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "screenshots"
OUT_PDF = ROOT / "Live_Survey_Statistics_Engine_Report.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def img_data_uri(filename: str) -> str:
    path = SHOTS / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing screenshot: {path}")
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def code_snippet(rel_path: str, start_line: int, end_line: int) -> str:
    lines = (ROOT / rel_path).read_text().splitlines()
    excerpt = "\n".join(lines[start_line - 1 : end_line])
    return html.escape(excerpt)


def build_html() -> str:
    img01 = img_data_uri("01_sample_run.png")
    img02 = img_data_uri("02_partA_edge_cases.png")
    img03 = img_data_uri("03_partB_edge_cases.png")
    img04 = img_data_uri("04_partC_edge_cases.png")
    img05 = img_data_uri("05_partD_edge_cases.png")
    img06 = img_data_uri("06_test_suite.png")
    img07 = img_data_uri("07_system_architecture.png")

    snip_a = code_snippet("src/partA_median.h", 86, 114)
    # Trim boilerplate constructor/destructor lines from Part B snippet for cleaner presentation
    snip_b_lines = (ROOT / "src/partB_mode.h").read_text().splitlines()
    snip_b = html.escape("\n".join(snip_b_lines[26:32] + [""] + snip_b_lines[46:74]))
    snip_c = code_snippet("src/partC_rank.h", 40, 104)
    snip_d = code_snippet("src/partD_range.h", 41, 68)
    snip_main = code_snippet("src/main.cpp", 52, 62)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>PulsePoll — Live Survey Statistics Engine Report</title>
<style>
  @page {{
    size: A4;
    margin: 14mm 13mm 15mm 13mm;
    @top-right {{
      content: "PulsePoll — Live Survey Statistics Engine  |  Vishal Pandey (150096725178)";
      font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif;
      font-size: 7.5pt;
      color: #64748b;
    }}
    @bottom-left {{
      content: "Group Case Study No. 2  •  Modules I, III, IV";
      font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif;
      font-size: 7.5pt;
      color: #64748b;
    }}
    @bottom-right {{
      content: "Page " counter(page) " of " counter(pages);
      font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif;
      font-size: 7.5pt;
      color: #64748b;
    }}
  }}
  @page :first {{
    margin: 0;
    @top-right {{ content: none; }}
    @bottom-left {{ content: none; }}
    @bottom-right {{ content: none; }}
  }}

  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif;
    color: #1e293b;
    font-size: 9.0pt;
    line-height: 1.40;
  }}

  /* ---------- Cover Page ---------- */
  .cover {{
    width: 210mm;
    height: 297mm;
    background: linear-gradient(155deg, #0f172a 0%, #1e3a8a 62%, #1d4ed8 100%);
    color: #ffffff;
    padding: 28mm 22mm 22mm 22mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    page-break-after: always;
  }}
  .cover-tag {{
    display: inline-block;
    background: rgba(147, 197, 253, 0.18);
    border: 1px solid rgba(147, 197, 253, 0.45);
    color: #bfdbfe;
    font-size: 8.8pt;
    font-weight: 700;
    letter-spacing: 1.4px;
    padding: 6px 14px;
    border-radius: 999px;
    text-transform: uppercase;
  }}
  .cover h1 {{
    font-size: 36pt;
    line-height: 1.1;
    margin: 22px 0 10px 0;
    font-weight: 800;
    letter-spacing: -0.5px;
    border: none;
    color: #ffffff;
    padding: 0;
  }}
  .cover-sub {{
    font-size: 14pt;
    color: #dbeafe;
    font-weight: 400;
    margin: 0 0 16px 0;
    line-height: 1.45;
  }}
  .cover-pills {{
    margin-top: 14px;
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
  }}
  .pill {{
    background: rgba(255, 255, 255, 0.12);
    border: 1px solid rgba(255, 255, 255, 0.25);
    color: #f8fafc;
    font-size: 8.6pt;
    padding: 5px 12px;
    border-radius: 6px;
    font-weight: 600;
  }}
  .cover-card {{
    background: #ffffff;
    color: #0f172a;
    border-radius: 12px;
    padding: 18px 22px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.22);
  }}
  .cover-card table {{
    width: 100%;
    border-collapse: collapse;
    margin: 0;
  }}
  .cover-card td {{
    padding: 7px 6px;
    border-bottom: 1px solid #e2e8f0;
    font-size: 9.8pt;
  }}
  .cover-card tr:last-child td {{ border-bottom: none; }}
  .cover-card td.k {{
    width: 34%;
    font-weight: 700;
    color: #1e3a8a;
  }}
  .cover-foot {{
    font-size: 8.5pt;
    color: #bfdbfe;
    text-align: center;
    margin-top: 10px;
  }}

  /* ---------- Typography & Sections ---------- */
  h1 {{
    font-size: 15.5pt;
    color: #1d4ed8;
    margin: 14px 0 8px 0;
    padding-bottom: 4px;
    border-bottom: 2.2px solid #2563eb;
    page-break-after: avoid;
  }}
  h2 {{
    font-size: 11.4pt;
    color: #0f172a;
    margin: 12px 0 5px 0;
    page-break-after: avoid;
  }}
  h3 {{
    font-size: 9.8pt;
    color: #1e3a8a;
    margin: 8px 0 3px 0;
    page-break-after: avoid;
  }}
  p {{ margin: 0 0 6px 0; }}
  ul, ol {{ margin: 3px 0 7px 18px; padding: 0; }}
  li {{ margin-bottom: 3px; }}
  code {{
    font-family: "Menlo", "SF Mono", Consolas, monospace;
    background: #f1f5f9;
    color: #0f172a;
    padding: 1px 4px;
    border-radius: 3px;
    font-size: 8.5pt;
  }}

  /* ---------- Tables ---------- */
  table.data {{
    width: 100%;
    border-collapse: collapse;
    margin: 5px 0 8px 0;
    font-size: 8.1pt;
    break-inside: avoid;
  }}
  table.data th {{
    background: #1e3a8a;
    color: #ffffff;
    text-align: left;
    padding: 4.5px 7px;
    font-weight: 700;
    border: 1px solid #1e3a8a;
  }}
  table.data td {{
    padding: 4px 7px;
    border: 1px solid #cbd5e1;
    vertical-align: top;
  }}
  table.data tr:nth-child(even) td {{ background: #f8fafc; }}
  .pass {{
    color: #047857;
    font-weight: 800;
    text-align: center;
  }}
  .mono {{ font-family: "Menlo", monospace; font-size: 8.2pt; }}

  /* ---------- Cards / Callouts ---------- */
  .callout {{
    background: #eff6ff;
    border-left: 4px solid #2563eb;
    padding: 8px 12px;
    border-radius: 0 6px 6px 0;
    margin: 7px 0 10px 0;
    break-inside: avoid;
    font-size: 9pt;
  }}
  .callout.green {{ background: #f0fdf4; border-left-color: #059669; }}
  .callout.amber {{ background: #fffbeb; border-left-color: #d97706; }}
  .callout.purple {{ background: #f5f3ff; border-left-color: #7c3aed; }}
  .callout strong.ctitle {{
    display: block;
    color: #0f172a;
    margin-bottom: 2px;
    font-size: 9.3pt;
  }}

  .member-box {{
    border: 1px solid #cbd5e1;
    border-top: 3.5px solid #2563eb;
    border-radius: 6px;
    padding: 7px 10px;
    margin: 6px 0 8px 0;
    background: #ffffff;
    break-inside: avoid;
  }}
  .member-box.b {{ border-top-color: #7c3aed; }}
  .member-box.c {{ border-top-color: #059669; }}
  .member-box.d {{ border-top-color: #d97706; }}
  .member-box.int {{ border-top-color: #0f172a; }}
  .say-box {{
    background: #f8fafc;
    border: 1px dashed #94a3b8;
    border-radius: 5px;
    padding: 6px 9px;
    margin: 5px 0;
    font-style: italic;
    font-size: 8.8pt;
    color: #334155;
  }}

  pre.code {{
    background: #0f172a;
    color: #e2e8f0;
    font-family: "Menlo", "SF Mono", Consolas, monospace;
    font-size: 6.5pt;
    line-height: 1.26;
    padding: 6px 9px;
    border-radius: 5px;
    overflow: hidden;
    white-space: pre-wrap;
    margin: 4px 0 5px 0;
    break-inside: avoid;
  }}

  /* ---------- Figures & Screenshots ---------- */
  .fig {{
    text-align: center;
    margin: 6px 0 10px 0;
    break-inside: avoid;
  }}
  .fig img {{
    max-width: 100%;
    border-radius: 6px;
  }}
  .fig img.term-std {{ max-height: 175mm; width: auto; max-width: 94%; }}
  .fig img.term-tall {{ max-height: 222mm; width: auto; max-width: 92%; }}
  .fig img.term-wide {{ width: 92%; height: auto; }}
  .cap {{
    font-size: 8.2pt;
    color: #64748b;
    font-style: italic;
    margin-top: 3px;
  }}

  .pb {{ page-break-before: always; }}
</style>
</head>
<body>

<!-- ==================== COVER PAGE ==================== -->
<div class="cover">
  <div>
    <span class="cover-tag">Data Structures &amp; Algorithms &bull; Group Case Study No. 2</span>
    <h1>PulsePoll:<br>Live Survey Statistics Engine</h1>
    <p class="cover-sub">
      Simple, presentation-ready C++17 implementation divided into four team parts —
      complete report with complexity analysis, real-world justification,
      all mandatory screenshots, and a step-by-step teacher explanation guide.
    </p>
    <div class="cover-pills">
      <span class="pill">Part A: Two Heaps (Median)</span>
      <span class="pill">Part B: Hash Table (Mode)</span>
      <span class="pill">Part C: BST + leftSize (Rank)</span>
      <span class="pill">Part D: Prefix Sums (Range)</span>
    </div>
  </div>

  <div>
    <div class="cover-card">
      <table>
        <tr><td class="k">Student Name</td><td><strong>Vishal Pandey</strong></td></tr>
        <tr><td class="k">Roll Number</td><td><strong>150096725178</strong></td></tr>
        <tr><td class="k">Case Study Title</td><td>Group Case Study No. 2 — Live Survey Statistics Engine</td></tr>
        <tr><td class="k">Modules Covered</td><td>Modules I, III, IV</td></tr>
        <tr><td class="k">Code Organization</td><td>4 separate headers (<code>partA–partD</code>) + <code>src/main.cpp</code></td></tr>
        <tr><td class="k">Language &amp; Build</td><td>C++17 (<code>-Wall -Wextra -Wpedantic</code> — 0 errors, 0 warnings)</td></tr>
        <tr><td class="k">Verification</td><td>ALL TESTS PASSED (ASan + UBSan clean, 7 screenshots included)</td></tr>
        <tr><td class="k">Submission Date</td><td>December 22, 2026</td></tr>
      </table>
    </div>
    <p class="cover-foot">All four core data structures are built manually from scratch (no STL priority_queue, unordered_map, map, set, or std::sort).</p>
  </div>
</div>

<!-- ==================== SECTION 1: OVERVIEW & ARCHITECTURE ==================== -->
<h1>1. Problem Statement &amp; 4-Member Code Structure</h1>
<p>
  <strong>PulsePoll</strong> runs live polls in lecture halls — for example, <em>“How many hours did you sleep last night?”</em>
  Hundreds of numeric answers arrive one by one. After every answer, the projector screen must show:
</p>
<ul>
  <li><strong>Median</strong> — the middle value (robust against outliers)</li>
  <li><strong>Most Common Answer (Mode)</strong> — the answer given the most times</li>
  <li><strong>Rank Information</strong> — how many responses are <code>&le; x</code> and what is the <code>k-th smallest</code></li>
  <li><strong>Range Report</strong> — how many students answered between <code>a</code> and <code>b</code> (inclusive, domain <code>0..10</code>)</li>
</ul>
<p>
  <strong>Why naive sorting fails:</strong> Re-sorting the entire list on every arrival takes <strong>O(n&sup2; log n)</strong> total time,
  which slows down as responses stream in. Splitting the task into four dedicated data structures lets every update run fast without re-sorting.
</p>

<table class="data">
  <tr>
    <th>Member</th><th>Source File</th><th>Data Structure</th><th>Lines</th><th>Time Complexity</th>
  </tr>
  <tr>
    <td><strong>Member 1 (Part A)</strong></td>
    <td class="mono">src/partA_median.h</td>
    <td>Two Heaps (<code>MaxHeap</code> + <code>MinHeap</code>)</td>
    <td>126</td>
    <td>Add O(log n) &bull; Median O(1)</td>
  </tr>
  <tr>
    <td><strong>Member 2 (Part B)</strong></td>
    <td class="mono">src/partB_mode.h</td>
    <td>Hash Table (101 prime buckets, chaining)</td>
    <td>97</td>
    <td>Update O(1) avg &bull; Mode O(1)</td>
  </tr>
  <tr>
    <td><strong>Member 3 (Part C)</strong></td>
    <td class="mono">src/partC_rank.h</td>
    <td>Augmented BST (<code>leftSize</code>, equal go right)</td>
    <td>128</td>
    <td>Insert / Rank / k-th O(h)</td>
  </tr>
  <tr>
    <td><strong>Member 4 (Part D)</strong></td>
    <td class="mono">src/partD_range.h</td>
    <td><code>count[0..10]</code> + lazy <code>prefix[0..10]</code></td>
    <td>98</td>
    <td>Add O(1) &bull; Range [a,b] O(1)</td>
  </tr>
  <tr>
    <td><strong>Whole Team</strong></td>
    <td class="mono">src/main.cpp</td>
    <td>Menu-Driven CLI (Options 0–9)</td>
    <td>257</td>
    <td>Runs all 4 parts on same stream</td>
  </tr>
</table>

<div class="fig">
  <img class="term-wide" src="{img07}" alt="4-Member Code Structure Diagram">
  <div class="cap">Figure 1 (07_system_architecture.png): Simple 4-member code structure — one file per teammate joined in src/main.cpp.</div>
</div>

<div class="callout green">
  <strong class="ctitle">Quick Table of Contents (Single Complete PDF)</strong>
  <strong>Sec 1:</strong> Problem Statement &amp; 4-Part Structure &nbsp;&bull;&nbsp;
  <strong>Sec 2:</strong> Complexity Analysis vs. Brute-Force &nbsp;&bull;&nbsp;
  <strong>Sec 3:</strong> Justification Report (Real-World Platforms) &nbsp;&bull;&nbsp;
  <strong>Sec 4:</strong> <strong>How to Explain This Code in Front of Your Teacher</strong> (line-by-line guide, sample trace, 5-min script &amp; viva Q&amp;A) &nbsp;&bull;&nbsp;
  <strong>Sec 5:</strong> Test Runs &amp; All Mandatory Screenshots (<code>01</code>–<code>06</code>) &nbsp;&bull;&nbsp;
  <strong>Sec 6:</strong> Team Sheet &amp; Verification Summary.
</div>

<!-- ==================== SECTION 2: COMPLEXITY ==================== -->
<div class="pb"></div>
<h1>2. Complexity Analysis (Our Code vs. Brute-Force)</h1>
<p>
  Let <code>n</code> = total responses received, <code>u</code> = distinct answers,
  <code>h</code> = BST height (<code>O(log n)</code> average, <code>O(n)</code> worst-case if skewed),
  <code>B = 101</code> hash buckets, and <code>K = 11</code> valid survey values (<code>0..10</code>).
</p>

<table class="data">
  <tr>
    <th>Part</th><th>Operation</th><th>Our Time</th><th>Brute-Force Time</th><th>Our Space</th><th>Improvement</th>
  </tr>
  <tr>
    <td><strong>A</strong></td><td>Add response</td><td>O(log n)</td><td>O(n log n) re-sort</td><td>O(n)</td><td>Avoids full sort every arrival</td>
  </tr>
  <tr>
    <td><strong>A</strong></td><td>Get median</td><td><strong>O(1)</strong></td><td>O(n log n) if unsorted</td><td>O(n)</td><td>Instant top-of-heap read</td>
  </tr>
  <tr>
    <td><strong>A</strong></td><td>Total for n arrivals</td><td><strong>O(n log n)</strong></td><td><strong>O(n&sup2; log n)</strong></td><td>O(n)</td><td>~1,000&times; fewer ops at n=1,000</td>
  </tr>
  <tr>
    <td><strong>B</strong></td><td>Update frequency</td><td>O(1) avg</td><td>O(n) linear scan</td><td>O(u + 101)</td><td>Direct bucket jump via hash</td>
  </tr>
  <tr>
    <td><strong>B</strong></td><td>Get mode</td><td><strong>O(1)</strong></td><td>O(n&sup2;) nested scan</td><td>O(1) extra</td><td>Tracks bestAnswer live</td>
  </tr>
  <tr>
    <td><strong>C</strong></td><td>Insert response</td><td>O(h)</td><td>O(n) sorted array shift</td><td>O(n)</td><td>Updates leftSize on path</td>
  </tr>
  <tr>
    <td><strong>C</strong></td><td><code>countLessOrEqual(x)</code></td><td>O(h)</td><td>O(n) linear scan</td><td>O(1) extra</td><td>Skips subtrees via leftSize</td>
  </tr>
  <tr>
    <td><strong>C</strong></td><td><code>kthSmallest(k)</code></td><td>O(h)</td><td>O(n log n) sort</td><td>O(1) extra</td><td>Walks left/right by rank</td>
  </tr>
  <tr>
    <td><strong>D</strong></td><td>Add response (0..10)</td><td>O(1)</td><td>O(1) append</td><td>O(11) = O(1)</td><td>Just increments count[x]</td>
  </tr>
  <tr>
    <td><strong>D</strong></td><td>Range query [a, b]</td><td><strong>O(1)*</strong></td><td>O(n) linear scan</td><td>O(11) = O(1)</td><td>Single subtraction</td>
  </tr>
</table>
<p style="font-size:8.4pt; color:#64748b;">
  *In Part D, <code>prefix[0..10]</code> is built lazily once (<code>O(11) = O(1)</code>) after new inserts; repeated queries run in strictly 1 subtraction.
</p>

<h1>3. Justification Report (Real-World Platform Context)</h1>
<p>
  Live polling platforms like <strong>Mentimeter</strong>, <strong>Slido</strong>, and <strong>Kahoot</strong> receive hundreds of student answers within seconds.
  Freezing the screen to re-sort after every vote ruins the classroom experience. Each data structure solves one exact problem cleanly:
</p>

<table class="data">
  <tr>
    <th>Part &amp; Structure</th><th>Why Chosen Over Alternatives</th><th>Rejected Alternatives</th><th>Real-World Example</th>
  </tr>
  <tr>
    <td><strong>Part A</strong><br>Two Heaps</td>
    <td>Keeps smaller half in MaxHeap and larger half in MinHeap so median is always at the top(s) in O(1) with O(log n) insert.</td>
    <td>Re-sorting (O(n&sup2; log n)), sorted insertion (O(n&sup2;)), Quickselect per refresh (O(n)).</td>
    <td>Slido/Mentimeter live percentile tickers &amp; streaming latency monitors.</td>
  </tr>
  <tr>
    <td><strong>Part B</strong><br>Hash Table (101 buckets)</td>
    <td>Works for any integer (even negatives and INT_MIN) in O(1) avg. Tracking <code>bestAnswer</code> removes mode scans.</td>
    <td>Fixed array <code>count[v]</code> (fails for open-ended answers), linear scan (O(n&sup2;)), ordered map (O(log u)).</td>
    <td>YouTube Live poll vote tallies &amp; real-time trending hashtag counters.</td>
  </tr>
  <tr>
    <td><strong>Part C</strong><br>BST with <code>leftSize</code></td>
    <td>Answers <em>both</em> <code>count &le; x</code> and <code>k-th smallest</code> dynamically in O(h) over arbitrary numbers.</td>
    <td>Unsorted array (O(n) query), sorted array (O(n) shift), prefix sums (fixed small domain only).</td>
    <td>Kahoot / LeetCode live leaderboards &amp; database rank queries.</td>
  </tr>
  <tr>
    <td><strong>Part D</strong><br>Count + Prefix Sums</td>
    <td>Fastest possible O(1) range sum for fixed 0–10 rating scales with tiny O(11) memory and simple code.</td>
    <td>Linear scan (O(n) per query), Segment/Fenwick Tree (unnecessary complexity when K = 11).</td>
    <td>NPS 0–10 score histograms, star-rating filters &amp; poll bucket bars.</td>
  </tr>
</table>

<div class="callout amber">
  <strong class="ctitle">Bonus Engineering Insight (Impressive to Mention to Your Teacher!)</strong>
  If a teacher asks <em>“What if inputs arrive already sorted or with thousands of duplicates?”</em>, answer:
  (1) In Part B, we can add automatic rehashing when load factor exceeds <code>0.75</code>.
  (2) In Part C, an unbalanced BST can become skewed (<code>h = n</code>), so a production system like PulsePoll would upgrade to a
  <strong>self-balancing AVL or Red-Black Order-Statistic Tree</strong> (and store a frequency count per node) to guarantee <code>O(log n)</code> worst-case height.
  Our <code>reset()</code> already uses an iterative stack so even a skewed tree never causes stack overflow!
</div>

<!-- ==================== SECTION 4: HOW TO EXPLAIN TO TEACHER ==================== -->
<div class="pb"></div>
<h1>4. How to Explain This Code in Front of Your Teacher</h1>
<p>
  This section is your complete viva &amp; presentation cheat-sheet. Every part has: <strong>(1) what to say</strong> in simple English,
  <strong>(2) the exact key lines</strong> from our code, <strong>(3) a quick dry-run on <code>5, 3, 8, 3, 9, 6, 3</code></strong>, and
  <strong>(4) likely teacher questions</strong>.
</p>

<div class="callout">
  <strong class="ctitle">Your 30-Second Opening Pitch (Say This First!)</strong>
  “Good morning/afternoon Sir/Ma’am. Our Case Study No. 2 is <strong>PulsePoll — Live Survey Statistics Engine</strong>.
  When students answer a live poll one by one, re-sorting the whole list every time is too slow (<code>O(n&sup2; log n)</code>).
  So we divided our C++17 code into <strong>4 simple files — one per team member</strong>:
  Two Heaps for median, Hash Table for mode, BST with <code>leftSize</code> for rank, and Prefix Sums for range counts — all joined in <code>main.cpp</code>.
  We built all four core data structures manually without using STL <code>priority_queue</code>, <code>unordered_map</code>, <code>map</code>, or <code>sort</code>.”
</div>

<div class="member-box">
  <h3>Member 1 — Part A: Running Median (<code>src/partA_median.h</code>)</h3>
  <div class="say-box">
    “I maintain two custom binary heaps: <strong>maxHeap</strong> stores the smaller half of numbers (so its top is the biggest of the small half),
    and <strong>minHeap</strong> stores the larger half (so its top is the smallest of the large half).
    I keep their sizes within 1. If one heap is bigger, its top is the median. If both have equal size, the median is the average of their two tops.”
  </div>
  <pre class="code">{snip_a}</pre>
  <p><strong>Key point to highlight:</strong> Line <code>maxHeap.top() / 2.0 + minHeap.top() / 2.0</code> prevents integer overflow even for <code>INT_MAX</code>! And <code>std::vector</code> is used <em>only</em> as a plain array — <code>siftUp</code> and <code>siftDown</code> are written by hand.</p>
  <p><strong>Quick sample trace (<code>5, 3, 8, 3, 9, 6, 3</code>):</strong>
    After 5: max=[5], min=[] &rarr; <strong>5</strong> &bull;
    After 3: max=[3], min=[5] &rarr; <strong>4</strong> &bull;
    After 8: max=[3], min=[5,8] &rarr; <strong>5</strong> &bull;
    After 3: max=[3,3], min=[5,8] &rarr; <strong>4</strong> &bull;
    After 9: max=[3,3], min=[5,8,9] &rarr; <strong>5</strong> &bull;
    After 6: max=[5,3,3], min=[6,8,9] &rarr; <strong>5.5</strong> &bull;
    After 3: max=[5,3,3,3], min=[6,8,9] &rarr; <strong>5</strong>.
  </p>
</div>

<div class="member-box b">
  <h3>Member 2 — Part B: Most Common Answer / Mode (<code>src/partB_mode.h</code>)</h3>
  <div class="say-box">
    “I built a custom separate-chaining Hash Table with <strong>101 prime buckets</strong> that maps each answer to how many times it appeared.
    When a number arrives, I hash it with <code>key % 101</code> (fixing negative remainders), increment its count in the linked list,
    and update <code>bestAnswer</code> and <code>bestCount</code> whenever the new count beats the best so far. So finding the mode is instant — <strong>O(1)</strong>.”
  </div>
  <pre class="code">{snip_b}</pre>
  <p><strong>Key point to highlight:</strong> Casting to <code>long long</code> before <code>% TABLE_SIZE</code> safely handles negative numbers and even <code>INT_MIN</code>. When two answers tie, the first one to reach the max count stays the mode until strictly beaten.</p>
  <p><strong>Sample trace:</strong> <code>5&rarr;1, 3&rarr;1, 8&rarr;1, 3&rarr;2 (new mode!), 9&rarr;1, 6&rarr;1, 3&rarr;3</code> &rArr; <strong>Most common answer: 3 (given 3 times)</strong>.</p>
</div>

<div class="pb"></div>

<div class="member-box c">
  <h3>Member 3 — Part C: Rank Finder — Augmented BST (<code>src/partC_rank.h</code>)</h3>
  <div class="say-box">
    “I built a Binary Search Tree where every node stores one extra number: <code>leftSize</code> — the exact count of nodes in its left subtree.
    Equal values always go <strong>right</strong>. Every time an insertion turns <strong>left</strong> at a node, I do <code>curr-&gt;leftSize++</code>.
    This lets me answer both <code>count &le; x</code> and <code>k-th smallest</code> in <strong>O(h)</strong> time without sorting.”
  </div>
  <pre class="code">{snip_c}</pre>
  <p><strong>Sample trace (<code>5, 3, 8, 3, 9, 6, 3</code>):</strong> Root is <code>5</code> (3 nodes left: 3,3,3 &rArr; <code>leftSize = 3</code>).
    <br>&bull; <code>countLessOrEqual(6)</code>: at <code>5 &le; 6</code> add <code>3+1 = 4</code>, go right to <code>8 &gt; 6</code> go left to <code>6 &le; 6</code> add <code>0+1 = 1</code> &rArr; total <strong>5</strong>!
    <br>&bull; <code>kthSmallest(5)</code>: at <code>5</code>, <code>rankHere = 4</code>, <code>5 &gt; 4</code> so <code>k = 1</code>, go right to <code>8</code> (<code>leftSize = 1</code> so <code>rankHere = 2</code>), go left to <code>6</code> (<code>rankHere = 1 == k</code>) &rArr; <strong>6</strong>!
  </p>
</div>

<div class="member-box d">
  <h3>Member 4 — Part D: Range Report — Prefix Sums (<code>src/partD_range.h</code>)</h3>
  <div class="say-box">
    “Since poll answers like hours of sleep lie between <code>0</code> and <code>10</code>, I keep an array <code>count[11]</code>.
    Whenever a new value arrives, I just do <code>count[value]++</code> and set <code>prefixReady = false</code>.
    When someone asks for range <code>[a, b]</code>, I build <code>prefix[i] = prefix[i-1] + count[i]</code> once and answer in <strong>O(1)</strong> using <code>prefix[b] - prefix[a-1]</code>.”
  </div>
  <pre class="code">{snip_d}</pre>
  <p><strong>Sample trace for <code>[5, 8]</code>:</strong>
    <code>count = [0,0,0,3,0,1,1,0,1,1,0]</code> &rArr;
    <code>prefix = [0,0,0,3,3,4,5,5,6,7,7]</code> &rArr;
    <code>prefix[8] - prefix[4] = 6 - 3 =</code> <strong>3</strong> (values 5, 6, 8)!
  </p>
</div>

<div class="member-box int">
  <h3>Whole Team — Integration (<code>src/main.cpp</code>)</h3>
  <div class="say-box">
    “In <code>main.cpp</code>, we simply <code>#include</code> all four header files. Whenever a response arrives,
    one helper function <code>addToAllParts(x, ...)</code> feeds the exact same number into all four data structures at once.
    We also read menu input using <code>std::getline</code> + <code>std::istringstream</code> so typing letters like <code>abc</code> never crashes the menu.”
  </div>
  <pre class="code">{snip_main}</pre>
  <p><strong>Live demo tip:</strong> Run <code>make run</code>, press <strong>3</strong> (shows exact official sample output in one second), press <strong>8</strong> with <code>5</code> and <code>8</code> (shows the Value / Count / Prefix table), then run <code>make sanitize</code> to prove all tests pass with zero memory errors!</p>
</div>

<h2>5-Minute Timed Presentation Script</h2>
<table class="data">
  <tr><th>Time</th><th>Speaker</th><th>Action / What to Say</th></tr>
  <tr><td>0:00 – 0:45</td><td>Lead (Vishal)</td><td>State PulsePoll problem, O(n&sup2; log n) sorting flaw, and show the 4-file folder layout.</td></tr>
  <tr><td>0:45 – 1:40</td><td>Member 1 (Part A)</td><td>Explain MaxHeap/MinHeap invariant, manual siftUp/siftDown, and O(1) median read.</td></tr>
  <tr><td>1:40 – 2:30</td><td>Member 2 (Part B)</td><td>Explain 101-bucket hash table, negative-safe hash, and running max update.</td></tr>
  <tr><td>2:30 – 3:30</td><td>Member 3 (Part C)</td><td>Walk through <code>leftSize</code> rule (equal go right) for <code>&le; 6</code> and <code>5th smallest</code>.</td></tr>
  <tr><td>3:30 – 4:20</td><td>Member 4 (Part D)</td><td>Show <code>count[0..10]</code>, lazy <code>prefix[0..10]</code>, and <code>prefix[8] - prefix[4] = 3</code>.</td></tr>
  <tr><td>4:20 – 5:00</td><td>Whole Team</td><td>Run Option <strong>3</strong>, Option <strong>8</strong>, and show <code>make sanitize</code> passing 100%.</td></tr>
</table>

<h2>Top 8 Teacher Viva Questions &amp; Crisp Answers</h2>
<table class="data">
  <tr><th style="width:40%;">Likely Teacher Question</th><th>Short, Confident Answer</th></tr>
  <tr><td>1. Did you use STL shortcuts?</td><td>No! No <code>priority_queue</code>, <code>unordered_map</code>, <code>map</code>, <code>set</code>, or <code>std::sort</code>. <code>std::vector</code> is only plain array storage; heap, hash, BST, and prefix logic are all manual.</td></tr>
  <tr><td>2. Why keep <em>two</em> heaps instead of one?</td><td>One heap only gives min or max. Two heaps split the data in the middle so the median is always sitting at the heap top(s) in O(1).</td></tr>
  <tr><td>3. Why choose 101 buckets in the hash table?</td><td>101 is prime, which spreads keys more evenly and reduces collisions, while staying simple enough to explain clearly.</td></tr>
  <tr><td>4. What happens if two answers have the same max count?</td><td>Our rule says “update if it strictly beats the best count so far,” so the first answer reaching that count stays the mode.</td></tr>
  <tr><td>5. In the BST, why do equal values go right?</td><td>So <code>leftSize</code> stays strictly the count of smaller nodes, and <code>countLessOrEqual(x)</code> naturally counts duplicates when going right at <code>value &le; x</code>.</td></tr>
  <tr><td>6. What if someone enters a value outside 0–10 (like -5 or 15)?</td><td>It is safely saved in Parts A, B, and C, skipped in Part D’s <code>count[0..10]</code> (preventing out-of-bounds bugs), and a clear note is printed.</td></tr>
  <tr><td>7. What if the user types <code>abc</code> or <code>k = 99</code>?</td><td><code>readInt()</code> safely rejects non-integers without infinite loops, and <code>kthSmallest</code>/<code>query</code> validate bounds and print clean error messages.</td></tr>
  <tr><td>8. How do you know your answers are correct?</td><td>We ran the official sample (exact match), 2 edge cases per part, and compiled with <code>-fsanitize=address,undefined</code> — zero errors or leaks.</td></tr>
</table>

<!-- ==================== SECTION 5: TEST RUNS & ALL SCREENSHOTS ==================== -->
<div class="pb"></div>
<h1>5. Test Runs &amp; All Mandatory Screenshots</h1>
<p>
  Every terminal screenshot below is captured verbatim from the real compiled C++17 binaries
  (<code>./build/live_survey</code> and <code>./build/test_simple_san</code>).
  All 7 images in <code>screenshots/</code> (<code>01</code>–<code>07</code>) are embedded in this single PDF.
</p>

<h2>5.1 Official Sample Case (Input: <code>5, 3, 8, 3, 9, 6, 3</code>)</h2>
<table class="data">
  <tr><th>Output Metric</th><th>Expected Output</th><th>Actual Output</th><th style="text-align:center;">Status</th></tr>
  <tr><td>Median after each response</td><td><code>5, 4, 5, 4, 5, 5.5, 5</code></td><td><code>5, 4, 5, 4, 5, 5.5, 5</code></td><td class="pass">PASS</td></tr>
  <tr><td>Most common answer</td><td><code>3 (given 3 times)</code></td><td><code>3 (given 3 times)</code></td><td class="pass">PASS</td></tr>
  <tr><td>Responses &le; 6</td><td><code>5</code></td><td><code>5</code></td><td class="pass">PASS</td></tr>
  <tr><td>3rd &amp; 5th smallest</td><td><code>3rd smallest = 3; 5th smallest = 6</code></td><td><code>3rd smallest = 3; 5th smallest = 6</code></td><td class="pass">PASS</td></tr>
  <tr><td>Responses between 5 and 8 (inclusive)</td><td><code>3</code></td><td><code>3</code></td><td class="pass">PASS</td></tr>
</table>

<div class="fig">
  <img class="term-std" src="{img01}" alt="Official Sample Run Screenshot">
  <div class="cap">Screenshot 1 (01_sample_run.png): Official sample case (Option 3) and Part D Value/Count/Prefix table (Option 8).</div>
</div>

<div class="pb"></div>
<h2>5.2 Part A Edge Cases — Running Median (<code>src/partA_median.h</code>)</h2>
<p><strong>Edge Case A1:</strong> Empty dataset safely reports <em>“No responses yet.”</em> Single element <code>7</code> &rarr; median <code>7</code>.<br>
<strong>Edge Case A2:</strong> Overflow-safe <code>INT_MAX</code> average (<code>2147483647, 2147483647</code> &rarr; <code>2147483647</code>) &amp; negative values (<code>-10, -2, 4, 10, -5</code> &rarr; <code>-2</code>).</p>
<div class="fig">
  <img class="term-tall" src="{img02}" alt="Part A Edge Cases Screenshot">
  <div class="cap">Screenshot 2 (02_partA_edge_cases.png): Part A edge cases verified on ./build/live_survey.</div>
</div>

<div class="pb"></div>
<h2>5.3 Part B Edge Cases — Most Common Answer (<code>src/partB_mode.h</code>)</h2>
<p><strong>Edge Case B1:</strong> Empty dataset &amp; tie handling (<code>4, 7, 2</code> keeps <code>4</code> at count 1; adding <code>7</code> updates mode to <code>7</code> at count 2).<br>
<strong>Edge Case B2:</strong> Negative keys (<code>-3, -3, -3, 5, 5</code>) hash safely without negative modulo errors &rarr; mode <code>-3 (given 3 times)</code>.</p>
<div class="fig">
  <img class="term-tall" src="{img03}" alt="Part B Edge Cases Screenshot">
  <div class="cap">Screenshot 3 (03_partB_edge_cases.png): Part B edge cases verified on ./build/live_survey.</div>
</div>

<div class="pb"></div>
<h2>5.4 Part C Edge Cases — Rank Finder BST (<code>src/partC_rank.h</code>)</h2>
<p><strong>Edge Case C1:</strong> Empty queries handled safely; invalid ranks <code>k = 0</code> and <code>k = 5</code> (when <code>n = 4</code>) print clear error messages.<br>
<strong>Edge Case C2:</strong> Duplicates going right (<code>5, 5, 5, 2</code>) &amp; extreme thresholds: <code>x = 1 &rarr; 0</code>, <code>x = 5 &rarr; 4</code>, <code>x = 100 &rarr; 4</code>; <code>1st = 2</code>, <code>4th = 5</code>.</p>
<div class="fig">
  <img class="term-tall" src="{img04}" alt="Part C Edge Cases Screenshot">
  <div class="cap">Screenshot 4 (04_partC_edge_cases.png): Part C edge cases verified on ./build/live_survey.</div>
</div>

<div class="pb"></div>
<h2>5.5 Part D Edge Cases — Range Report Prefix Sums (<code>src/partD_range.h</code>)</h2>
<p><strong>Edge Case D1:</strong> Empty range <code>[0, 10] &rarr; 0</code>; invalid range <code>[8, 3]</code> (<code>a &gt; b</code>) rejected cleanly.<br>
<strong>Edge Case D2:</strong> Out-of-range inputs (<code>-5, 15</code>) safely skipped with note; boundaries <code>[0, 0] &rarr; 2</code>, <code>[10, 10] &rarr; 1</code>, clipped <code>[-3, 5] &rarr; 2</code>, outside <code>[11, 20] &rarr; 0</code>.</p>
<div class="fig">
  <img class="term-tall" src="{img05}" alt="Part D Edge Cases Screenshot">
  <div class="cap">Screenshot 5 (05_partD_edge_cases.png): Part D edge cases verified on ./build/live_survey.</div>
</div>

<div class="pb"></div>
<h2>5.6 Automated Test Suite (ASan + UBSan Clean)</h2>
<p>
  <code>tests/test_simple.cpp</code> was compiled and executed with <code>make sanitize</code>
  (<code>-std=c++17 -O1 -g -Wall -Wextra -Wpedantic -fsanitize=address,undefined</code>).
  Result: zero compiler warnings, zero memory leaks, zero undefined behavior — <strong>ALL TESTS PASSED!</strong>
</p>
<div class="fig">
  <img class="term-wide" src="{img06}" alt="Automated Test Suite Screenshot">
  <div class="cap">Screenshot 6 (06_test_suite.png): Automated test suite passing under AddressSanitizer &amp; UndefinedBehaviorSanitizer.</div>
</div>

<!-- ==================== SECTION 6: TEAM SHEET & CONCLUSION ==================== -->
<h1>6. Team Sheet &amp; Verification Summary</h1>
<table class="data">
  <tr><th>Role</th><th>Assigned Part &amp; File</th><th>Student Name</th><th>Roll Number</th><th style="text-align:center;">Status</th></tr>
  <tr><td><strong>Member 1</strong></td><td>Part A — <span class="mono">src/partA_median.h</span></td><td>Vishal Pandey</td><td>150096725178</td><td class="pass">PASS</td></tr>
  <tr><td><strong>Member 2</strong></td><td>Part B — <span class="mono">src/partB_mode.h</span></td><td><em>(Fill teammate if group)</em></td><td>—</td><td class="pass">PASS</td></tr>
  <tr><td><strong>Member 3</strong></td><td>Part C — <span class="mono">src/partC_rank.h</span></td><td><em>(Fill teammate if group)</em></td><td>—</td><td class="pass">PASS</td></tr>
  <tr><td><strong>Member 4</strong></td><td>Part D — <span class="mono">src/partD_range.h</span></td><td><em>(Fill teammate if group)</em></td><td>—</td><td class="pass">PASS</td></tr>
  <tr><td><strong>Whole Team</strong></td><td>Integration — <span class="mono">src/main.cpp</span></td><td>All (Lead: Vishal Pandey)</td><td>150096725178</td><td class="pass">PASS</td></tr>
</table>

<div class="callout green">
  <strong class="ctitle">Final Pre-Submission Verification Checklist</strong>
  &#10004; Simple, readable 4-part C++17 code — zero congested files.<br>
  &#10004; All 4 core data structures built manually (no STL <code>priority_queue</code>, <code>unordered_map</code>, <code>map</code>, <code>set</code>, or <code>std::sort</code>).<br>
  &#10004; <code>make all</code> compiles with <strong>0 errors, 0 warnings</strong> (<code>-Wall -Wextra -Wpedantic</code>).<br>
  &#10004; <code>make test</code> &amp; <code>make sanitize</code> pass cleanly with <strong>0 memory leaks / 0 undefined behavior</strong>.<br>
  &#10004; Official sample + 2 edge cases per part (8 edge cases total) verified with <strong>all 7 screenshots embedded in this single PDF</strong>.<br>
  &#10004; Complete step-by-step teacher presentation &amp; viva explanation guide included.<br>
  &#10004; Name (<strong>Vishal Pandey</strong>) and Roll Number (<strong>150096725178</strong>) included across the PDF, README, docs, and source banner.
</div>

<p style="text-align:right; margin-top:16px; color:#1d4ed8; font-weight:700; font-size:10pt;">
  Submitted by: Vishal Pandey &nbsp;|&nbsp; Roll Number: 150096725178
</p>

</body>
</html>
"""


def main() -> None:
    html_content = build_html()
    with tempfile.TemporaryDirectory() as tmpdir:
        html_path = Path(tmpdir) / "report.html"
        html_path.write_text(html_content, encoding="utf-8")

        user_data = Path(tmpdir) / "chrome_profile"
        user_data.mkdir()

        cmd = [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-first-run",
            "--no-default-browser-check",
            "--no-pdf-header-footer",
            f"--user-data-dir={user_data}",
            f"--print-to-pdf={OUT_PDF}",
            f"file://{html_path}",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"Chrome failed ({res.returncode}):\n{res.stderr}")

    size = OUT_PDF.stat().st_size
    print(f"Saved {OUT_PDF.name} ({size:,} bytes)")


if __name__ == "__main__":
    main()
