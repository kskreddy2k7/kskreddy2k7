from pathlib import Path
from textwrap import wrap
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

LIGHT = {
    "bg": "#F8F7F4",
    "panel": "#F1EEE8",
    "ink": "#242321",
    "muted": "#77716B",
    "line": "#D8D2C8",
    "accent": "#D9773B",
    "soft": "#E9A36D",
    "white": "#FFFFFF",
}
DARK = {
    "bg": "#242321",
    "panel": "#302E2B",
    "ink": "#F8F7F4",
    "muted": "#B8B1A8",
    "line": "#4B4742",
    "accent": "#E9A36D",
    "soft": "#D9773B",
    "white": "#373431",
}
FONT = "Inter, Segoe UI, Arial, sans-serif"


def svg(name, title, description, body, width, height, palette):
    source = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title>
<desc id="desc">{escape(description)}</desc>
<rect width="{width}" height="{height}" fill="{palette["bg"]}"/>
{body}
</svg>
'''
    suffix = "-dark" if palette is DARK else ""
    (ASSETS / f"{name}{suffix}.svg").write_text(source, encoding="utf-8")


def text(x, y, value, size, color, weight=400, spacing=0):
    return (
        f'<text x="{x}" y="{y}" fill="{color}" font-family="{FONT}" '
        f'font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}">'
        f'{escape(value)}</text>'
    )


def wrapped_text(x, y, value, width, size, color, weight=400, line_height=21):
    lines = wrap(value, width=width, break_long_words=False)
    tspans = "".join(
        f'<tspan x="{x}" dy="{0 if index == 0 else line_height}">{escape(line)}</tspan>'
        for index, line in enumerate(lines)
    )
    return (
        f'<text x="{x}" y="{y}" fill="{color}" font-family="{FONT}" '
        f'font-size="{size}" font-weight="{weight}">{tspans}</text>'
    )


def hero(p):
    body = f'''
