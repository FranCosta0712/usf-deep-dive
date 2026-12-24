"""Build the field guide as standalone static HTML."""
from html import escape
from pathlib import Path
from sources import CAPTURE as C, COST as K, SOURCES

OUT = Path(__file__).parent / "dist"
NAV = [("index", "Overview"), ("problem", "The Problem"), ("engineering", "Engineering"),
       ("economics", "Economics"), ("educator-toolkit", "Educator Toolkit"), ("sources", "Sources")]

def external(url, label, extra=""):
    return f'<a href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer"{extra}>{label}</a>'

def cite(*keys):
    return '<span class="cite">(' + "; ".join(external(SOURCES[k][3], SOURCES[k][1]) for k in keys) + ')</span>'

def page(slug, label, title, intro, body, home=False):
    nav = "".join(f'<a href="{key}.html"' + (' aria-current="page"' if key == slug else '') + f'>{name}</a>' for key, name in NAV)
    header = "" if home else f'<header class="page-head"><div class="wrap"><p class="eyebrow">{label}</p><h1>{title}</h1><p class="lede">{intro}</p></div></header>'
    document = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | DEEP DIVE</title><meta name="description" content="{escape(intro, quote=True)}">
<meta property="og:title" content="{title} | DEEP DIVE"><meta property="og:description" content="{escape(intro, quote=True)}">
<meta property="og:type" content="website"><meta property="og:image" content="ballona.webp"><meta name="theme-color" content="#0b2035">
<link rel="icon" href="mark.svg" type="image/svg+xml"><link rel="stylesheet" href="style.css"><script src="guide.js" defer></script></head>
<body><a class="skip" href="#main">Skip to content</a>
<header class="mast"><div class="wrap mast-inner"><a class="brand" href="index.html"><img src="mark.svg" width="34" height="34" alt="">DEEP DIVE</a>
<nav aria-label="Main navigation">{nav}</nav></div></header>
<main id="main">{header}{body}</main>
<footer><div class="wrap foot"><div><strong>DEEP DIVE</strong><br>Engineering Solutions for Life Below Water</div>
<nav class="footer-links" aria-label="Footer navigation"><a href="sources.html">Research and sources</a><a href="sources.html#about-the-team">About the team</a></nav></div></footer></body></html>'''
    (OUT / (slug + ".html")).write_text(document, encoding="utf-8")

def section(title, content, style=""):
    return f'<section class="section {style}"><div class="wrap"><h2>{title}</h2>{content}</div></section>'

def pathway():
    return f'''<figure class="pathway">
    <ol><li><b>Streets</b><span>Rain washes loose litter off hard surfaces.</span></li>
    <li><b>Storm drains</b><span>Runoff enters grates and pipes.</span></li>
    <li><b>Ballona Creek</b><span>The channel carries debris downstream.</span></li>
    <li><b>Interception</b><span>Captured material goes to a local waste facility. Debris that escapes capture can continue to the Pacific.</span></li></ol>
    <figcaption>Conceptual pathway from streets to Santa Monica Bay. {cite("watershed", "epa", "pilot")}</figcaption></figure>'''

CAPTURE_LABEL = f'About {C["tons"]} U.S. tons'
CAPTURE_NOTE = f'{C["pounds"]} lb of trash and debris since {C["since"]}, reported {C["date"]}.'
PHOTO = "https://commons.wikimedia.org/wiki/File:Interceptor_Original_007.jpg"
INTRO = "Explore how engineering can intercept floating debris before it reaches the sea — and what it takes to make that solution work."
if (OUT / "ballona.webp").exists():
    photo = f'''<img src="ballona.webp" width="1280" height="960" alt="Interceptor 007 floating between the rock banks near the mouth of Ballona Creek">
    <figcaption>Interceptor 007 at Ballona Creek, December 2022. {external(PHOTO, "Photo by Motaykay")}, {external("https://creativecommons.org/licenses/by-sa/4.0/", "CC BY-SA 4.0")}. Resized and converted to WebP.</figcaption>'''
else:
    photo = f'<img src="channel.svg" alt="Conceptual illustration of a channel opening into coastal water"><figcaption>Original conceptual illustration. {external(PHOTO, "See a photograph of Interceptor 007")}.</figcaption>'

page("index", "", "Every ocean starts somewhere upstream.", INTRO, f'''
<section class="hero"><div class="wrap hero-grid"><div class="hero-copy"><p class="eyebrow">FIELD GUIDE FOR HIGH SCHOOL SCIENCE EDUCATORS</p>
<h1>Every ocean starts somewhere <em>upstream.</em></h1><p class="lede">{INTRO}</p>
<div class="actions"><a class="button" href="engineering.html">Explore the engineering</a><a class="button secondary" href="educator-toolkit.html">Use the educator toolkit</a></div></div>
<figure class="hero-photo">{photo}</figure></div><p class="wrap hero-art-note">Background illustration of urban runoff</p></section>
<section class="facts wrap" aria-label="Case study at a glance">
<div><span class="eyebrow">UN TARGET</span><strong>SDG 14.1</strong><p>Reduce marine pollution from land-based activities. {cite("un")}</p></div>
<div><span class="eyebrow">COUNTY-REPORTED CAPTURE</span><strong>{CAPTURE_LABEL}</strong><p>{CAPTURE_NOTE} Reported trash and debris, not plastic-only mass. {cite("update")}</p></div>
<div><span class="eyebrow">ESTIMATED ANNUAL OPERATIONS</span><strong>US${int(K["annual"].replace(",", "")) // 1000}K/year</strong><p>For operation and maintenance. Actual costs vary. {cite("faq")}</p></div></section>
{section("Follow the litter", pathway() + '<p><a href="problem.html">Explore the watershed and SDG 14.1</a></p>')}
''', home=True)

glossary = [
    ("Marine debris", "Persistent solid material made or processed by people that ends up in the marine environment or Great Lakes."),
    ("Riverine emissions", "The amount of a substance, such as plastic, that rivers deliver to another environment over a given time."),
    ("Stormwater runoff", "Rainwater that flows over land and hard surfaces instead of soaking into the ground."),
    ("Macroplastics", "Larger plastic items and pieces, such as cups and wrappers."),
    ("Microplastics", "Plastic particles smaller than 5 millimeters."),
]
definitions = "".join(f"<details><summary>{term}</summary><p>{definition}</p></details>" for term, definition in glossary)
page("problem", "THE PROBLEM", "From streets to sea", "A rainstorm can connect an inland street to the Pacific.", section("What Target 14.1 asks for", f'''
<p>UN Sustainable Development Goal 14 calls for conserving and sustainably using the oceans, seas and marine resources. Target 14.1 set a 2025 deadline to prevent and significantly reduce marine pollution of all kinds, especially pollution from land-based activities, including debris and nutrients. Floating litter is one part of that broader target. {cite("un")}</p>
{pathway()}''') + section("How much plastic do rivers carry to sea?", f'''
<figure class="chart"><div class="metric">0.8–2.7 <small>million metric tons per year</small></div><p>Modeled range of global river-to-ocean plastic emissions</p>
<div class="range" aria-hidden="true"></div><div class="axis" aria-hidden="true"><span>0</span><span>1 million</span><span>2 million</span><span>3 million</span></div>
<div class="bar80" aria-hidden="true"></div><p><strong>80%</strong> of modeled emissions came from more than 1,000 rivers.</p>
<figcaption>Global model estimates, published in 2021. {cite("meijer")}</figcaption></figure>
<p>The researchers combined data on waste, land use, rain, wind and river networks and calibrated the model against field observations. Small urban rivers can matter when litter is generated near waterways that connect quickly to the coast. The estimates cover river-to-ocean transport. The paper includes authors affiliated with The Ocean Cleanup. {cite("meijer")}</p>
''', "tint") + section("Glossary", definitions + f'<p>{cite("epa", "meijer")}</p>'))

steps = [
    ("Guide", f"At Ballona Creek, operators can deploy two floating barriers in a V during rain events to guide floating trash. A single boom preserves access for boats and rowers during much of the year. {cite('pilot', 'faq')}"),
    ("Convey", f"The current carries debris toward the opening. A slow, perforated belt raises debris out of the water. {cite('faq', 'toc')}"),
    ("Distribute", f"The Original design uses an automated shuttle to spread debris across six containers on a separate collection barge. {cite('toc')}"),
    ("Monitor", f"The Original uses solar power, sensors and an internet connection to monitor fill levels and notify operators when containers are full. {cite('toc')}"),
    ("Remove and dispose", f"Operators exchange the full barge, transfer the debris to shore and send it to a local solid-waste facility. {cite('pilot', 'toc')}"),
]
process = "".join(f'<details name="capture-step"'+(" open" if i == 1 else "")+f'><summary><span class="step-index">{i}</span>{title}</summary><p>{body}</p></details>' for i, (title, body) in enumerate(steps, 1))
roles = [
    ("Mechanical", "Hull, booms, conveyor, shuttle and barge", "Guide debris, resist water forces and move wet material."),
    ("Electrical", "Solar panels, batteries, motors and sensors", "Generate, store and deliver power in a wet outdoor setting."),
    ("Computer", "Embedded control, fill-level data and alerts", "Coordinate machine actions and signal when operators should intervene."),
    ("Civil and environmental", "Moorings, channel fit, permits and disposal", "Fit the system into a working waterway and local waste services."),
]
matrix = "".join(f"<tr><th scope='row'>{role}</th><td>{parts}</td><td>{job}</td></tr>" for role, parts, job in roles)
timeline = [
    ("2019", f"The County investigated additional trash capture. The Flood Control District and The Ocean Cleanup entered a pilot agreement. {cite('review')}"),
    ("Before deployment", f"The team advanced permitting and built moorings to secure the vessel and booms. {cite('history', 'pilot')}"),
    ("October 2022", f"Interceptor 007 entered service near the mouth of Ballona Creek, the first North American deployment according to the County. {cite('history')}"),
    ("April 2024", f"The two-storm-season pilot ended. The Board motion records more than 248,000 lb (124 U.S. tons). The County history separately summarizes the pilot as about 125 U.S. tons, against an anticipated 60 U.S. tons based on past capture. {cite('board', 'history')}"),
    ("October 2024", f"The Board found that pilot criteria were met and approved ongoing operations. Criteria included trash capture, operability, costs, and environmental and social effects. {cite('board', 'review', 'ceqa')}"),
    ("November 2024", f"The County reported upgrades including two added solar panels, battery additions to more than double storage, and a smart heater to protect equipment from moisture while reducing power consumption. {cite('power')}"),
    ("February 2025", f"Severe currents detached both booms. The County reported reinstallation and repair by February 28 and no impact to the vessel. {cite('storm')}"),
    (C["date"], f"The County reported that both collection booms worked during the September 6 storm. The upstream Lincoln Boulevard boom had captured most of the material, so no Interceptor offload was planned. A stronger upstream boom was planned. {cite('update')}"),
]
events = "".join(f'<li><h3>{date}</h3><p>{description}</p></li>' for date, description in timeline)

page("engineering", "THE ENGINEERING", "Inside Interceptor 007", "Follow floating debris through a real machine at the mouth of Ballona Creek.", section("Anatomy of the system", f'''
<p>Los Angeles County Public Works, the County Flood Control District and The Ocean Cleanup piloted 007 near Marina del Rey beginning in October 2022 to test local capture and operating feasibility. {cite("pilot", "review")}</p>
<figure class="diagram"><img src="interceptor.svg" width="1000" height="550" alt="Schematic of twin hulls with angled booms, a conveyor, shuttle, six containers, solar panels and a wireless data link. The process and component labels are described below.">
<figcaption>Original schematic, simplified and out of scale. Ballona’s site features include storm-configured booms and a perforated conveyor. The shuttle, six-container layout, fill-level sensing and data link illustrate the developer’s Original architecture. {cite("pilot", "faq", "toc")}</figcaption></figure>
<p>The developer gives a nominal total capacity of 50 m³ for the Interceptor Original. Ballona’s usable capacity and sensor configuration would need site-specific confirmation. {cite("spec")}</p>
<h3>Follow a piece of debris</h3><div class="steps">{process}</div>
''') + section("Four disciplines, one machine", f'''
<table><thead><tr><th scope="col">Discipline</th><th scope="col">Components and constraints</th><th scope="col">What it contributes</th></tr></thead><tbody>{matrix}</tbody></table>
<p>{cite("pilot", "toc", "power")}</p>
''', "tint") + section("From pilot to ongoing operations", f'''
<figure class="capture"><div class="metric">{CAPTURE_LABEL}</div><p>{CAPTURE_NOTE}</p>
<figcaption>One cumulative County-reported result. Incoming trash mass is needed to calculate a capture rate. {cite("update")}</figcaption></figure>
<ol class="timeline">{events}</ol>
''') + section("Designing for a working creek", f'''
<div class="two"><article class="panel"><h3>Designing for wildlife</h3><p>The County says the slow belt and perforations are intended to give small animals routes back to the water. Site monitoring can test whether animals are caught or diverted, whether fish passage changes and how habitat and water levels respond to debris buildup. These are monitoring questions. Independent Ballona-specific measurements were unavailable in the reviewed sources. {cite("faq", "review", "soufi")}</p></article>
<article class="panel"><h3>Operating in storms</h3><p>Flow, tides, buoyancy, debris load and the boom angle affect what reaches the belt. Moorings and equipment need inspection after high flows. The County recorded 15 offloads in the 2022–23 water year and 5 in 2023–24. Barge exchanges, shore transfer and disposal require crews and waste-facility capacity. {cite("faq", "storm", "pilot")}</p></article></div>
<h3>What another boom experiment tells us</h3><p>Blettler and colleagues released selected plastic items under realistic test conditions. Their C-shaped boom retained about 37% overall, with substantial variation by object and setup. It was a separate system. A Ballona effectiveness study would need upstream and downstream debris measurements under comparable flows, alongside wildlife observations. {cite("blettler", "soufi")}</p>
<p><a href="economics.html">Follow the costs of building and operating the system</a></p>
''', "tint"))

page("economics", "THE ECONOMICS", "What does prevention cost?", "Ballona Creek brings the cost of local interception into view. Upstream prevention changes the equation.", section("The County’s project costs", f'''
<div class="two"><figure class="chart"><p class="eyebrow">ONE-TIME COSTS · USD</p><div class="metric">US${K['subtotal']}M</div><p>Design, permitting and moorings subtotal</p>
<div class="stack" aria-hidden="true"><span style="width:{float(K['design']) / float(K['subtotal']):.2%}"></span><span></span></div><ul class="chart-key"><li>US${K['design']}M design and permitting</li><li>US${K['moorings']}M mooring construction</li></ul>
<figcaption>Subtotal of two County-reported categories. {cite("faq")}</figcaption></figure>
<figure class="capture operating"><p class="eyebrow">RECURRING COST · USD PER YEAR</p><div class="metric">US${K['annual']}</div><p>Approximate annual operation and maintenance</p><figcaption>Actual spending varies with rainfall and operational needs. {cite("faq")}</figcaption></figure></div>
<p>The Ocean Cleanup provided the vessel for pilot use at no charge. The Flood Control District took ownership after the pilot. An earlier maintenance projection was higher than the current FAQ estimate. {cite("faq")}</p>
<h3>What these numbers do not prove</h3><p>A defensible cost per ton requires matching capture and expenditure periods, plus the full cost of equipment, maintenance, offloading and disposal. A benefit–cost analysis would also estimate what happens without the project, such as existing upstream capture and beach cleanup, then compare alternative investments and observed outcomes.</p>
''') + section("Why the costs matter beyond the creek", f'''
<p>The County describes a Santa Monica Bay region with more than 3.5 million visitors in 2021 and over 5,700 supported jobs. Those are regional context. A separate NOAA study considered how litter affects beach-trip choices, visitor spending and recreation value in four coastal regions. {cite("pilot", "noaa")}</p>
<p>Debris can damage vessel equipment, create cleanup costs for ports and municipalities, and affect communities that rely on fisheries. Operation also requires skills in design, fabrication, installation, monitoring, maintenance and waste logistics. Ask who pays for interception, who benefits from accessible beaches, and who handles and disposes of the recovered material. {cite("epa", "faq")}</p>
<figure class="chart"><p class="eyebrow">MODELED CAPITAL INVESTMENT · EUR · 2022</p><div class="compare"><p>Moderate ambition <b>EUR 54 billion</b></p><div class="moderate" aria-hidden="true"></div>
<p>High ambition <b>EUR 74 billion</b></p><div class="high" aria-hidden="true"></div></div>
<figcaption>Soós and colleagues modeled waste-management investment to prevent leakage across 38 OECD countries and 10 selected countries in Asia and Africa. Infrastructure and ambition vary by scenario. These are the authors’ estimates and views. {cite("oecd")}</figcaption></figure>
''', "tint") + section("Compare interventions along the pathway", f'''
<dl class="portfolio"><dt>At production</dt><dd>Source reduction, reuse and producer responsibility can reduce the volume of disposable items and help fund collection.</dd>
<dt>At the curb</dt><dd>Reliable collection and recycling give materials managed destinations. Public education supports proper disposal and reduction.</dd>
<dt>At the drain</dt><dd>Inlet screens or catch-basin inserts capture litter before it reaches a creek. Maintenance keeps storm drains working.</dd>
<dt>In the channel</dt><dd>River interception collects some escaped floating debris. The site needs dependable moorings, access, staffing and disposal.</dd></dl>
<p>These approaches address different routes and stages. Comparing lifecycle costs, avoided harm and who bears those costs helps communities decide how to combine them. {cite("epa", "oecd", "soufi")}</p>
'''))

page("educator-toolkit", "EDUCATOR TOOLKIT", "Catch litter before it reaches the sea", "A 30-minute activity for grades 9–12.", '''
<section class="section toolkit"><div class="wrap">
<h2>Build, test, improve</h2>
<p>Can you catch floating litter while keeping water flowing? Work in teams of three or four.</p>
<p><strong>Materials</strong> · A shallow tray, a cup of water, 10 large reusable floating pieces, craft sticks and tape.</p>
<ol>
<li><strong>Build.</strong> Arrange craft sticks to guide the pieces toward one side. Leave a path for the water.</li>
<li><strong>Test.</strong> Release all 10 pieces and gently pour water from one end. Count how many pieces your barrier catches.</li>
<li><strong>Improve.</strong> Change one thing. Repeat with the same pieces, amount of water and pouring speed. Compare the two runs.</li>
</ol>
<h3>Discuss</h3>
<p>Which design caught more pieces? What did you notice about the flow? Where could we stop litter before it reaches a creek?</p>
<p><strong>Safety</strong> · Keep electronics away from water, wipe up spills and collect all test pieces for reuse.</p>
<div class="actions screen-only"><button type="button" data-print>Print activity</button><a href="engineering.html">See how Interceptor 007 works</a></div>
</div></section>
''')

about = '''<section class="section" id="about-the-team" aria-labelledby="team-heading"><div class="wrap">
<h2 id="team-heading">About the team</h2>
<p>We’re Franco, Brentton and Ty, three engineering students at the University of South Florida. We created DEEP DIVE for high school science educators as part of EGN 2615. We share an interest in how engineering can help protect waterways and how to explain those ideas to someone encountering them for the first time.</p>
<p>We chose Interceptor 007 because it gives students a real example to explore. A question as simple as “Where does litter go when it rains?” can lead to a conversation about how machines work, what communities need and how people decide whether a solution is worth the investment.</p>
<div class="team-grid">
<article class="team-member"><img src="franco.webp" width="348" height="477" alt="Portrait of Franco Costa Pareja"><h3>Franco Costa Pareja</h3><p><strong>Electrical engineering student</strong></p><p>Franco is an international student who enjoys hands-on electronics and playing soccer. He speaks English and Spanish and enjoys finding different ways to explain a difficult idea, something he’s had plenty of practice with as a math and physics tutor.</p></article>
<article class="team-member"><img src="brentton.webp" width="262" height="411" alt="Portrait of Brentton Pruitt"><h3>Brentton Pruitt</h3><p><strong>Mechanical engineering student</strong></p><p>Brentton enjoys volleyball, hands-on projects and being involved in his community. In a group, he likes hearing how other people approach a problem and making room for ideas that might otherwise go unheard.</p></article>
<article class="team-member"><img src="ty.webp" width="225" height="340" alt="Portrait of Ty Joyal"><h3>Ty Joyal</h3><p><strong>Computer engineering student</strong></p><p>Ty enjoys working on cars, playing golf and traveling. He describes himself as a quiet, attentive teammate. He likes listening first and breaking unfamiliar problems into steps people can work through together.</p></article>
</div>
</div></section>'''

groups = dict.fromkeys(record[0] for record in SOURCES.values())
references = []
for group in groups:
    entries = sorted((r for r in SOURCES.values() if r[0] == group), key=lambda r: r[2])
    references.append(f"<h3>{group}</h3><ul class='references'>" + "".join(f'<li>{r[2]} {external(r[3], r[3] if r[3].startswith("https://doi.org/") else "Open original source", " aria-label="+chr(34)+escape("Open source: "+r[1], quote=True)+chr(34))}</li>' for r in entries) + "</ul>")
references.append(f'''<p>Alternate access for publisher redirects. {external("https://pmc.ncbi.nlm.nih.gov/articles/PMC8087412/", "Meijer et al. full text")}, {external("https://www.mdpi.com/2071-1050/18/16/8163", "Soufizadeh et al. full text")}, and {external("https://www.oecd.org/en/publications/the-cost-of-preventing-ocean-plastic-pollution_5c41963b-en.html", "OECD publication page")}.</p>''')
page("sources", "RESEARCH & SOURCES", "How to read our evidence", "Find the sources behind the Ballona Creek case study and see what each kind of evidence can tell you.", section("Evidence guide", '''
<dl class="portfolio"><dt>UN and policy</dt><dd>Defines the intended goal and target.</dd>
<dt>Peer-reviewed estimate or field experiment</dt><dd>Reports a method and results within a particular study scope.</dd>
<dt>Government-reported project data</dt><dd>Records local capture, decisions and costs from public agencies.</dd>
<dt>Developer-reported design</dt><dd>Explains the Original’s features. Local specifications require site confirmation.</dd>
<dt>Conceptual classroom model</dt><dd>Explores design choices through simplified assumptions and tray tests.</dd></dl>
<p>Capture mass is a useful operational measure. Independent ecological outcomes, incoming mass and full lifecycle accounting would answer different questions. If a source URL is unavailable, use the full reference below to find its DOI, record number or agency archive.</p>
''') + section("References", "".join(references), "tint") + about)

page("404", "PAGE NOT FOUND", "This page is unavailable", "Use the navigation to return to the field guide.", section("Return to the overview", '<p><a href="/index.html">Open the field guide</a></p>'))

