from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1] / "assets"
ROOT.mkdir(parents=True, exist_ok=True)

BG = "#0d0b0c"
PANEL = "#170b0d"
TILE = "#260f12"
BORDER = "#4b1b23"
RED = "#f6384b"
RED_DARK = "#9c1726"
TEXT = "#fff4f1"
MUTED = "#b69a9a"
GREEN = "#35d399"


def svg(filename, title, width, height, body):
    source = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="t d">
<title id="t">{escape(title)}</title><desc id="d">Pixel-grid profile artwork for c4ff-blip.</desc>
<defs><pattern id="grid" width="18" height="18" patternUnits="userSpaceOnUse"><rect x="2" y="2" width="12" height="12" rx="3" fill="{RED_DARK}" opacity=".29"/></pattern><style>text{{font-family:Consolas,'Courier New',monospace}}@media(prefers-reduced-motion:reduce){{.pulse{{animation:none}}}}@keyframes blink{{0%,100%{{opacity:1}}50%{{opacity:.45}}}}.pulse{{animation:blink 2.8s ease-in-out infinite}}</style></defs>
<rect width="{width}" height="{height}" rx="20" fill="{BG}"/><rect x="1" y="1" width="{width-2}" height="{height-2}" rx="19" fill="none" stroke="{BORDER}" stroke-width="2"/>{body}</svg>'''
    (ROOT / filename).write_text(source, encoding="utf-8")


# A real bitmap wordmark: every pixel is a vector square, so the title remains
# pixel art instead of falling back to GitHub's or the browser's monospace font.
FONT = {
    "c": ["00000", "00000", "01111", "10000", "10000", "10001", "01110"],
    "4": ["00100", "01100", "10100", "11111", "00100", "00100", "00100"],
    "f": ["00111", "01000", "01000", "11110", "01000", "01000", "01000"],
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    "b": ["10000", "10000", "10110", "11001", "10001", "10001", "11110"],
    "l": ["11000", "01000", "01000", "01000", "01000", "01000", "11100"],
    "i": ["00100", "00000", "01100", "00100", "00100", "00100", "01110"],
    "p": ["00000", "00000", "11110", "10001", "11110", "10000", "10000"],
}


def pixel_word(text, x, y, cell=10, gap=3, color=RED):
    chunks = []
    cursor = x
    for char in text:
        matrix = FONT[char]
        for row, bits in enumerate(matrix):
            for col, bit in enumerate(bits):
                if bit == "1":
                    px, py = cursor + col * (cell + gap), y + row * (cell + gap)
                    chunks.append(f'<rect x="{px}" y="{py}" width="{cell}" height="{cell}" rx="2" fill="{color}"/>')
        cursor += 5 * (cell + gap) + cell * 1.2
    return "".join(chunks)


# Header composition: branded pixel avatar, custom bitmap lettering, role and location.
mark = []
for row, bits in enumerate([
    "001111100", "011000110", "110000011", "110110011", "110110011",
    "110000011", "110000011", "011000110", "001111100",
]):
    for col, bit in enumerate(bits):
        if bit == "1":
            mark.append(f'<rect x="{91+col*14}" y="{95+row*14}" width="10" height="10" rx="2" fill="{RED}"/>')
hero = '<rect x="34" y="40" width="255" height="260" rx="18" fill="url(#grid)"/><rect x="48" y="52" width="227" height="236" rx="18" fill="{PANEL}" stroke="{BORDER}"/>'.format(PANEL=PANEL, BORDER=BORDER) + "".join(mark)
hero += f'<text x="161" y="228" text-anchor="middle" fill="{TEXT}" font-size="24" font-weight="700" letter-spacing="2">GV</text><text x="161" y="253" text-anchor="middle" fill="{RED}" font-size="10" font-weight="700" letter-spacing="2">GRINCHVAULT</text>'
hero += '<rect x="329" y="39" width="875" height="263" rx="17" fill="url(#grid)"/>'
hero += pixel_word("c4ff-blip", 363, 80, cell=12, gap=3)
hero += f'<text x="364" y="226" fill="{TEXT}" font-size="24" font-weight="700">Windows desktop software &amp; automation</text><text x="364" y="263" fill="{MUTED}" font-size="19">Building GrinchVault and dependable release tools</text><circle cx="1030" cy="280" r="5" fill="{GREEN}" class="pulse"/><text x="1045" y="286" fill="{MUTED}" font-size="14">VIET NAM</text>'
svg("profile-header.svg", "c4ff-blip | Windows software and automation", 1240, 340, hero)


# Release work timeline. Entries describe known product work, not invented commit IDs.
items = [
    ("APP", "GrinchVault 0.5.36", "Windows installer and update flow"),
    ("TOOLS", "Independent tool packages", "TaobaoJP · RakutenJP · Video Studio"),
    ("UPDATE", "Signed release packages", "Versioned artifacts and manifests"),
    ("FOCUS", "Reliable installs", "Across everyday Windows PCs"),
]
body = f'<text x="34" y="48" fill="{TEXT}" font-size="23" font-weight="700">$ release.log</text><path d="M50 83v176" stroke="{RED_DARK}" stroke-width="3"/>'
for i, (tag, title, detail) in enumerate(items):
    y = 96 + i * 47
    body += f'<rect x="43" y="{y-10}" width="14" height="14" rx="3" fill="{RED}"/><text x="78" y="{y+2}" fill="{RED}" font-size="14" font-weight="700">{tag}</text><text x="178" y="{y+2}" fill="{TEXT}" font-size="19" font-weight="700">{escape(title)}</text><text x="660" y="{y+2}" fill="{MUTED}" font-size="16">{escape(detail)}</text>'
svg("release-log.svg", "Recent product and release work", 1240, 292, body)


# Stack tiles with matching geometry and a restrained icon tile treatment.
stack = ["Python", "HTML", "CSS", "JavaScript", "GitHub Actions", "Git", "PowerShell", "Windows"]
body = f'<text x="32" y="44" fill="{TEXT}" font-size="23" font-weight="700">$ stack/</text>'
for i, label in enumerate(stack):
    x = 26 + i * 148
    cx = x + 66
    icon_y = 84
    if label == "Python":
        icon = f'<path d="M{cx-17} {icon_y+2}c0-8 6-13 14-13h14c5 0 8 4 8 9v13H{cx-3}c-4 0-7 3-7 7v6h-8c-7 0-12-5-12-12z" fill="{TEXT}"/><circle cx="{cx+5}" cy="{icon_y-4}" r="2.4" fill="{PANEL}"/><path d="M{cx+17} {icon_y+35}c0 8-6 13-14 13h-14c-5 0-8-4-8-9V{icon_y+26}H{cx+3}c4 0 7-3 7-7v-6h8c7 0 12 5 12 12z" fill="{TEXT}"/><circle cx="{cx-5}" cy="{icon_y+41}" r="2.4" fill="{PANEL}"/>'
    elif label in ("HTML", "CSS"):
        number = "5" if label == "HTML" else "3"
        icon = f'<path d="M{cx-20} {icon_y-2}h40l-4 43-16 7-16-7z" fill="{TEXT}"/><text x="{cx}" y="{icon_y+31}" text-anchor="middle" fill="{PANEL}" font-size="27" font-weight="700">{number}</text>'
    elif label == "JavaScript":
        icon = f'<rect x="{cx-21}" y="{icon_y-1}" width="42" height="42" rx="3" fill="{TEXT}"/><text x="{cx+14}" y="{icon_y+30}" text-anchor="end" fill="{PANEL}" font-size="20" font-weight="700">JS</text>'
    elif label == "GitHub Actions":
        icon = f'<path d="M{cx} {icon_y+2}v29M{cx} {icon_y+15}l-15 12M{cx} {icon_y+15}l15 12" fill="none" stroke="{TEXT}" stroke-width="4" stroke-linecap="round"/><circle cx="{cx}" cy="{icon_y-1}" r="7" fill="{TEXT}"/><circle cx="{cx-16}" cy="{icon_y+31}" r="6" fill="{TEXT}"/><circle cx="{cx+16}" cy="{icon_y+31}" r="6" fill="{TEXT}"/>'
    elif label == "Git":
        icon = f'<path d="M{cx-15} {icon_y+8}l15 15 15-15M{cx} {icon_y+23}v15" fill="none" stroke="{TEXT}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="{cx-15}" cy="{icon_y+8}" r="6" fill="{TEXT}"/><circle cx="{cx+15}" cy="{icon_y+8}" r="6" fill="{TEXT}"/><circle cx="{cx}" cy="{icon_y+39}" r="6" fill="{TEXT}"/>'
    elif label == "PowerShell":
        icon = f'<rect x="{cx-25}" y="{icon_y-1}" width="50" height="39" rx="5" fill="none" stroke="{TEXT}" stroke-width="4"/><path d="M{cx-15} {icon_y+11}l11 8-11 8M{cx+3} {icon_y+29}h12" fill="none" stroke="{TEXT}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    else:
        icon = f'<path d="M{cx-24} {icon_y-1}l22-4v22h-22zM{cx+2} {icon_y-6}l22-4v27H{cx+2}zM{cx-24} {icon_y+21}h22v22l-22-4zM{cx+2} {icon_y+21}h22v27l-22-4z" fill="{TEXT}"/>'
    body += f'<rect x="{x}" y="62" width="132" height="137" rx="13" fill="{PANEL}" stroke="{BORDER}"/>{icon}<text x="{cx}" y="166" text-anchor="middle" fill="{TEXT}" font-size="14">{escape(label)}</text>'
svg("technology-icons.svg", "Tools and technologies", 1240, 225, body)


# Product status panel: factual current version and three independently distributed tools.
body = f'''<text x="32" y="44" fill="{TEXT}" font-size="23" font-weight="700">$ release_status</text>
<text x="34" y="104" fill="{RED}" font-size="39" font-weight="700">0.5.36</text><text x="36" y="132" fill="{MUTED}" font-size="14">CURRENT APP</text>
<path d="M210 70v90" stroke="{BORDER}" stroke-width="2"/><text x="242" y="94" fill="{TEXT}" font-size="20" font-weight="700">Windows desktop</text><text x="242" y="122" fill="{MUTED}" font-size="16">GrinchVault</text>
<circle cx="248" cy="151" r="5" fill="{GREEN}"/><text x="263" y="156" fill="{TEXT}" font-size="15">3 separately packaged tools</text>'''
svg("release-status.svg", "Current app and tool distribution", 610, 185, body)


# Language shares are intentionally omitted: the source application is private and the
# small profile-generator repository is not a meaningful portfolio language breakdown.
facts = [("PROJECTS", "GrinchVault", "Windows desktop workspace"), ("TOOLS", "TaobaoJP · RakutenJP", "Independent tool packages"), ("MEDIA", "Video Studio", "Desktop video workflow")]
body = f'<text x="30" y="42" fill="{TEXT}" font-size="22" font-weight="700">$ what_i_build</text>'
for i, (kind, title, detail) in enumerate(facts):
    y = 77 + i * 61
    body += f'<circle cx="42" cy="{y}" r="5" fill="{RED}"/><text x="60" y="{y+5}" fill="{RED}" font-size="12" font-weight="700">{kind}</text><text x="180" y="{y+5}" fill="{TEXT}" font-size="16" font-weight="700">{escape(title)}</text><text x="180" y="{y+25}" fill="{MUTED}" font-size="13">{escape(detail)}</text>'
svg("what-i-build.svg", "What I build", 610, 255, body)


# Activity panel has no synthetic contribution counts or calendar cells. GitHub already
# renders the account's real contribution graph beside/on the profile page.
body = f'''<text x="32" y="44" fill="{TEXT}" font-size="22" font-weight="700">$ profile_activity</text>
<text x="34" y="91" fill="{RED}" font-size="18" font-weight="700">Public profile</text><text x="34" y="122" fill="{MUTED}" font-size="15">Live contributions, repositories and activity are shown by GitHub.</text>
<path d="M34 151h1172" stroke="{BORDER}" stroke-width="2"/><text x="34" y="184" fill="{TEXT}" font-size="15">Focus: Windows desktop software · automation · release engineering</text>'''
svg("profile-activity.svg", "GitHub profile activity", 1240, 220, body)


projects = [
    ("GrinchVault", "Windows desktop workspace", "Dashboard · installer · updates", "DESKTOP APP"),
    ("TaobaoJP", "Registration workflow", "Independently packaged tool", "TOOL"),
    ("RakutenJP", "Registration workflow", "Independently packaged tool", "TOOL"),
    ("Video Studio", "Desktop video workflow", "Captions · voice · music", "TOOL"),
]
body = f'<text x="28" y="40" fill="{TEXT}" font-size="22" font-weight="700">$ ls projects/</text>'
for i, (title, desc, sub, tag) in enumerate(projects):
    x = 22 + i * 300
    body += f'<rect x="{x}" y="58" width="282" height="178" rx="13" fill="{PANEL}" stroke="{BORDER}"/><rect x="{x+18}" y="78" width="10" height="10" rx="3" fill="{RED}"/><text x="{x+40}" y="91" fill="{TEXT}" font-size="18" font-weight="700">{escape(title)}</text><text x="{x+18}" y="126" fill="{TEXT}" font-size="14">{escape(desc)}</text><text x="{x+18}" y="151" fill="{MUTED}" font-size="13">{escape(sub)}</text><rect x="{x+18}" y="184" width="{min(148, 18+len(tag)*7)}" height="27" rx="7" fill="#35151a"/><text x="{x+29}" y="202" fill="{RED}" font-size="10" font-weight="700">{tag}</text>'
svg("projects.svg", "GrinchVault and independent tool packages", 1240, 260, body)


# Footer strip echoes the sample's pixel bar without claiming a fake push status.
body = f'<text x="32" y="43" fill="{TEXT}" font-size="21" font-weight="700">$ build_notes</text>'
for i in range(48):
    x = 34 + i * 24
    color = RED_DARK if i < 13 else RED if i < 35 else "#ff6975"
    body += f'<rect x="{x}" y="65" width="18" height="20" rx="4" fill="{color}"/>'
body += f'<text x="34" y="116" fill="{MUTED}" font-size="16">Installer reliability · separate tools · practical Windows software</text>'
svg("build-notes.svg", "Current focus", 1240, 142, body)