<path d="M1010 0h430v420h-430c88-98 92-230 0-420Z" fill="{p["panel"]}"/>
<path d="M1110 0c-47 99-37 241 18 420M1200 0c-34 96-26 244 20 420M1290 0c-20 98-16 243 20 420" fill="none" stroke="{p["line"]}" stroke-width="1"/>
<path d="M980 68c80-55 184-55 264 0s184 55 264 0M970 98c84-58 192-58 276 0s192 58 276 0" fill="none" stroke="{p["line"]}" stroke-width="1"/>
<circle cx="1192" cy="210" r="118" fill="none" stroke="{p["line"]}" stroke-width="1"/>
<circle cx="1192" cy="210" r="83" fill="none" stroke="{p["line"]}" stroke-width="1"/>
<circle cx="1192" cy="210" r="6" fill="{p["accent"]}"/>
<path d="M1074 210h236M1192 92v236" stroke="{p["line"]}" stroke-width="1"/>
<path d="M1060 321h246" stroke="{p["accent"]}" stroke-width="3"/>
<circle cx="1306" cy="321" r="4" fill="{p["accent"]}"/>
<path d="M84 67h38M84 67v38M1356 355h-38M1356 355v-38" fill="none" stroke="{p["accent"]}" stroke-width="2"/>
{text(92, 113, "KSKR / ENGINEERING NOTES", 14, p["muted"], 600, 2)}
{text(88, 207, "Kata Sai Kranthu", 53, p["ink"], 600, -1.6)}
{text(88, 269, "Reddy", 53, p["ink"], 600, -1.6)}
<rect x="91" y="292" width="44" height="4" rx="2" fill="{p["accent"]}"/>
{text(91, 333, "AI & MACHINE LEARNING STUDENT  /  FULL-STACK DEVELOPER", 14, p["muted"], 600, 1.1)}
{text(91, 359, "PRODUCT BUILDER", 14, p["muted"], 600, 1.1)}
{text(91, 396, "Understand the problem. Build the solution. Make it better.", 17, p["ink"], 400, 0)}
{text(1200, 379, "01  /  BUILD WITH INTENT", 11, p["muted"], 600, 1.5)}
'''
    return body


def section(name, label, title, p):
    body = f'''
{text(56, 44, label.upper(), 11, p["accent"], 700, 1.8)}
{text(56, 91, title, 30, p["ink"], 600, -0.5)}
<path d="M56 111h1328" stroke="{p["line"]}" stroke-width="1"/>
<path d="M56 111h74" stroke="{p["accent"]}" stroke-width="3"/>
<circle cx="1384" cy="111" r="3" fill="{p["accent"]}"/>
'''
    svg(name, title, f"{label}: {title}", body, 1440, 130, p)


PROJECTS = {
    "card-collegentra": {
        "title": "COLLEGENTRA",
        "eyebrow": "PERSONAL PROJECT  /  EDUCATION",
        "description": "A student-first platform for exploring colleges and courses, comparing options, and navigating decisions.",
        "tags": "PYTHON   FLASK   SQLITE   PANDAS",
        "art": "college",
    },
    "card-i2flow": {
        "title": "i2flow",
        "eyebrow": "PERSONAL PROJECT  /  PRODUCT STUDIO",
        "description": "A digital product and interactive platform for considered, modern web experiences.",
        "tags": "REACT   TYPESCRIPT   VITE   SUPABASE",
        "art": "flow",
    },
    "card-builderestate": {
        "title": "Builderestate",
        "eyebrow": "PERSONAL PROJECT  /  REAL ESTATE",
        "description": "A real-estate marketplace application with buyer and seller workflows.",
        "tags": "REACT   NODE.JS   EXPRESS   PRISMA   POSTGRESQL",
        "art": "estate",
    },
    "card-resume": {
        "title": "AI Resume Screening System",
        "eyebrow": "PERSONAL PROJECT  /  CAREER TOOLS",
        "description": "Resume analysis with ATS-style heuristics and job-description keyword matching; no claim of an integrated AI model.",
        "tags": "REACT   TYPESCRIPT   VITE",
        "art": "resume",
    },
    "card-srisai": {
        "title": "Sri Sai Traders",
        "eyebrow": "PERSONAL PROJECT  /  LOCAL BUSINESS",
        "description": "A responsive retail-business website with product information and WhatsApp-based ordering.",
        "tags": "HTML   CSS   JAVASCRIPT",
        "art": "shop",
    },
    "card-nizams": {
        "title": "Nizam's Royal Restaurant",
        "eyebrow": "PERSONAL PROJECT  /  DIGITAL EXPERIENCE",
        "description": "An interactive restaurant website with immersive visual storytelling and animation.",
        "tags": "REACT   TYPESCRIPT   VITE   THREE.JS",
        "art": "restaurant",
    },
    "card-pupppy": {
        "title": "PUPPPY",
        "eyebrow": "PERSONAL PROJECT  /  DESKTOP COMPANION",
        "description": "A Python and PySide6 desktop companion with interactive play, moods, routines, and customizable settings.",
        "tags": "PYTHON   PYSIDE6",
        "art": "puppy",
    },
    "card-cinebook": {
        "title": "CineBook",
        "eyebrow": "ACADEMIC PROJECT  /  DESKTOP APPLICATION",
        "description": "A Python desktop cinema-booking application built with Tkinter and SQLite.",
        "tags": "PYTHON   TKINTER   SQLITE",
        "art": "cinema",
    },
}


def project_art(kind, p):
    line, ink, muted, accent = p["line"], p["ink"], p["muted"], p["accent"]
    if kind == "college":
        return f'''
<circle cx="550" cy="171" r="80" fill="none" stroke="{line}" stroke-width="1.5"/>
<circle cx="550" cy="171" r="55" fill="none" stroke="{line}" stroke-width="1.5"/>
<path d="M493 149l57-30 57 30-57 29-57-29Zm15 13v28c22 17 62 17 84 0v-28M607 150v43" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linejoin="round"/>
<circle cx="607" cy="199" r="4" fill="{accent}"/>
<path d="M470 84h17M478 76v17M621 250h17M629 242v17" stroke="{accent}" stroke-width="2"/>
'''
    if kind == "flow":
        return f'''
