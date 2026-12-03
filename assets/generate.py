import sys
from pathlib import Path

out = Path(sys.argv[1])
(out / "assets").mkdir(parents=True, exist_ok=True)

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

THEMES = {
    "dark": dict(bg="#0b0f17", panel="#111827", border="#1f2937", fg="#e5e7eb", muted="#9ca3af",
                 a1="#a78bfa", a2="#22d3ee", a3="#f472b6", ok="#34d399", chip="#1f2937"),
    "light": dict(bg="#f8fafc", panel="#ffffff", border="#e2e8f0", fg="#0f172a", muted="#64748b",
                  a1="#7c3aed", a2="#0891b2", a3="#db2777", ok="#059669", chip="#f1f5f9"),
}


def header(t):
    lines = [
        ("~ ❯", "whoami", t["fg"], 0.3, 0.7),
        ("", "Leonardo Machado — Senior Full Stack Engineer", t["a2"], 1.2, 0.0),
        ("~ ❯", "cat focus.txt", t["fg"], 1.8, 0.7),
        ("", "AI applications · Laravel · TypeScript · React · Go", t["a1"], 2.7, 0.0),
        ("~ ❯", "", t["fg"], 3.3, 0.0),
    ]
    rows = []
    for i, (prompt, text, color, begin, typing) in enumerate(lines):
        y = 150 + i * 34
        n = len(prompt) + len(text) + 1
        dur = typing or 0.01
        steps = n if typing else 1
        prompt_span = f'<tspan fill="{t["ok"]}">{prompt}</tspan> ' if prompt else ""
        rows.append(f'<text class="ln" style="animation: type {dur}s steps({steps}) {begin}s both" x="64" y="{y}" font-family="{MONO}" font-size="22" fill="{color}">{prompt_span}{text}</text>')
    cursor_y = 150 + 4 * 34
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="360" viewBox="0 0 1200 360">
<style>
@keyframes type {{ from {{ clip-path: inset(0 100% 0 0); }} to {{ clip-path: inset(0 0 0 0); }} }}
@keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
.cur {{ animation: blink 1s step-end 3.3s infinite; }}
</style>
<defs>
<radialGradient id="g1" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{t["a1"]}" stop-opacity=".55"/><stop offset="1" stop-color="{t["a1"]}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{t["a2"]}" stop-opacity=".45"/><stop offset="1" stop-color="{t["a2"]}" stop-opacity="0"/></radialGradient>
<radialGradient id="g3" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{t["a3"]}" stop-opacity=".35"/><stop offset="1" stop-color="{t["a3"]}" stop-opacity="0"/></radialGradient>
<clipPath id="frame"><rect x="20" y="20" width="1160" height="320" rx="22"/></clipPath>
</defs>
<g clip-path="url(#frame)">
<rect x="20" y="20" width="1160" height="320" fill="{t["bg"]}"/>
<circle cx="980" cy="90" r="260" fill="url(#g1)"><animate attributeName="cx" values="980;880;980" dur="14s" repeatCount="indefinite"/></circle>
<circle cx="760" cy="330" r="240" fill="url(#g2)"><animate attributeName="cy" values="330;260;330" dur="11s" repeatCount="indefinite"/></circle>
<circle cx="1140" cy="300" r="200" fill="url(#g3)"><animate attributeName="cx" values="1140;1060;1140" dur="17s" repeatCount="indefinite"/></circle>
</g>
<rect x="20.5" y="20.5" width="1159" height="319" rx="22" fill="none" stroke="{t["border"]}"/>
<circle cx="56" cy="58" r="7" fill="#ff5f57"/><circle cx="80" cy="58" r="7" fill="#febc2e"/><circle cx="104" cy="58" r="7" fill="#28c840"/>
<text x="600" y="63" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{t["muted"]}">leonardo@santa-maria-br: ~</text>
<line x1="20" y1="88" x2="1180" y2="88" stroke="{t["border"]}"/>
{"".join(rows)}
<rect class="cur" x="108" y="{cursor_y - 20}" width="12" height="24" fill="{t["fg"]}"/>
</svg>
'''


def card(x, y, w, h, t, delay, body):
    return f'''<g class="card" style="animation-delay: {delay}s">
