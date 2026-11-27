import sys, html, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import CASES, ORDER

# Usage: python3 tools/build.py <output folder>   (run from the site folder with "." to rebuild in place)
OUT = sys.argv[1]
e = html.escape
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,200..600&family=IBM+Plex+Mono:wght@400&display=swap">')
NAV = [("work.html", "Work"), ("projects.html", "Projects"), ("rocketry.html", "Rocketry"), ("aviation.html", "Aviation")]
EMAIL = "lukedoney142@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/luke-doney-762349265"

ROCKET = '''<svg class="rk" viewBox="0 0 640 150" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Side profile of the two-stage rocket with fins and a motor in each stage">
            <path class="fill" d="M24 52 L24 80 L270 80 L270 52 Z"/>
            <path class="fill" d="M28 52 L84 52 L46 26 L16 26 Z"/>
            <path class="fill" d="M28 80 L84 80 L46 106 L16 106 Z"/>
            <rect class="motor" x="30" y="56" width="150" height="20"/>
            <path class="fill" d="M270 54 L300 56 L300 76 L270 78 Z"/>
            <path class="fill" d="M300 56 L520 56 L520 76 L300 76 Z"/>
            <path class="fill" d="M304 56 L346 56 L318 37 L296 37 Z"/>
            <path class="fill" d="M304 76 L346 76 L318 95 L296 95 Z"/>
            <rect class="motor" x="306" y="59" width="120" height="14"/>
            <path class="fill" d="M520 56 Q600 58 630 66 Q600 74 520 76 Z"/>
            <text class="k" x="100" y="44">PRO75</text>
            <text class="k" x="360" y="48">PRO54</text>
            <text x="30" y="126">STAGE 1 · BOOSTER</text>
            <text x="306" y="126">STAGE 2 · SUSTAINER</text>
            <path class="dim" d="M6 140 L630 140"/>
            <text x="444" y="134">APOGEE 35,000 FT · MACH 1.7</text>
          </svg>'''

def visual(key, cls="visual"):
    v = CASES[key]["visual"]
    if v == "rocket":
        return f'<div class="{cls} draw">{ROCKET}</div>'
    if v == "chrima":
        return f'<div class="{cls}"><img src="assets/img/trackit-scan.jpg" alt="Meshed TrackIt scan of a welded fixture, separated cleanly from the table" width="1600" height="686" loading="lazy"></div>'
    if v == "f150":
        return f'<div class="{cls}"><img src="assets/img/f150-finished.jpg" alt="The finished 1992 Ford F-150 at sunset" width="1242" height="932" loading="lazy"></div>'
    if v == "robotweld":
        return f'<div class="{cls}"><img src="assets/img/robot-weld.jpg" alt="Close-up of a robotic weld bead on steel tube" width="1050" height="1400" loading="lazy" style="object-position: 50% 55%"></div>'
    if v == "conrad":
        return f'<div class="{cls} type" aria-hidden="true"><div><strong class="wide">Conrad</strong><span class="label">AI assistant · self check-in</span></div></div>'
    if v == "milton":
        return (f'<div class="{cls} mil" aria-hidden="true">'
                '<svg class="rink" viewBox="0 0 800 340" preserveAspectRatio="xMidYMid slice"><rect x="40" y="30" width="720" height="280" rx="120"/>'
                '<path d="M400 30 V310 M260 30 V310 M540 30 V310"/><circle cx="400" cy="170" r="54"/><circle cx="400" cy="170" r="4"/></svg>'
                '<div class="mil-in"><span class="label">Founded 2023 · Milton, Ontario</span><strong>Milton Ivy League</strong></div>'
                '<span class="mil-conrad"><i></i>Conrad</span></div>')

def case_visual(key):
    if CASES[key]["visual"] == "robotweld":
        return ('<div class="case-visual visual clip" style="aspect-ratio: 4 / 5; max-width: 560px"><video style="object-position: 50% 30%" src="assets/video/robot-cell.mp4" poster="assets/img/robot-poster.jpg" '
                'controls muted playsinline preload="metadata" aria-label="Video of the upgraded FANUC robot welding on the fixture table"></video></div>')
    return visual(key, "case-visual visual")

