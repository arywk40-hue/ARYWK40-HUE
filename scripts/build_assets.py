"""Generate the profile README's SVG assets (light + dark) in one green/white system.

Run:  python3 scripts/build_assets.py
"""
import random
from pathlib import Path
from xml.sax.saxutils import escape as esc

OUT = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "light": dict(
        bg="#ffffff", panel="#f6fbf7", border="#d0d7de", text="#1f2328", muted="#59636e",
        green="#1a7f37", accent="#2da44e",
        grid=["#ebedf0", "#aceebb", "#4ac26b", "#2da44e", "#116329"],
    ),
    "dark": dict(
        bg="#0d1117", panel="#0f1a14", border="#30363d", text="#e6edf3", muted="#8b949e",
        green="#3fb950", accent="#2ea043",
        grid=["#161b22", "#033a16", "#196c2e", "#2ea043", "#56d364"],
    ),
}

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"


def svg(w, h, title, body, t, extra_css=""):
    css = f"""
    .mono{{font-family:{MONO}}} .sans{{font-family:{SANS}}}
    .lab{{font:600 14px {MONO};letter-spacing:2.5px;fill:{t['green']}}}
    .h1{{font:700 64px {SANS};letter-spacing:-1.5px;fill:{t['text']}}}
    .h2{{font:700 46px {SANS};letter-spacing:-1px;fill:{t['text']}}}
    .sub{{font:400 20px {SANS};fill:{t['muted']}}}
    .body{{font:500 18px {SANS};fill:{t['text']}}}
    .small{{font:400 15px {SANS};fill:{t['muted']}}}
    .num{{font:700 30px {SANS};fill:{t['text']};letter-spacing:-.5px}}
    .idx{{font:600 12px {MONO};fill:{t['muted']};letter-spacing:1px}}
    {extra_css}"""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-labelledby="title">\n  <title id="title">{esc(title)}</title>\n'
        f"  <style>{css}\n  </style>\n"
        f'  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>\n'
        f"{body}\n</svg>\n"
    )


def contrib_grid(t, x0, y0, cols, rows, cell=14, gap=4, seed=7, fade_left=True):
    """A static contribution-graph motif, denser toward the right."""
    rnd = random.Random(seed)
    out = []
    for c in range(cols):
        density = (c + 1) / cols if fade_left else 1
        for r in range(rows):
            v = rnd.random() * (0.35 + 0.9 * density)
            lvl = 0 if v < 0.25 else 1 if v < 0.5 else 2 if v < 0.7 else 3 if v < 0.9 else 4
            out.append(
                f'<rect x="{x0 + c*(cell+gap)}" y="{y0 + r*(cell+gap)}" width="{cell}" height="{cell}" '
                f'rx="3" fill="{t["grid"][lvl]}"/>'
            )
    return "\n  ".join(out)


def header(t):
    w, h = 1280, 340
    grid = contrib_grid(t, 820, 58, 22, 7, cell=16, gap=4, seed=11)
    body = f"""
  <rect x="64" y="0" width="96" height="4" rx="2" fill="{t['green']}"/>
  <text class="lab" x="64" y="82">ARIYAN BHAKAT · WEAVER</text>
  <text class="h1" x="61" y="156">Ariyan Bhakat</text>
  <text class="sub" x="64" y="198">B.Tech Data Science &amp; AI · IIT Mandi · 2025–2029</text>
  <text class="body" x="64" y="252">Agentic AI · Web3 · Quant research · Edge ML</text>
  <rect x="64" y="276" width="10" height="10" rx="2" fill="{t['green']}"/>
  <text class="small" x="84" y="286">Open to research &amp; open-source collaboration</text>
  {grid}
  <text class="idx" x="1216" y="236" text-anchor="end">LESS</text>
  <g>{''.join(f'<rect x="{1100+i*20}" y="248" width="14" height="14" rx="3" fill="{c}"/>' for i, c in enumerate(t['grid']))}</g>
  <text class="idx" x="1216" y="286" text-anchor="end">MORE</text>"""
    return svg(w, h, "Ariyan Bhakat — B.Tech Data Science & AI, IIT Mandi", body, t)


def tracks(t):
    w, h = 1280, 190
    items = [
        ("AI & Agentic Systems", "LLMs · MCP · LangGraph", "RAG · computer vision"),
        ("Web3 & Blockchain", "Soroban · Rust · Solidity", "Stellar · Ethereum"),
        ("Quant & Research", "Feature mining · FDR", "Backtests · ML experiments"),
        ("Systems & Embedded", "ESP32 · sensor fusion", "Edge inference · robotics"),
    ]
    parts = []
    colw = (w - 128) / 4
    for i, (name, a, b) in enumerate(items):
        x = 64 + i * colw
        if i:
            parts.append(f'<line x1="{x-24}" y1="44" x2="{x-24}" y2="{h-44}" stroke="{t["border"]}"/>')
        parts.append(f'<text class="lab" x="{x}" y="62">0{i+1}</text>')
        parts.append(f'<text class="body" x="{x}" y="98" style="font-weight:700;font-size:20px">{esc(name)}</text>')
        parts.append(f'<text class="small" x="{x}" y="128">{esc(a)}</text>')
        parts.append(f'<text class="small" x="{x}" y="150">{esc(b)}</text>')
    return svg(w, h, "Focus areas: AI & Agentic Systems · Web3 & Blockchain · Quant & Research · Systems & Embedded",
               "\n  " + "\n  ".join(parts), t)