<path d="M463 112h66c28 0 42 17 42 40v10c0 25 16 42 42 42h42" fill="none" stroke="{line}" stroke-width="14" stroke-linecap="round"/>
<path d="M463 112h66c28 0 42 17 42 40v10c0 25 16 42 42 42h42" fill="none" stroke="{ink}" stroke-width="2"/>
<circle cx="463" cy="112" r="13" fill="{p["panel"]}" stroke="{accent}" stroke-width="3"/>
<circle cx="613" cy="202" r="13" fill="{p["panel"]}" stroke="{accent}" stroke-width="3"/>
<path d="M479 229c24-24 47-24 70 0s47 24 70 0" fill="none" stroke="{muted}" stroke-width="1.5"/>
'''
    if kind == "estate":
        return f'''
<path d="M470 248V153l63-51 63 51v95M596 248v-72l39-31 39 31v72" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M490 248v-58h34v58m31 0v-57h22v57m43-1v-37h25v37" fill="none" stroke="{line}" stroke-width="2"/>
<path d="M453 249h237M533 102V78h31v49" fill="none" stroke="{accent}" stroke-width="2.5"/>
<circle cx="655" cy="110" r="14" fill="none" stroke="{line}" stroke-width="1.5"/>
'''
    if kind == "resume":
        return f'''
<path d="M490 86h105l44 43v127H490z" fill="{p["panel"]}" stroke="{line}" stroke-width="1.5"/>
<path d="M595 86v43h44M511 151h78M511 169h54M511 200h93M511 218h64" fill="none" stroke="{muted}" stroke-width="2"/>
<path d="M511 185h68" stroke="{accent}" stroke-width="4" stroke-linecap="round"/>
<circle cx="618" cy="209" r="16" fill="none" stroke="{accent}" stroke-width="2"/>
<path d="m611 209 5 5 10-12" fill="none" stroke="{accent}" stroke-width="2"/>
'''
    if kind == "shop":
        return f'''
<path d="M480 145h175v104H480zM468 145l18-43h161l19 43" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M469 145c0 18 26 18 26 0 0 18 27 18 27 0 0 18 27 18 27 0 0 18 27 18 27 0 0 18 27 18 27 0 0 18 26 18 26 0" fill="none" stroke="{accent}" stroke-width="3"/>
<path d="M502 177h44v72h-44zM563 181h72M563 199h54" fill="none" stroke="{line}" stroke-width="2"/>
'''
    if kind == "restaurant":
        return f'''
<path d="M487 248V153c0-57 37-91 81-91s81 34 81 91v95M470 248h196" fill="none" stroke="{ink}" stroke-width="2.2"/>
<path d="M507 248v-74c0-43 25-71 61-71s61 28 61 71v74" fill="none" stroke="{line}" stroke-width="2"/>
<path d="M531 248v-49c0-26 15-42 37-42s37 16 37 42v49" fill="none" stroke="{accent}" stroke-width="2.5"/>
<circle cx="568" cy="126" r="5" fill="{accent}"/>
'''
    if kind == "puppy":
        return f'''
<path d="M492 161c0-26 20-45 47-45 19 0 34 10 42 25l26-11c14-6 28 4 25 18l-7 32c14 17 21 38 18 61h-34l-8-22h-77l-8 22h-34c-3-31 2-59 10-80Z" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M519 132c-17-24-36-16-31 7l12 28M600 140c12-23 32-19 29 4l-10 23" fill="none" stroke="{line}" stroke-width="4" stroke-linecap="round"/>
<circle cx="536" cy="163" r="3.5" fill="{accent}"/><circle cx="579" cy="163" r="3.5" fill="{accent}"/>
<path d="M549 178q9 8 18 0m-9 0v9m-12 0q12 11 24 0" fill="none" stroke="{muted}" stroke-width="1.8"/>
<path d="M484 224h-18m190 0h18" stroke="{accent}" stroke-width="2"/>
'''
    return f'''