EXTRA = {
"rocketry": '''<div class="caps three rk-motors">
        <div><h3 class="label">Booster · Pro75 M2245</h3><ul><li>9,977 N·s total impulse</li><li>2,326 N average, 3,357 N peak thrust</li><li>4.3 s burn</li><li>8.18 kg loaded, 5.07 kg propellant</li><li>75 × 1,025 mm</li></ul></div>
        <div><h3 class="label">Sustainer · Pro54 L265</h3><ul><li>2,645 N·s total impulse</li><li>267 N average, 471 N peak thrust</li><li>9.9 s burn, Mellow propellant</li><li>2.48 kg loaded, 1.60 kg propellant</li><li>54 × 649 mm</li></ul></div>
        <div><h3 class="label">Vehicle total</h3><ul><li>12,622 N·s, N class</li><li>79% booster, 21% sustainer</li><li>10.66 kg motor mass at liftoff</li><li>6.68 kg propellant</li></ul></div>
      </div>
      <div class="pillars rows rk-mount">
        <div><span class="label" data-n="01">Main load path</span><p>Thrust goes into the fuselage base: the motor casing lip bears on the aft end of the fuselage.</p></div>
        <div><span class="label" data-n="02">Positioning ring</span><p>A ring pinned and epoxied through the fuselage sidewall locates the bulkhead, which is epoxied under it. Cesaroni's aluminum mounting disk bolts to the bulkhead with three bolts, and the motor threads onto its boss.</p></div>
        <div><span class="label" data-n="03">Backup load path</span><p>If the motor pushes forward, load runs disk, bolts, bulkhead, bond, ring, pins, fuselage. Sized for the worst case of the full 3,357 N peak on the ring: 2 × 3,357 N ≈ 6,700 N at a factor of safety of 2.</p></div>
        <div><span class="label" data-n="04">Build and test</span><p>Bulkhead disk ordered through SendCutSend, bolt holes drilled on the HPL CNC machine, then a dry fit to confirm dimensions before pin holes are drilled with a pilot-hole jig. Ring and pin load tests and a process check on a test section follow the break.</p></div>
      </div>
      <div class="rk-figs">
        <figure class="mt-fig mt-sec"><div class="mt-sc"><svg class="mt" viewBox="0 0 570 620" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Section view of the booster motor mount: positioning ring pinned through the fuselage wall, bulkhead epoxied under it, Cesaroni aluminum mounting disk bolted to the bulkhead, and the Pro75 motor case threaded onto the disk's boss. Thrust bears on the fuselage base through the casing lip.">
<defs><pattern id="mt-hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="6"/></pattern>
<marker id="mt-arr" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z"/></marker></defs>
<g transform="translate(-60 0)">
<path class="ax" d="M100 150 V64" marker-end="url(#mt-arr)"/><text class="n dim" x="112" y="70">FWD</text>
<rect class="wall" x="230" y="40" width="6" height="420"/><rect class="wall" x="364" y="40" width="6" height="420"/>
<rect class="case" x="238" y="214" width="124" height="306"/>
<text class="n" x="300" y="362" text-anchor="middle">PRO75 6GXL</text><text class="s" x="300" y="380" text-anchor="middle">motor case</text>
<rect class="lip" x="222" y="520" width="156" height="18"/>
<rect class="bulk" x="236" y="140" width="128" height="22"/>
<rect class="disk" x="250" y="162" width="100" height="14"/>
<rect class="disk boss" x="280" y="176" width="40" height="38"/>
<rect class="ring" x="236" y="110" width="12" height="30"/><rect class="ring" x="352" y="110" width="12" height="30"/>
<rect class="pin" x="230" y="122" width="18" height="5"/><rect class="pin" x="352" y="122" width="18" height="5"/>
<rect class="hw" x="267" y="124" width="6" height="68"/><rect class="hw" x="262" y="127" width="16" height="10"/><rect class="wsh" x="261" y="137" width="18" height="3"/><rect class="wsh" x="261" y="176" width="18" height="3"/><rect class="hw" x="262" y="179" width="16" height="10"/><rect class="hw" x="327" y="124" width="6" height="68"/><rect class="hw" x="322" y="127" width="16" height="10"/><rect class="wsh" x="321" y="137" width="18" height="3"/><rect class="wsh" x="321" y="176" width="18" height="3"/><rect class="hw" x="322" y="179" width="16" height="10"/>
<path class="thr" d="M246 604 V550" marker-end="url(#mt-arr)"/><path class="thr" d="M354 604 V550" marker-end="url(#mt-arr)"/>
<text class="n k" x="300" y="590" text-anchor="middle">THRUST</text>
<path class="ld" d="M364 116 H392 L404 66"/><text class="n" x="410" y="70">POSITIONING RING</text><text class="s" x="410" y="89">pinned + epoxied to sidewall</text><path class="ld" d="M370 124.5 H392 L404 110"/><text class="n" x="410" y="114">PINS ×3</text><text class="s" x="410" y="133">through the wall, cut flush</text><path class="ld" d="M364 151 H392 L404 154"/><text class="n" x="410" y="158">BULKHEAD</text><text class="s" x="410" y="177">epoxied under the ring</text><path class="ld" d="M350 169 H392 L404 198"/><text class="n" x="410" y="202">MOUNTING DISK</text><text class="s" x="410" y="221">Cesaroni aluminum</text><path class="ld" d="M320 200 H392 L404 242"/><text class="n" x="410" y="246">THREADED BOSS</text><text class="s" x="410" y="265">motor threads onto it</text><path class="ld" d="M378 529 H392 L404 520"/><text class="n" x="410" y="524">MAIN LOAD PATH</text><text class="s" x="410" y="543">casing lip on fuselage base</text><path class="ld" d="M262 184 H218 L206 196"/><text class="n" x="200" y="200" text-anchor="end">BOLTS ×3</text><text class="s" x="200" y="219" text-anchor="end">washers, 2 nuts each</text><path class="ld" d="M230 330 H206"/><text class="n" x="200" y="334" text-anchor="end">FUSELAGE</text>
</g></svg></div><figcaption class="label">Booster motor mount · section · not to scale</figcaption></figure>
        <figure class="mt-fig mt-exp"><div class="mt-sc"><svg class="mt" viewBox="0 0 640 460" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Exploded 3D view, nose up: positioning ring and pins, bulkhead disk, Cesaroni aluminum mounting disk with threaded boss, and the bolts, washers and nuts.">
<image href="assets/img/booster-motor-mount-exploded.png" x="20" y="20" width="376.4" height="420"/>
<path class="ld" d="M311.9 99.9 H404"/><text class="n" x="412" y="104">POSITIONING RING</text><text class="s" x="412" y="123">pinned + epoxied to fuselage</text><path class="ld" d="M316.5 182.5 H404"/><text class="n" x="412" y="186">BULKHEAD DISK</text><text class="s" x="412" y="205">epoxied under ring · SendCutSend</text><path class="ld" d="M298.2 269.7 H404"/><text class="n" x="412" y="274">MOUNTING DISK</text><text class="s" x="412" y="293">Cesaroni part · threaded boss</text><path class="ld" d="M233.0 379.9 H404"/><text class="n" x="412" y="384">BOLTS, WASHERS, NUTS</text><text class="s" x="412" y="403">2 nuts per bolt · pins flush</text>
</svg></div><figcaption class="label">Exploded view · nose up · shapes illustrative, dimensions not final</figcaption></figure>
        <figure class="mt-fig mt-top"><div class="mt-sc"><svg class="mt" viewBox="0 0 560 400" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Top view of the positioning ring inside the fuselage, held by three pins through the wall, with the bulkhead below it.">
<circle class="wallc" cx="190" cy="200" r="150"/>
<circle class="bulk" cx="190" cy="200" r="132"/>
<circle class="ringc" cx="190" cy="200" r="139"/>
<line class="pinl" x1="80.9" y1="137.0" x2="56.6" y2="123.0"/><line class="pinl" x1="299.1" y1="137.0" x2="323.4" y2="123.0"/><line class="pinl" x1="190.0" y1="326.0" x2="190.0" y2="354.0"/>
<text class="n" x="190" y="198" text-anchor="middle">BULKHEAD</text><text class="s" x="190" y="216" text-anchor="middle">below the ring</text>
<path class="ld" d="M267.0 66.6 H352 L364 66"/><text class="n" x="370" y="70">FUSELAGE</text><path class="ld" d="M323.4 123.0 H352 L364 130"/><text class="n" x="370" y="134">PINS ×3</text><text class="s" x="370" y="153">epoxied, cut flush</text><path class="ld" d="M324.3 236.0 H352 L364 240"/><text class="n" x="370" y="244">POSITIONING RING</text><text class="s" x="370" y="263">pinned + epoxied</text>
</svg></div><figcaption class="label">Positioning ring · top view · not to scale</figcaption></figure>
      </div>''',
"chrima": '''<div class="thumbs">
        <img src="assets/img/trackit-laser.jpg" alt="TrackIt scanner projecting laser lines onto a steel part" width="1050" height="1400" loading="lazy">
        <img src="assets/img/trackit-pins.jpg" alt="Steel part resting on reflective support pins" width="1400" height="1050" loading="lazy">
        <img src="assets/img/trackit-tripod.jpg" alt="Revopoint TrackIt optical tracker on a tripod" width="1050" height="1400" loading="lazy">
        <img src="assets/img/trackit-scanner.jpg" alt="Handheld TrackIt scanner head with reflective targets" width="1400" height="1050" loading="lazy" style="object-position: 20% 50%">
        <img src="assets/img/welding.jpg" alt="Luke welding steel T-joint test pieces" width="1240" height="1204" loading="lazy">
      </div>
      <div class="case-visual visual clip" style="aspect-ratio: 16 / 9; margin-top: 32px"><video src="assets/video/trackit-metrology.mp4" poster="assets/img/trackit-poster.jpg" controls muted playsinline preload="metadata" aria-label="Video of the TrackIt metrology station"></video></div>''',
"robotweld": '''<div class="thumbs">
        <img src="assets/img/robot-parts.jpg" alt="Welded frames and fixtures staged on the Chrima shop floor" width="1050" height="1400" loading="lazy">
      </div>''',
"f150": '''<div class="thumbs">
        <img src="assets/img/f150-brakes.jpg" alt="Front brake rebuild with new rotor and caliper" width="1050" height="1400" loading="lazy">
        <img src="assets/img/f150-engine.jpg" alt="Engine bay of the 300 inline-six" width="1400" height="1050" loading="lazy">
        <img src="assets/img/f150-primer.jpg" alt="The F-150 in primer during bodywork" width="1050" height="1400" loading="lazy">
      </div>''',
}

