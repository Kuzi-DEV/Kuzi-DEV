"""Build terminal.svg: an animated terminal card for the profile README.

    python make_terminal_svg.py

Every number is real: Kaggle BioHub Cell Tracking final (silver, 174/3,947),
tokio-ai's current PyPI release, and the 4-seed mean test scores of the agent
model in Kuzi-DEV/Tokio-ai (training/agent/README.md).
"""

from html import escape
from pathlib import Path

# (kind, text): "in" = command, "out" = output, "hi" = highlight, "ok" = green, "gap" = blank
LINES = [
    ("in", "$ whoami"),
    ("out", "kuzi · ML engineer & data scientist · United States"),
    ("gap", ""),
    ("in", "$ kaggle results --best"),
    ("hi", "BioHub Cell Tracking     SILVER MEDAL   rank 174 / 3,947   top 4.4%"),
    ("out", "12+ competitions: cell tracking, mass spectra, medical imaging, LLM agents"),
    ("gap", ""),
    ("in", "$ pip install tokio-ai"),
    ("ok", "Successfully installed tokio-ai-0.7.1"),
    ("gap", ""),
    ("in", "$ tail -n 2 agent/train.log"),
    ("out", "model  Qwen3-1.7B + QLoRA r=16, trained on a 4 GB RTX 3050 Ti"),
    ("out", "test   set A 63.5 / 100, set B 63.8 / 100 fully correct (4-seed mean)"),
    ("gap", ""),
    ("in", "$ cat rule.txt"),
    ("hi", "if it can't survive a null test, it isn't a result"),
]

COL = {"in": "#7ee787", "out": "#9da7b3", "hi": "#f2cc60", "ok": "#58a6ff"}
W, LH, PAD, TOP = 760, 22, 22, 52
H = TOP + LH * (len(LINES) + 1) + PAD - 6
CYCLE = 20.0


def main():
    rows, css = [], []
    t = 0.5
    for i, (kind, text) in enumerate(LINES):
        if kind == "gap":
            continue
        t += 1.0 if kind == "in" else 0.4
        s = t / CYCLE * 100
        css.append(f"@keyframes l{i}{{0%,{s:.2f}%{{opacity:0}}{s + 0.8:.2f}%,93%{{opacity:1}}100%{{opacity:0}}}}"
                   f".l{i}{{animation:l{i} {CYCLE}s linear infinite;opacity:0}}")
        y = TOP + LH * i
        bold = ' font-weight="700"' if kind in ("in", "hi") else ""
        if kind == "in":  # prompt in green, command in white
            text_el = (f'<tspan fill="#7ee787">$</tspan><tspan fill="#e6edf3">{escape(text[1:])}</tspan>')
        else:
            text_el = escape(text)
        rows.append(f'<text class="l{i}" x="{PAD}" y="{y}" fill="{COL[kind]}"{bold}>{text_el}</text>')
    t += 0.6
    s = t / CYCLE * 100
    y = TOP + LH * len(LINES)
    css.append(f"@keyframes cur{{0%,{s:.2f}%{{opacity:0}}{s + 0.5:.2f}%,93%{{opacity:1}}100%{{opacity:0}}}}"
               + f".cur{{animation:cur {CYCLE}s linear infinite;opacity:0}}"
               +"@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}.blink{animation:blink 1s step-end infinite}")
    rows.append(f'<g class="cur"><text x="{PAD}" y="{y}" fill="#7ee787" font-weight="700">$</text>'
                f'<rect class="blink" x="{PAD + 14}" y="{y - 13}" width="9" height="16" fill="#e6edf3"/></g>')
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"
 aria-label="Terminal: Kuzi, ML engineer and data scientist. Kaggle silver medal, rank 174 of 3,947. Author of tokio-ai on PyPI. Training a 1.7B agent model on a 4 GB GPU.">
<style>text{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;white-space:pre}}{''.join(css)}
@media (prefers-reduced-motion: reduce){{text,g,rect{{animation:none!important;opacity:1!important}}}}</style>
<rect width="{W}" height="{H}" rx="10" fill="#0d1117" stroke="#30363d"/>
<circle cx="22" cy="20" r="6" fill="#ff5f57"/><circle cx="42" cy="20" r="6" fill="#febc2e"/><circle cx="62" cy="20" r="6" fill="#28c840"/>
<text x="{W // 2}" y="24" fill="#6e7681" text-anchor="middle" style="font-size:12px">kuzi@lab: ~</text>
{chr(10).join(rows)}
</svg>
"""
    out = Path(__file__).with_name("terminal.svg")
    out.write_text(svg, encoding="utf-8")
    print("wrote", out, f"{W}x{H}")


if __name__ == "__main__":
    main()