<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{t["panel"]}" stroke="{t["border"]}"/>
{body}
</g>'''


def label(x, y, text, t, color=None):
    return f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="13" letter-spacing="1.5" fill="{color or t["muted"]}">{text}</text>'


def chips(x, y, items, t, max_w):
    out, cx, cy = [], x, y
    for item in items:
        w = 16 + len(item) * 8.4
        if cx + w > x + max_w:
            cx, cy = x, cy + 40
        out.append(f'<rect x="{cx}" y="{cy}" width="{w:.0f}" height="30" rx="15" fill="{t["chip"]}" stroke="{t["border"]}"/>'
                   f'<text x="{cx + w / 2:.0f}" y="{cy + 20}" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{t["fg"]}">{item}</text>')
        cx += w + 10
    return "".join(out)


def bento(t):
    g = 20
    c = []
    c.append(card(20, 20, 740, 200, t, 0.1,
        label(48, 58, "NOW BUILDING", t, t["a1"]) +
        f'<circle class="live" cx="720" cy="54" r="6" fill="{t["ok"]}"/>'
        f'<text x="48" y="104" font-family="{SANS}" font-size="32" font-weight="700" fill="{t["fg"]}">AI Tutor content hub @ AlpaClass</text>'
        f'<text x="48" y="140" font-family="{SANS}" font-size="17" fill="{t["muted"]}">Content management &amp; sync for the AI Tutor: lessons</text>'
        f'<text x="48" y="166" font-family="{SANS}" font-size="17" fill="{t["muted"]}">(text &amp; video), per-school release, producer dashboards.</text>'
        f'<text x="48" y="198" font-family="{MONO}" font-size="13" fill="{t["a2"]}">Laravel · NestJS · React · queues · AI integration</text>'))
    c.append(card(780, 20, 400, 200, t, 0.25,
        label(808, 58, "SHIPPING SINCE", t, t["a2"]) +
        f'<text x="808" y="140" font-family="{SANS}" font-size="78" font-weight="800" fill="{t["fg"]}">2015</text>'
        f'<text x="808" y="182" font-family="{SANS}" font-size="17" fill="{t["muted"]}">10+ years of production code</text>'))
    c.append(card(20, 240, 560, 210, t, 0.4,
        label(48, 278, "STACK", t, t["a3"]) +
        chips(48, 298, ["Laravel", "PHP 8", "TypeScript", "Node.js", "NestJS", "React", "Expo",
                        "Vue", "PostgreSQL", "Redis", "AWS", "Docker", "K8s", "Go"], t, 510) +
        label(48, 408, "AI TOOLING", t, t["a1"]) +
        f'<text x="160" y="408" font-family="{MONO}" font-size="14" fill="{t["fg"]}">Claude Code · agents · MCP · RAG</text>'))
    c.append(card(600, 240, 280, 210, t, 0.55,
        label(628, 278, "OPEN SOURCE", t, t["a1"]) +
        f'<text x="628" y="326" font-family="{MONO}" font-size="30" font-weight="700" fill="{t["fg"]}">s3lab</text>'
        f'<text x="628" y="358" font-family="{SANS}" font-size="15" fill="{t["muted"]}">S3-compatible server</text>'
        f'<text x="628" y="380" font-family="{SANS}" font-size="15" fill="{t["muted"]}">for dev &amp; CI, in Go.</text>'
        f'<text x="628" y="424" font-family="{MONO}" font-size="13" fill="{t["a2"]}">17 MB · fault injection</text>'))
    c.append(card(900, 240, 280, 210, t, 0.7,
        label(928, 278, "BASED IN", t, t["a2"]) +
        f'<text x="928" y="326" font-family="{SANS}" font-size="26" font-weight="700" fill="{t["fg"]}">Santa Maria</text>'
        f'<text x="928" y="356" font-family="{SANS}" font-size="16" fill="{t["muted"]}">Brazil · UTC−3</text>'
        f'<rect x="928" y="390" width="150" height="32" rx="16" fill="none" stroke="{t["ok"]}"/>'
        f'<text x="1003" y="411" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{t["ok"]}">remote-ready</text>'))
    c.append(card(20, 470, 380, 150, t, 0.85,
        label(48, 508, "ALSO SHIPPED", t, t["a3"]) +
        f'<text x="48" y="548" font-family="{SANS}" font-size="17" fill="{t["fg"]}">NestJS + React learner area</text>'
        f'<text x="48" y="576" font-family="{SANS}" font-size="17" fill="{t["fg"]}">TypeScript monorepo migration</text>'
        f'<text x="48" y="604" font-family="{SANS}" font-size="17" fill="{t["fg"]}">Payroll-loan platform (since 2020)</text>'))
    c.append(card(420, 470, 380, 150, t, 1.0,
        label(448, 508, "PLOT TWIST", t, t["a1"]) +
        f'<text x="448" y="550" font-family="{SANS}" font-size="20" font-weight="700" fill="{t["fg"]}">Law degree ⚖️ + code</text>'
        f'<text x="448" y="580" font-family="{SANS}" font-size="16" fill="{t["muted"]}">Business rules, contracts and</text>'
        f'<text x="448" y="602" font-family="{SANS}" font-size="16" fill="{t["muted"]}">LGPD don\'t scare me.</text>'))
    c.append(card(820, 470, 360, 150, t, 1.15,
        label(848, 508, "COMMITS / YEAR", t, t["a2"]) +
        f'<text x="848" y="572" font-family="{SANS}" font-size="52" font-weight="800" fill="{t["fg"]}">~2k</text>'
        f'<text x="848" y="602" font-family="{SANS}" font-size="15" fill="{t["muted"]}">mostly private, production repos</text>'))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="640" viewBox="0 0 1200 640">
<style>
@keyframes rise {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
@keyframes pulse {{ 50% {{ opacity: .25; }} }}
.card {{ animation: rise .6s ease-out both; }}
.live {{ animation: pulse 1.6s ease-in-out infinite; }}
</style>
{"".join(c)}
</svg>
'''