def page(fn, title, desc, body):
    nav = "\n".join(f'      <li><a href="{u}"{" aria-current=\"page\"" if u == fn else ""}>{t}</a></li>' for u, t in NAV)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{desc}">
{FONTS}
<link rel="stylesheet" href="style.css">
</head>
<body>

<nav class="nav" aria-label="Site">
  <div class="wrap">
    <a class="mark" href="index.html">Luke Doney</a>
    <ul>
{nav}
      <li><a href="index.html#contact">Contact</a></li>
    </ul>
  </div>
</nav>
{body}
<footer>
  <div class="wrap"><span class="label">© 2026 Luke Doney</span><span class="label">Halifax, NS · Milton, ON</span></div>
</footer>
</body>
</html>
'''

def ul(xs):
    return "<ul>" + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul>"

def case(key):
    c = CASES[key]
    return f'''
  <article class="case" id="{key}">
    <div class="wrap">
      {case_visual(key)}
      <header class="case-head">
        <h2>{e(c["title"])}</h2>
        <div class="case-meta"><span class="label">{e(c["org"])}</span><span class="label">{e(c["role"])}</span><span class="label">{e(c["dates"])}</span></div>
      </header>
      <dl class="spec">
        <div><dt><span class="label" data-n="01">{c.get("first", "Problem")}</span></dt><dd>{e(c["problem"])}</dd></div>
        <div><dt><span class="label" data-n="02">Constraints</span></dt><dd>{ul(c["constraints"])}</dd></div>
        <div><dt><span class="label" data-n="03">Solution</span></dt><dd>{ul(c["solution"])}</dd></div>
        <div class="result"><dt><span class="label" data-n="04">Result</span></dt><dd>{e(c["result"])}</dd></div>
      </dl>
      {EXTRA.get(key, "")}
    </div>
  </article>'''

def sub(fn, title, eyebrow, keys, extra=""):
    body = f'''
