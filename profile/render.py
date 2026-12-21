from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1] / "assets"
ROOT.mkdir(exist_ok=True)
BG, PANEL, BORDER = "#10090b", "#180d10", "#482027"
TEXT, MUTED, RED, SOFT = "#fff3f1", "#b79b9b", "#f04452", "#8e202b"

def svg(name, width, height, body):
    document = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(name)}</title><desc id="desc">Private portfolio card for c4ff-blip.</desc>
<defs><pattern id="grid" width="18" height="18" patternUnits="userSpaceOnUse"><rect x="2" y="2" width="12" height="12" rx="3" fill="{SOFT}" opacity=".24"/></pattern><style>
text {{ font-family: Consolas, 'Courier New', monospace; }}
@keyframes shimmer {{ 0%, 12% {{ opacity:.35 }} 45%, 75% {{ opacity:1 }} 100% {{ opacity:.55 }} }}
@keyframes rise {{ 0%, 10% {{ transform:translateY(12px); opacity:.3 }} 42%, 82% {{ transform:translateY(0); opacity:1 }} 100% {{ transform:translateY(0); opacity:.8 }} }}
.pulse {{ animation:shimmer 12s ease-in-out infinite }} .rise {{ animation:rise 12s ease-in-out infinite }}
@media (prefers-reduced-motion: reduce) {{ .pulse,.rise {{ animation:none }} }}
</style></defs>
<rect width="{width}" height="{height}" rx="20" fill="{BG}"/><rect x="1" y="1" width="{width-2}" height="{height-2}" rx="19" fill="none" stroke="{BORDER}" stroke-width="2"/>
{body}
</svg>'''
    filename = name.lower().replace(" ", "-") + ".svg"
    (ROOT / filename).write_text(document, encoding="utf-8")

# Hero / pixel-grid identity card.
body = f'''<rect x="20" y="20" width="1200" height="300" rx="15" fill="url(#grid)"/>
<rect x="48" y="68" width="210" height="205" rx="18" fill="{PANEL}" stroke="{BORDER}"/>
<g fill="{RED}" class="pulse">
<rect x="86" y="106" width="22" height="22" rx="5"/><rect x="114" y="106" width="22" height="22" rx="5"/><rect x="142" y="106" width="22" height="22" rx="5"/><rect x="170" y="106" width="22" height="22" rx="5"/>
<rect x="86" y="134" width="22" height="22" rx="5"/><rect x="170" y="134" width="22" height="22" rx="5"/>
<rect x="86" y="162" width="22" height="22" rx="5"/><rect x="114" y="162" width="22" height="22" rx="5"/><rect x="142" y="162" width="22" height="22" rx="5"/>
<rect x="86" y="190" width="22" height="22" rx="5"/><rect x="142" y="190" width="22" height="22" rx="5"/><rect x="170" y="190" width="22" height="22" rx="5"/>
<rect x="86" y="218" width="22" height="22" rx="5"/><rect x="170" y="218" width="22" height="22" rx="5"/>
</g>
<text x="302" y="128" fill="{TEXT}" font-size="58" font-weight="700" letter-spacing="2">c4ff-blip</text>
<text x="305" y="169" fill="{RED}" font-size="19" letter-spacing="2">DESKTOP SOFTWARE  /  AUTOMATION  /  RELEASES</text>
<text x="305" y="213" fill="{MUTED}" font-size="21">Building GrinchVault and making Windows installs dependable.</text>
<rect x="930" y="236" width="240" height="54" rx="10" fill="{PANEL}" stroke="{BORDER}"/>
<circle cx="956" cy="263" r="7" fill="#36d399" class="pulse"/><text x="976" y="270" fill="{TEXT}" font-size="17">LATEST APP  v0.5.36</text>'''
svg("c4ff-blip profile header", 1240, 340, body)

# Terminal-style git log / about card.
lines = [
    ("ship", "GrinchVault 0.5.36", "Windows installer path fix"),
    ("build", "Independent tool channels", "TaobaoJP / RakutenJP / Video Studio"),
    ("verify", "Signed update packages", "CI build + SHA-256 manifest"),
    ("focus", "Reliable installs", "Across different Windows PCs"),
]
body = f'<text x="34" y="48" fill="{TEXT}" font-size="23" font-weight="700">$ git log --graph --oneline</text><path d="M48 82v{len(lines)*44}" stroke="{SOFT}" stroke-width="3"/>'
for i, (kind, title, detail) in enumerate(lines):
    y = 92 + i * 44
    body += f'<circle cx="48" cy="{y-6}" r="7" fill="{RED}"/><text x="72" y="{y}" fill="{RED}" font-size="16">{escape(kind)}:</text><text x="152" y="{y}" fill="{TEXT}" font-size="17" font-weight="700">{escape(title)}</text><text x="720" y="{y}" fill="{MUTED}" font-size="15">{escape(detail)}</text>'
svg("current work and release history", 1240, 285, body)

# Stack tile card.
stack = [("PY", "Python"), ("HT", "HTML"), ("CS", "CSS"), ("JS", "JavaScript"), ("GH", "GitHub Actions"), ("GT", "Git"), ("PS", "PowerShell"), ("WN", "Windows")]
body = f'<text x="32" y="42" fill="{TEXT}" font-size="23" font-weight="700">$ stack/</text>'
for i, (mark, label) in enumerate(stack):
    x = 28 + i * 148
    body += f'<g class="rise" style="animation-delay:{i*0.18}s"><rect x="{x}" y="60" width="132" height="138" rx="13" fill="{PANEL}" stroke="{BORDER}"/><rect x="{x+38}" y="78" width="56" height="56" rx="12" fill="{SOFT}"/><text x="{x+66}" y="{117}" text-anchor="middle" fill="{TEXT}" font-size="22" font-weight="700">{mark}</text><text x="{x+66}" y="163" text-anchor="middle" fill="{TEXT}" font-size="13">{escape(label)}</text></g>'
svg("technology stack", 1240, 225, body)

# Project cards.
projects = [
    ("GrinchVault", "Windows desktop workspace", "Dashboard, installer, local tools", "PRIVATE SOURCE"),
    ("Tool releases", "Independent tool versions", "TaobaoJP / RakutenJP / Video Studio", "3 TOOL CHANNELS"),
    ("Update pipeline", "Verified Windows releases", "CI manifest, signed update, rollback", "APP v0.5.36"),
]
body = f'<text x="32" y="42" fill="{TEXT}" font-size="23" font-weight="700">$ ls projects/</text>'
for i, (title, desc, sub, tag) in enumerate(projects):
    x = 28 + i * 398
    body += f'<rect x="{x}" y="62" width="376" height="180" rx="14" fill="{PANEL}" stroke="{BORDER}"/><rect x="{x+22}" y="83" width="11" height="11" rx="3" fill="{RED}"/><text x="{x+46}" y="97" fill="{TEXT}" font-size="20" font-weight="700">{escape(title)}</text><text x="{x+22}" y="137" fill="{TEXT}" font-size="16">{escape(desc)}</text><text x="{x+22}" y="164" fill="{MUTED}" font-size="14">{escape(sub)}</text><rect x="{x+22}" y="190" width="{min(176, 20+len(tag)*8)}" height="28" rx="7" fill="#35151a"/><text x="{x+34}" y="209" fill="{RED}" font-size="12" font-weight="700">{escape(tag)}</text>'
svg("projects and release work", 1240, 270, body)

# Status panel: factual, no invented contribution counts.
body = f'''<text x="32" y="44" fill="{TEXT}" font-size="23" font-weight="700">$ release_status</text>
<text x="34" y="103" fill="{RED}" font-size="39" font-weight="700">0.5.36</text><text x="36" y="131" fill="{MUTED}" font-size="14">CURRENT APP</text>
<path d="M210 70v90" stroke="{BORDER}" stroke-width="2"/>
<text x="242" y="95" fill="{TEXT}" font-size="18" font-weight="700">Windows Setup</text><text x="242" y="123" fill="{MUTED}" font-size="14">CI-verified package</text><circle cx="248" cy="151" r="5" fill="#36d399"/><text x="263" y="156" fill="#72e6ae" font-size="13">Manifest verified</text>'''
svg("release status", 610, 185, body)

# Links panel with only known private repositories.
body = f'''<text x="32" y="44" fill="{TEXT}" font-size="23" font-weight="700">$ repositories</text>
<text x="34" y="96" fill="{RED}" font-size="15">01</text><text x="76" y="96" fill="{TEXT}" font-size="17" font-weight="700">GrinchVault source</text><text x="76" y="120" fill="{MUTED}" font-size="13">Private repository · Python</text>
<text x="34" y="161" fill="{RED}" font-size="15">02</text><text x="76" y="161" fill="{TEXT}" font-size="17" font-weight="700">Release workspace</text><text x="76" y="184" fill="{MUTED}" font-size="13">Private customer packages</text>'''
svg("private repository overview", 610, 215, body)