<path d="M482 107h174v96H482zM503 225h132" fill="none" stroke="{ink}" stroke-width="2"/>
<path d="M513 126h112v57H513z" fill="{p["panel"]}" stroke="{line}" stroke-width="1.5"/>
<path d="M526 139h88v30h-88z" fill="none" stroke="{accent}" stroke-width="2"/>
<path d="M487 221v25m36-25v25m36-25v25m36-25v25m36-25v25" stroke="{muted}" stroke-width="2"/>
<path d="M547 198v18m44-18v18" stroke="{ink}" stroke-width="2"/>
'''


def project_card(name, project, p):
    body = f'''
<rect x="0.5" y="0.5" width="699" height="319" rx="18" fill="{p["bg"]}" stroke="{p["line"]}"/>
<path d="M452 1h229a18 18 0 0 1 18 18v282a18 18 0 0 1-18 18H452c35-72 35-246 0-318Z" fill="{p["panel"]}"/>
{text(30, 42, project["eyebrow"], 10, p["accent"], 700, 1.25)}
{text(30, 93, project["title"], 27, p["ink"], 600, -0.35)}
{wrapped_text(30, 119, project["description"], 49, 13, p["muted"], line_height=19)}
<path d="M30 222h380" stroke="{p["line"]}" stroke-width="1"/>
{text(30, 252, project["tags"], 10, p["muted"], 600, 0.7)}
<path d="M30 282h34" stroke="{p["accent"]}" stroke-width="3"/>
<circle cx="68" cy="282" r="3" fill="{p["accent"]}"/>
{project_art(project["art"], p)}
'''
    svg(
        name,
        project["title"],
        f'{project["title"]}: {project["description"]} Technologies: {project["tags"].replace("   ", ", ")}.',
        body,
        700,
        320,
        p,
    )


def capability(name, number, title, description, icon, p):
    icons = {
        "intelligence": f'''
<circle cx="492" cy="132" r="55" fill="none" stroke="{p["line"]}" stroke-width="1.5"/>
<circle cx="492" cy="132" r="28" fill="none" stroke="{p["ink"]}" stroke-width="2"/>
<path d="M492 83v21m0 56v21m-49-49h21m56 0h21m-84-35 15 15m40 40 15 15m0-70-15 15m-40 40-15 15" stroke="{p["accent"]}" stroke-width="2"/>
<circle cx="492" cy="132" r="5" fill="{p["accent"]}"/>
''',
        "product": f'''
<rect x="443" y="85" width="98" height="94" rx="10" fill="none" stroke="{p["ink"]}" stroke-width="2"/>
<path d="M443 110h98M458 98h3m12 0h3m-30 30h43m-43 14h58m-58 14h34" stroke="{p["line"]}" stroke-width="2"/>
<path d="m520 149 13 13 24-29" fill="none" stroke="{p["accent"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
''',
        "experience": f'''
<path d="M446 159c24-47 47-70 70-70s46 23 70 70" fill="none" stroke="{p["line"]}" stroke-width="2"/>
<path d="M446 159h140M460 159v25m112-25v25" stroke="{p["ink"]}" stroke-width="2"/>
<path d="M466 142c19-20 38-20 57 0s38 20 57 0" fill="none" stroke="{p["accent"]}" stroke-width="3"/>
<circle cx="523" cy="116" r="6" fill="{p["accent"]}"/>
''',
    }[icon]
    body = f'''
<rect x="1" y="1" width="638" height="238" rx="16" fill="{p["bg"]}" stroke="{p["line"]}"/>
<rect x="25" y="26" width="38" height="3" rx="1.5" fill="{p["accent"]}"/>
{text(25, 59, number, 10, p["muted"], 700, 1.2)}
{text(25, 103, title, 21, p["ink"], 600, -0.3)}
{wrapped_text(25, 131, description, 47, 13, p["muted"], line_height=20)}
{icons}
'''
    svg(name, title, description, body, 640, 240, p)


def portfolio(p):
    body = f'''