<main>
<header class="page-head">
  <div class="wrap">
    <span class="label">{eyebrow}</span>
    <h1 class="wide">{title}</h1>
  </div>
</header>
{"".join(case(k) for k in keys)}
{extra}
</main>
'''
    open(f"{OUT}/{fn}", "w").write(page(fn, f"{title} · Luke Doney", f"Luke Doney: {title.lower()}.", body))

sub("work.html", "Work", "Experience", ["robotweld", "chrima", "milton"])
sub("projects.html", "Projects", "Independent work", ["f150"])
creds = '''
<section id="flight" class="flush">
  <div class="wrap">
    <div class="case-visual visual clip" style="aspect-ratio: 16 / 9; max-width: none"><img src="assets/img/landing.jpg" alt="Luke on final approach, seen from the back seat of a Cessna" width="1600" height="900" style="width: 100%; height: 100%; object-fit: cover"></div>
    <p class="intro lede">Commercial pilot since August 2026, trained through a three-year aviation diploma at Fanshawe College. Every flight starts with a structured assessment of the weather, the aircraft and the pilot.</p>
    <div class="caps three quals">
      <div><h3 class="label">Licences &amp; ratings</h3><ul><li>Commercial Pilot Licence, Aug 2026</li><li>Night Rating, Nov 2024</li><li>Radio Operator's Certificate</li><li>Category 1 Medical</li></ul></div>
      <div><h3 class="label">Training</h3><ul><li>Advanced Diploma, Commercial Flight &amp; Aviation</li><li>Fanshawe College, 2021–2024</li><li>220 hours total time</li></ul></div>
      <div><h3 class="label">Aircraft flown</h3><ul><li>Cessna 172</li><li>Diamond DA20</li><li>Piper PA-34 Seneca</li></ul></div>
    </div>
  </div>