for name, t in THEMES.items():
    (out / "assets" / f"header-{name}.svg").write_text(header(t))
    (out / "assets" / f"bento-{name}.svg").write_text(bento(t))
print("ok")


def lines(x, y, rows, t, size=15, gap=21, color=None):
    return "".join(f'<text x="{x}" y="{y + i * gap}" font-family="{SANS}" font-size="{size}" fill="{color or t["muted"]}">{r}</text>' for i, r in enumerate(rows))


def tile(x, y, w, h, t, delay, tag, tag_color, title, desc, tech):
    return card(x, y, w, h, t, delay,
        label(x + 24, y + 34, tag, t, tag_color) +
        f'<text x="{x + 24}" y="{y + 66}" font-family="{SANS}" font-size="21" font-weight="700" fill="{t["fg"]}">{title}</text>' +
        lines(x + 24, y + 94, desc, t, 14, 19) +
        f'<text x="{x + 24}" y="{y + h - 20}" font-family="{MONO}" font-size="12" fill="{t["a2"]}">{tech}</text>')


def year(t):
    c = [f'<text x="20" y="48" font-family="{SANS}" font-size="30" font-weight="800" fill="{t["a1"]}">2026 <tspan fill="{t["a2"]}">in review</tspan></text>',
         f'<text x="1180" y="48" text-anchor="end" font-family="{MONO}" font-size="13" fill="{t["muted"]}">git log --since=2026-01-01</text>']
    c.append(card(20, 80, 460, 535, t, 0.1,
        label(48, 118, "AT EDUZZ", t, t["a3"]) +
        f'<text x="48" y="188" font-family="{SANS}" font-size="64" font-weight="800" fill="{t["fg"]}">900+</text>'
        f'<text x="48" y="216" font-family="{SANS}" font-size="15" fill="{t["muted"]}">commits on AlpaClass core, learner API and front</text>'
        f'<line x1="48" y1="242" x2="452" y2="242" stroke="{t["border"]}"/>' +
        f'<text x="48" y="276" font-family="{SANS}" font-size="17" font-weight="700" fill="{t["fg"]}">AI Tutor content hub</text>' +
        lines(48, 298, ["Lesson sync to the tutor partner, per-school", "release, learner chat and producer dashboards"], t, 14, 19) +
        f'<text x="48" y="358" font-family="{SANS}" font-size="17" font-weight="700" fill="{t["fg"]}">Versioned quizzes &amp; new pricing</text>' +
        lines(48, 380, ["Quiz versions pinned per attempt, new plans", "and resource access driven by pricing"], t, 14, 19) +
        f'<text x="48" y="440" font-family="{SANS}" font-size="17" font-weight="700" fill="{t["fg"]}">Platform integrations</text>' +
        lines(48, 462, ["MyEduzz producer API, SafeVideo subscription", "sync, Nutror TypeScript monorepo migration"], t, 14, 19) +
        f'<text x="48" y="590" font-family="{MONO}" font-size="12" fill="{t["a2"]}">Laravel · NestJS · React · Turbo · tRPC · AWS</text>'))
    tiles = [
        ("OPEN SOURCE", t["a1"], "s3lab", ["S3-compatible server for dev &amp; CI.", "Drop-in for MinIO in compose and CI,", "with request log, fault injection,", "in-memory mode and one-call reset."], "Go · Docker · 17 MB"),
        ("DEV TOOLING", t["a2"], "xTrace", ["Desktop debug viewer, wire-compatible", "with Spatie Ray: dumps, queries,", "exceptions, mails and jobs in real", "time over local HTTP."], "Tauri 2 · Rust · Svelte 5"),
        ("DEVOPS", t["a3"], "Deployer", ["Provision Ubuntu VPSs and deploy", "from Git with zero downtime, live", "output, one-click rollback and", "monitoring in one panel."], "Laravel · Reverb · SSH"),
        ("OBSERVABILITY", t["a1"], "Look &amp; Audit", ["Immutable audit trail captured below", "the ORM by Postgres triggers, plus", "error tracking with fingerprints", "and regression detection."], "Laravel · PostgreSQL"),
    ]
    for i, (tag, col, title, desc, tech) in enumerate(tiles):
        x = 500 + (i % 2) * 350
        y = 80 + (i // 2) * 277
        c.append(tile(x, y, 330, 257, t, 0.25 + i * 0.12, tag, col, title, desc, tech))
    c.append(card(20, 635, 1160, 95, t, 1.0,
        label(48, 672, "FREELANCE", t, t["a3"]) +
        f'<text x="48" y="702" font-family="{SANS}" font-size="16" fill="{t["fg"]}">Payroll-loan platform: SERPRO/Datavalid, multi-provider SMS, payroll file imports</text>' +
        label(820, 672, "WORKFLOW", t, t["a1"]) +
        f'<text x="820" y="702" font-family="{SANS}" font-size="16" fill="{t["fg"]}">AI-native: Claude Code, agents, MCP</text>'))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="750" viewBox="0 0 1200 750">
<style>
@keyframes rise {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: none; }} }}
.card {{ animation: rise .6s ease-out both; }}
</style>
{"".join(c)}
</svg>
'''


for name, t in THEMES.items():
    (out / "assets" / f"year-{name}.svg").write_text(year(t))