<rect x="1" y="1" width="1438" height="318" rx="18" fill="{p["bg"]}" stroke="{p["line"]}"/>
<path d="M1000 2h420a18 18 0 0 1 18 18v280a18 18 0 0 1-18 18h-420c70-90 70-220 0-316Z" fill="{p["panel"]}"/>
{text(50, 59, "CURRENT PORTFOLIO  /  LIVE", 11, p["accent"], 700, 1.5)}
{text(50, 119, "Kranthu AI Portfolio", 34, p["ink"], 600, -0.6)}
{text(50, 160, "A dedicated home for my work across AI, software, and product building.", 16, p["muted"], 400)}
<path d="M51 211h440" stroke="{p["line"]}" stroke-width="1"/>
{text(50, 247, "LIVE EXPERIENCE  +  SOURCE REPOSITORY", 10, p["muted"], 700, 1.2)}
<path d="M1100 85h176v150h-176z" fill="none" stroke="{p["line"]}" stroke-width="2"/>
<path d="M1100 111h176M1120 100h3m15 0h3" stroke="{p["line"]}" stroke-width="2"/>
<circle cx="1188" cy="172" r="37" fill="none" stroke="{p["accent"]}" stroke-width="2"/>
<circle cx="1188" cy="172" r="22" fill="none" stroke="{p["ink"]}" stroke-width="1.5"/>
<path d="M1188 135v74m-37-37h74m-63-26 52 52m0-52-52 52" stroke="{p["line"]}" stroke-width="1"/>
<circle cx="1188" cy="172" r="5" fill="{p["accent"]}"/>
{text(1095, 270, "PORTFOLIO / 2026", 10, p["muted"], 600, 1.2)}
'''
    svg(
        "portfolio-showcase",
        "Current portfolio: Kranthu AI Portfolio",
        "A visual feature panel for the current live portfolio and its separate source repository.",
        body,
        1440,
        320,
        p,
    )


def philosophy(p):
    body = f'''
<rect x="1" y="1" width="1438" height="238" rx="18" fill="{p["panel"]}" stroke="{p["line"]}"/>
<path d="M70 45v150" stroke="{p["accent"]}" stroke-width="4"/>
{text(104, 57, "A WORKING PRINCIPLE", 11, p["accent"], 700, 1.7)}
{text(101, 119, "Understand the problem.", 33, p["ink"], 500, -0.5)}
{text(101, 163, "Build the solution. Make it better.", 33, p["ink"], 500, -0.5)}
<circle cx="1290" cy="119" r="59" fill="none" stroke="{p["line"]}" stroke-width="1.5"/>
<circle cx="1290" cy="119" r="39" fill="none" stroke="{p["line"]}" stroke-width="1.5"/>
<path d="M1231 119h118M1290 60v118" stroke="{p["line"]}" stroke-width="1"/>
<circle cx="1290" cy="119" r="6" fill="{p["accent"]}"/>
<path d="M1300 69l42-22" stroke="{p["accent"]}" stroke-width="2"/>
'''
    svg(
        "developer-philosophy",
        "Developer philosophy",
        "Understand the problem. Build the solution. Make it better.",
        body,
        1440,
        240,
        p,
    )


def technology_stack(p):
    categories = [
        ("PROGRAMMING", "Python  /  Java  /  C  /  C++", "JavaScript  /  TypeScript"),
        ("FRONTEND", "React  /  HTML  /  CSS", "Tailwind CSS  /  Vite"),
        ("BACKEND", "Flask  /  Node.js  /  Express.js", "REST APIs"),
        ("AI & DATA", "Machine Learning  /  Scikit-learn", "Pandas  /  NumPy"),
        ("DATABASES", "SQLite  /  PostgreSQL", "Firebase  /  Supabase"),
        ("TOOLS", "Git  /  GitHub  /  VS Code", "Android Studio  /  Netlify  /  Vercel"),
    ]
    panels = []
    for index, (category, first, second) in enumerate(categories):
        column, row = index % 3, index // 3
        x, y = 44 + column * 456, 16 + row * 174
        panels.append(
            f'''