</section>

<section id="approach">
  <div class="wrap">
    <div class="sec-head"><h2 class="wide">Airmanship</h2></div>
    <div class="pillars rows">
      <div><span class="label" data-n="01">Planning</span><p>Every flight is planned before engine start: route, weather, NOTAMs, fuel, weight and balance, and aircraft performance for the day's conditions.</p></div>
      <div><span class="label" data-n="02">Risk assessment</span><p>Hazards are weighed before and during each flight, from weather and terrain to fatigue and aircraft condition, against set personal minimums for a clear go or no-go decision.</p></div>
      <div><span class="label" data-n="03">Safe practice</span><p>Checklists, standard procedures and clear radio calls on every flight, grounded in safety management systems and human factors training.</p></div>
      <div><span class="label" data-n="04">Efficient operations</span><p>Safe flying and efficient flying go together: short, direct routes planned around winds aloft and airspace, cruise power and mixture set for conservative fuel use, and no wasted time on the ground or in the air.</p></div>
      <div><span class="label" data-n="05">Systems knowledge</span><p>The aircraft is understood as one integrated unit: how the engine, fuel, electrical, flight controls and avionics depend on each other, so an abnormal indication can be traced to its cause.</p></div>
      <div><span class="label" data-n="06">Skill</span><p>220 hours including night flying, building to a Commercial Pilot Licence: precise handling, navigation and decision-making under workload.</p></div>
  </div>
</section>