def card(t, n, label, name, tagline, metrics, steps, title):
    w, h = 1280, 420
    p = [f'<rect x="64" y="0" width="96" height="4" rx="2" fill="{t["green"]}"/>',
         f'<text class="lab" x="64" y="68">{n} · {esc(label)}</text>',
         f'<text class="h2" x="62" y="126">{esc(name)}</text>']
    for i, line in enumerate(tagline):
        p.append(f'<text class="sub" x="64" y="{168 + i*28}">{esc(line)}</text>')
    for i, (v, l) in enumerate(metrics):
        x = 64 + (i % 2) * 270
        y = 262 + (i // 2) * 78
        p.append(f'<text class="num" x="{x}" y="{y}">{esc(v)}</text>')
        p.append(f'<text class="small" x="{x}" y="{y+26}">{esc(l)}</text>')
    # pipeline panel
    px, py, pw, ph = 680, 40, 536, 340
    p.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{t["panel"]}" stroke="{t["border"]}"/>')
    p.append(f'<text class="idx" x="{px+28}" y="{py+36}">PIPELINE</text>')
    lx = px + 40
    y0, step = py + 82, 58
    p.append(f'<line x1="{lx}" y1="{y0}" x2="{lx}" y2="{y0 + step*(len(steps)-1)}" stroke="{t["green"]}" stroke-opacity=".45" stroke-width="2"/>')
    for i, s in enumerate(steps):
        y = y0 + i * step
        last = i == len(steps) - 1
        fill = t["green"] if last else t["bg"]
        p.append(f'<rect x="{lx-7}" y="{y-7}" width="14" height="14" rx="3" fill="{fill}" stroke="{t["green"]}" stroke-width="2"/>')
        p.append(f'<text class="body" x="{lx+28}" y="{y+6}">{esc(s)}</text>')
        p.append(f'<text class="idx" x="{px+pw-28}" y="{y+5}" text-anchor="end">0{i+1}</text>')
    return svg(w, h, title, "\n  " + "\n  ".join(p), t)


def footer(t):
    w, h = 1280, 120
    arrow = f'<tspan fill="{t["green"]}"> → </tspan>'
    line = arrow.join(["build", "break", "understand", f'<tspan fill="{t["green"]}">rebuild</tspan>'])
    body = f"""
  <text x="640" y="66" text-anchor="middle" style="font:600 22px {MONO};fill:{t['text']}">{line}</text>
  <g>{''.join(f'<rect x="{591+i*20}" y="84" width="14" height="14" rx="3" fill="{c}"/>' for i, c in enumerate(t['grid']))}</g>"""
    return svg(w, h, "build → break → understand → rebuild", body, t)


CARDS = {
    "indra": dict(
        n="01", label="EDGE ML · TEAM OF 6", name="INDRA",
        tagline=["Weather and hazard forecasting that runs", "on the sensor node itself."],
        metrics=[("1.14 °C", "+6 h forecast MAE"), ("50–83%", "skill over persistence"),
                 ("2.96 MB", "firmware + model on ESP32-S3"), ("402", "tests passing")],
        steps=["BME280 · PMS7003 sensor nodes", "C++ forecaster on the ESP32-S3",
               "ESP-NOW / LoRa mesh, HMAC-signed", "Gateway + FastAPI ingestion",
               "Dashboard with six-hour outlook"],
        title="INDRA: weather and hazard forecasting that runs on the sensor node itself.",
    ),
    "vegaguard": dict(
        n="02", label="AGENTIC QUANT · SOLO", name="VegaGuard",
        tagline=["Paper-only options agent. The model explains", "a trade; deterministic gates decide."],
        metrics=[("186", "tests passing"), ("5 min", "approval bound to exact contracts"),
                 ("15·30·60", "minute counterfactual repricing"), ("0", "orders the model can authorize")],
        steps=["Alpaca market data", "Scanner · 5 signals, threshold 70",
               "Defined-risk debit-spread builder", "Risk critic · deterministic gates",
               "Exact-plan paper order via Alpaca MCP"],
        title="VegaGuard: paper-only options agent. The model explains a trade; deterministic gates decide.",
    ),
    "study": dict(
        n="03", label="MULTIMODAL RAG · TEAM OF 4", name="Study Companion",
        tagline=["A course tutor that checks every claim with", "a second model and cites the exact source."],
        metrics=[("0.955", "faithfulness, 22-question pilot"), ("0.983", "context recall, same pilot"),
                 ("3", "source types: PDF, slides, video"), ("2", "model families: draft, verify")],
        steps=["PDFs, slide decks, lecture videos", "Ingest + index · BGE-M3, reranker",
               "Tutor drafts the answer · Qwen", "Verifier checks each claim · Gemma",
               "Answer cited to page or video second"],
        title="Study Companion: a course tutor that checks every claim with a second model and cites the source.",
    ),
}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        (OUT / f"header-{mode}.svg").write_text(header(t))
        (OUT / f"tracks-{mode}.svg").write_text(tracks(t))
        (OUT / f"footer-{mode}.svg").write_text(footer(t))
        for key, c in CARDS.items():
            (OUT / f"card-{key}-{mode}.svg").write_text(card(t, **c))
    print("wrote", len(list(OUT.glob("*.svg"))), "files to", OUT)