<rect x="{x}" y="{y}" width="432" height="154" rx="14" fill="{p["bg"]}" stroke="{p["line"]}"/>
<rect x="{x + 22}" y="{y + 22}" width="28" height="28" rx="7" fill="{p["panel"]}" stroke="{p["line"]}"/>
<path d="M{x + 29} {y + 36}h14m-7-7v14" stroke="{p["accent"]}" stroke-width="1.7"/>
{text(x + 65, y + 42, category, 11, p["ink"], 700, 1)}
<path d="M{x + 22} {y + 68}h388" stroke="{p["line"]}" stroke-width="1"/>
{text(x + 22, y + 101, first, 12, p["muted"], 500)}
{text(x + 22, y + 126, second, 12, p["muted"], 500)}
'''
        )
    body = "".join(panels)
    svg(
        "technology-stack",
        "Technology stack",
        "Six grouped areas: Programming, Frontend, Backend, AI and Data, Databases, and Tools, with their listed technologies.",
        body,
        1440,
        360,
        p,
    )


def footer(p):
    body = f'''
<path d="M58 31h1324" stroke="{p["line"]}" stroke-width="1"/>
<path d="M58 31h58" stroke="{p["accent"]}" stroke-width="3"/>
{text(58, 91, "BUILD WITH PURPOSE.", 22, p["ink"], 600, 0.6)}
{text(58, 126, "ENGINEER WITH CURIOSITY.", 22, p["ink"], 600, 0.6)}
<circle cx="1326" cy="95" r="32" fill="none" stroke="{p["line"]}" stroke-width="1.5"/>
<circle cx="1326" cy="95" r="17" fill="none" stroke="{p["line"]}" stroke-width="1.5"/>
<circle cx="1326" cy="95" r="4" fill="{p["accent"]}"/>
<path d="M1294 95h64M1326 63v64" stroke="{p["line"]}" stroke-width="1"/>
'''
    svg(
        "footer",
        "Build with purpose. Engineer with curiosity.",
        "A quiet closing signature with the phrase: Build with purpose. Engineer with curiosity.",
        body,
        1440,
        160,
        p,
    )


def main():
    ASSETS.mkdir(exist_ok=True)
    for palette in (LIGHT, DARK):
        svg(
            "hero",
            "Kata Sai Kranthu Reddy — AI and Machine Learning student, full-stack developer, product builder",
            "Warm editorial hero with the developer name, professional roles, engineering tagline, and restrained geometric orange details.",
            hero(palette),
            1440,
            420,
            palette,
        )
        section("section-personal", "04 / Selected work", "Personal projects", palette)
        section("section-academic", "05 / Learning in practice", "Academic & collaborative work", palette)
        section("section-stack", "07 / Tools and foundations", "Technology stack", palette)
        section("section-connect", "10 / Open channels", "Connect", palette)
        for project_name, project in PROJECTS.items():
            project_card(project_name, project, palette)
        capability(
            "capability-intelligent-applications",
            "01 / REASON",
            "Intelligent Applications",
            "Exploring practical AI and data-informed software, from learning systems to useful product features.",
            "intelligence",
            palette,
        )
        capability(
            "capability-full-stack-products",
            "02 / ENGINEER",
            "Full-Stack Products",
            "Connecting responsive interfaces, application logic, APIs, and data into complete product experiences.",
            "product",
            palette,
        )
        capability(
            "capability-digital-experiences",
            "03 / DESIGN",
            "Digital Experiences",
            "Building clear, interactive interfaces that make software feel considered, approachable, and useful.",
            "experience",
            palette,
        )
        portfolio(palette)
        philosophy(palette)
        technology_stack(palette)
        footer(palette)


if __name__ == "__main__":
    main()