<section id="path">
  <div class="wrap">
    <div class="sec-head"><h2 class="wide">Training path</h2></div>
    <ol class="path">
      <li><span class="label">2021 – 2024</span><div><h3>Advanced Diploma, Commercial Flight &amp; Aviation</h3><p>Fanshawe College, London, ON. Flight training alongside aviation theory, human factors and safety management.</p></div></li>
      <li><span class="label">Mar 2022</span><div><h3>Private Pilot Licence</h3><p>First licence, alongside the Radio Operator's Certificate.</p></div></li>
      <li><span class="label">Nov 2024</span><div><h3>Night Rating</h3><p>Night VFR operations.</p></div></li>
      <li><span class="label">Aug 2026</span><div><h3>Commercial Pilot Licence</h3><p>220 hours total time, with a Category 1 medical.</p></div></li>
    </ol>
  </div>
</section>
'''
sub("rocketry.html", "Rocketry", "Propulsion", ["rocketry"])
sub("aviation.html", "Aviation", "Flight", [], creds)

panels = "\n".join(f'''      <a class="panel" href="{CASES[k]["page"]}.html#{k}">
        {visual(k)}
        <div class="panel-cap"><span class="label">{i:02d}</span><div><h3>{e(CASES[k]["title"])}</h3><span class="label">{e(CASES[k]["org"])}</span></div><span class="go" aria-hidden="true">&rarr;</span></div>
      </a>''' for i, k in enumerate(ORDER, 1))

home = f'''
<header class="hero" id="top">
  <svg class="trajectory" viewBox="0 0 1200 520" preserveAspectRatio="none" aria-hidden="true" focusable="false">
    <path class="arc" d="M520 560 C 620 300, 730 70, 860 70 C 990 70, 1140 220, 1240 360"/>
  </svg>
  <div class="apex" aria-hidden="true"><span class="label">35,000 ft</span></div>
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <span class="label">Electrical Engineering · Dalhousie University</span>
        <h1 class="wide"><span>Luke</span><span>Doney</span></h1>
        <p class="intro">Electrical engineering student and <b>commercial pilot</b>. <b>Lead propulsion engineer</b> on Dalhousie's two-stage rocketry team, with industry experience in robotic welding and optical metrology.</p>
        <div class="hero-foot">
          <a class="textlink" href="#work">Selected work</a>
          <span class="label avail">Available for Summer 2027 internships</span>
        </div>
      </div>
      <figure class="portrait">
        <img src="assets/img/headshot.jpg" alt="Portrait of Luke Doney" width="800" height="1000">
      </figure>
    </div>
  </div>
</header>

<main>
<section id="work">
  <div class="wrap">
    <div class="sec-head"><h2 class="wide">Selected work</h2><span class="label">2023 – 2026</span></div>
    <div class="panels">
{panels}
    </div>
  </div>
</section>

<section id="capabilities">
  <div class="wrap">
    <div class="sec-head"><h2 class="wide">Capabilities</h2></div>
    <div class="caps">
      <div><h3 class="label">Design</h3><ul><li>Onshape</li><li>SolidWorks</li><li>Fusion 360</li><li>Fixture design</li></ul></div>
      <div><h3 class="label">Manufacturing</h3><ul><li>Optical metrology</li><li>Weld inspection</li><li>SOPs and training</li><li>3D printing</li></ul></div>
      <div><h3 class="label">Software</h3><ul><li>C</li><li>C++</li><li>AI assistants</li><li>Raspberry Pi</li></ul></div>
      <div><h3 class="label">Aviation</h3><ul><li>Commercial Pilot Licence, Aug 2026</li><li>Safety management systems</li><li>Human factors</li></ul></div>
    </div>
  </div>
</section>

<section id="contact">
  <div class="wrap">
    <div class="sec-head"><h2 class="wide">Contact</h2></div>
    <a class="contact-mail" href="mailto:{EMAIL}">{EMAIL}</a>
    <div class="contact-row">
      <a class="textlink" href="tel:+13657786181">+1 (365) 778-6181</a>
      <a class="textlink" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
    </div>
  </div>
</section>
</main>
'''
open(f"{OUT}/index.html", "w").write(page("index.html", "Luke Doney", "Luke Doney: electrical engineering student at Dalhousie, commercial pilot and lead propulsion engineer.", home))
print("built")
