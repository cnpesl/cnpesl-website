#!/usr/bin/env python3
"""Builds the CNP website pages into ../public_html.

Edit the content below (projects, team, text), then run:
    python3 tools/build.py
The generated HTML in public_html/ is what goes live on cnpesl.com.
"""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public_html"

SITE = "https://cnpesl.com"
PHONE = "+234 806 909 4133"
PHONE_LINK = "+2348069094133"
WHATSAPP = "https://wa.me/2348069094133"
EMAIL = "office@cnpesl.com"
ADDRESS = "13 Tangayika Crescent, Crown Estate, Lekki, Lagos, Nigeria"
MAP_EMBED = "https://www.google.com/maps?q=13+Tangayika+Crescent,+Crown+Estate,+Lekki,+Lagos,+Nigeria&output=embed"

NAV = [("index.html", "Home"), ("services.html", "Services"), ("projects.html", "Projects"), ("about.html", "About")]

# ---------------------------------------------------------------- projects
# kind "model" = 3D structural model on white (shown whole, not cropped)
DESIGN_PROJECTS = [
    dict(name="Enyimba Hotel (Radisson), Aba", place="Aba, Abia State", scope="Structural assessment, design and construction supervision", sector="Hospitality",
         img="enyimba-radisson-render.jpg", alt="Render of the Radisson hotel, Aba"),
    dict(name="Piers Place, Yaba", place="Yaba, Lagos", scope="Structural design and supervision", sector="Commercial",
         img="piers-place-completed.jpg", alt="Completed Piers Place office building in Yaba"),
    dict(name="Royal Centre, Oniru", place="Victoria Island, Lagos", scope="Structural design and construction supervision", sector="Commercial",
         img="oniru-royal-centre.jpg", alt="Structural model of the Royal Centre at Oniru", kind="model"),
    dict(name="Commercial development, Norman Street", place="South-West Ikoyi, Lagos", scope="Structural design of a 4-storey development", sector="Commercial",
         img="norman-street-ikoyi.jpg", alt="Structural model of the Norman Street development", kind="model"),
    dict(name="The Mall, Karu", place="International Market, Mararaba, Nasarawa State", scope="Structural design of a shopping mall", sector="Retail",
         img="mall-karu.jpg", alt="Render of The Mall, Karu", kind="model"),
    dict(name="LEAP Africa Leadership Centre", place="Abijo Town, Lekki-Epe Expressway", scope="Structural design of a 6-storey building", sector="Institutional",
         img="leap-africa.jpg", alt="Structural frame model of the LEAP Africa Leadership Centre", kind="model"),
    dict(name="K'Maroun Complex, Ijora", place="Ijora, Lagos", scope="Structural engineering design", sector="Commercial",
         img="kmaroun-ijora.jpg", alt="3D structural view of the K'Maroun Complex", kind="model"),
    dict(name="Lekki Hub / GTBank branch, Jabi", place="Jabi, Abuja", scope="Structural design for building remodelling", sector="Corporate",
         img="gtbank-jabi.jpg", alt="Render of the remodelled GTBank branch at Jabi"),
    dict(name="Campus ICT Centre", place="University campus, South-West Nigeria", scope="Structural design of a two-storey ICT centre with a steel truss roof", sector="Institutional",
         img="campus-ict-centre-model.jpg", alt="Structural model of the campus ICT centre with its steel truss roof", kind="model"),
]

SURVEYS = [
    dict(name="Bookshop House, Broad Street", place="Lagos Island", img="bookshop-house.jpg", alt="Bookshop House on Broad Street, Lagos",
         text="Structural assessment using NDT methods to appraise severe fire damage to the existing structural frame."),
    dict(name="Enyimba Hotel, Aba", place="Aba, Abia State", img="enyimba-hotel-existing.jpg", alt="Existing Enyimba Hotel structure in Aba",
         text="Comprehensive structural integrity assessment and extensive NDT mapping of a long-standing hotel structure."),
    dict(name="Total E&P Cooperative Logistics Base, Oniru", place="Victoria Island, Lagos", img="total-ep-oniru.jpg", alt="Total E&P logistics warehouse at Oniru",
         text="High-precision structural integrity assessment and comprehensive NDT evaluation of a critical logistics facility."),
    dict(name="Purple Mall, Lekki", place="Lekki, Lagos", img="purple-mall-lekki.jpg", alt="Purple Mall, Lekki",
         text="Structural engineering review and complete structural integrity assessment to verify material capacity."),
]

# Projects from CNP's weekly social media showcases (anonymised: no client name,
# exact address or specific dates). Each one: structural system, challenge, solution.
# imgs: (file, alt, width, height, kind) where kind "model" = shown whole on white.
SHOWCASES = [
    dict(slug="collapsed-telecom-tower", name="Collapsed 60 m telecom tower: finding out why", place="South-West Nigeria", year="April 2023", sector="Forensic assessment",
         scope="Forensic structural assessment of a collapsed steel lattice tower",
         structure="A three-legged, self-supporting lattice tower, 60 m tall, built entirely from steel angle sections. The legs stand 4.52 m apart at the base and about 1.05 m apart at the top, in 2 m lengths joined by bolted splices, with leg angles stepping down from 150 mm to 90 mm and diagonal and horizontal angles bracing every face. Each leg sits on a 25 mm base plate, held by eight 25 mm bolts on a 750 mm square concrete stub column. Near the top it carried nine antennas and twelve radio units, with two microwave dishes at 28 m.",
         challenge="The tower came down during a heavy rainstorm and had already been dismantled by the time of our inspection. The cause had to be found from the wreckage, the steel and the records.",
         solution="On site, the legs had buckled at about 16 m while the base plates and their connections were intact, so this was not a foundation failure. A tensile test on a recovered section gave an average yield stress of about 457 N/mm\u00b2, well above the 355 N/mm\u00b2 expected for the legs, so the steel was not to blame. We rebuilt the tower in MStower with every antenna in place, a 42 m/s basic wind speed and TIA-222-G. Under full design wind the lower legs reached up to 194% of their capacity, some horizontal bracings exceeded 400%, and bolts in the lower legs failed. Inspection records from 2019 and 2022 showed missing members, loose and missing bolts and the tower racked at 30 m; it was straightened, but there was no record of the missing members being replaced. The collapse had more than one cause: members too light for the design wind, in a tower already weakened by missing members and loose bolts.",
         imgs=[("telecom-tower-collapsed.jpg", "The collapsed 60 m steel lattice telecom tower, folded over after the storm", 528, 330, ""),
               ("telecom-tower-site-evidence.jpg", "Site photographs: tower legs buckled at about 16 m and the base plates still intact", 1000, 560, "model"),
               ("telecom-tower-utilisation.jpg", "Chart of maximum utilisation by height under full design wind: lower legs up to 194% and horizontal bracings over 400% of capacity", 1000, 560, "model")]),
    dict(slug="pedestrian-bridge", name="Pedestrian bridge over a busy road", place="South-East Nigeria", year="2025 to 2026", sector="Infrastructure",
         scope="Structural design of the steel bridge, towers and piled foundations",
         structure="A steel box truss about 2 m wide and 2.4 m deep, with 350 mm SHS chords and 100 mm SHS diagonals, runs over four supports with a main span of about 26 m over the road. Two reinforced concrete towers carry the ramps and stairs, and a pier column stands on each side of the road. Circular steel hoops at 4.9 m centres carry the cladding. The bridge was analysed in Tekla Structural Designer, and the truss was checked again in Robot for a 4 kN/m\u00b2 crowd load.",
         challenge="There was no room beside the road for a raft foundation, and service pipes ran through the foundation of one tower, where the column positions could not move. During construction, one more pile position was lost.",
         solution="The towers went onto 600 mm bored piles. At the pipe-side tower the piles were placed where the ground was clear, on both sides of each column, with cantilever ground beams and a 750 mm deep transfer beam picking up the column. Those piles went to 25 m, and the beams, caps and piles were checked together in CSI SAFE with the piles modelled as springs. Where the further pile position was lost, two piles were added beside the column, at least 2.5 diameters apart, under a three-pile cap.",
         imgs=[("pedestrian-bridge-model.jpg", "Structural model of the steel box truss pedestrian bridge, its two concrete towers and stairs", 992, 550, "model"),
               ("pedestrian-bridge-3d.jpg", "3D view of the bridge truss and cladding hoops spanning the road", 1080, 540, "")]),
    dict(slug="chapel-roof", name="Chapel roof: 60.7 m clear span", place="Port Harcourt, Rivers State", year="Roofed May 2025", sector="Institutional",
         scope="Structural design of the steel roof and concrete frame, from concept to construction",
         structure="A round hall 60.7 m across with no internal column. Twenty steel lattice rafters, each about 36 m long, rise from a reinforced concrete perimeter frame of 20 columns tied by ring beams up to the 11.55 m eaves, and lock into a 1.2 m diameter steel compression ring at the crown.",
         challenge="The architect's conical roof had to span the whole hall on the perimeter frame alone, rising to a crown, with nothing inside the space to hold it up.",
         solution="We modelled the building in Revit and analysed the roof as one STAAD.Pro space frame with 1,160 nodes and 2,320 members. During erection the crown ring sat on a temporary support. Once the rings and purlins had tied the rafters into one shell, the support came out and the roof carried itself.",
         imgs=[("chapel-roof-completed.jpg", "Aerial view of the roofed chapel with its conical steel roof rising to the crown", 1070, 748, ""),
               ("chapel-roof-steel-frame.jpg", "The steel lattice rafters meeting the compression ring at the crown during erection", 1400, 788, "")]),
    dict(slug="lakeside-residence", name="Lakeside residence on a raft", place="Lagos", year="", sector="Residential",
         scope="Complete structural design, from raft to roof",
         structure="A home of ground floor, first floor and loft under a roof with deep cantilevered edges, with wide terraces, two staircases and a lift. The frame is C35 concrete, with 150 mm suspended slabs on 230 mm wide beams, and roof edge beams up to 230 x 900 mm carrying 300 mm thick overhang slabs. Steel pergolas in UC and SHS sections are tied into the concrete frame.",
         challenge="A three-level house with heavy roof overhangs had to sit on compacted fill beside the water, with a lift pit that stays dry.",
         solution="One raft carries the whole house: a 200 mm slab stiffened by a grid of 250 x 1200 mm deep raft beams, about 20 m by 18.6 m on plan, with every column starting directly on the beam grid. The raft beams double as the lift pit walls, and a waterproof membrane runs unbroken under the pit base and beams. Both staircases were modelled in 3D before detailing.",
         imgs=[("lakeside-residence-model.jpg", "Structural model of the lakeside residence showing the frame, terraces and roof overhangs", 880, 550, "model"),
               ("lakeside-residence-raft.jpg", "3D model of the raft foundation with its grid of deep raft beams and column starters", 870, 328, "model")]),
]

HOME_PICKS = [0, 1, 2, 5, 7, 4]  # indices into DESIGN_PROJECTS shown on the home page

# -------------------------------------------------------------------- team
LEADERS = [
    dict(name="Engr. Chukwuma Mbachu", role="Principal Partner", quals="B.Sc., MNSE, MNICE, COREN, MASCE",
         text="Leads structural engineering, NDT interpretation and business development."),
    dict(name="Engr. Moses Ebrugba", role="Associate Partner", quals="M.Sc. (Civil Eng.), C.Eng., MNSE, COREN",
         text="Oversees civil infrastructure and quality assurance and control."),
    dict(name="Engr. Nnamdi Udeh", role="Associate Partner", quals="B.Sc., MNSE, MNIStructE",
         text="Links the NDT laboratory with field operations and keeps equipment calibrated."),
    dict(name="Engr. Emmanuel Okoye", role="Project Manager", quals="B.Sc., C.Eng.",
         text="Manages project execution and the deployment of structural engineering work."),
]
CORE = [
    dict(name="Jennifer Peters", role="Senior Structural Engineer", text="Advanced structural analysis, data interpretation and detailed assessment reports."),
    dict(name="Taiwo Sowunmi", role="Field Inspection Engineer", text="On-site structural inspections and material sampling."),
    dict(name="Ruth Okeniyi", role="HSE and Site Safety Officer", text="Compliance with safety and environmental standards. B.Sc. Civil Engineering, First Class Honours (University of Lagos)."),
    dict(name="Daniel Olamide", role="Engineering Technician", text="Support for engineering operations and equipment handling."),
]

# ------------------------------------------------- structured data (JSON-LD)
# Google reads this to show CNP's name, logo, contacts and services in search.
SOCIAL = [
    "https://www.linkedin.com/company/cnp-engineering-services/",
    "https://www.instagram.com/cnp_engineering_services/",
    "https://www.youtube.com/@cnpmedia9969",
]
SERVICES = [
    ("Structural design", "Analysis and design of reinforced concrete and steel structures to BS 8110, Eurocode and BS 5950, with calculations and construction drawings."),
    ("Structural integrity and forensic assessment", "Condition surveys and integrity assessments of existing, fire-damaged, ageing and failed structures, with repair and strengthening recommendations."),
    ("Non-destructive testing (NDT)", "Rebound hammer, ultrasonic pulse velocity, cover and rebar scanning, crack and thickness testing from a Lagos State licensed NDT laboratory."),
    ("Project management and construction supervision", "Supervision of structural works on site so that what is built matches the design."),
    ("Civil infrastructure design", "Design of roads, drainage, bridges, culverts and intersections."),
]


def org_jsonld():
    org_id = SITE + "/#organization"
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "ProfessionalService",
                "@id": org_id,
                "name": "CNP Engineering Services Ltd",
                "alternateName": "CNP Engineering Services",
                "url": SITE + "/",
                "logo": {"@type": "ImageObject", "url": SITE + "/assets/img/cnp-logo.png", "width": 760, "height": 268},
                "image": SITE + "/assets/img/alpha01-helipad-pour.jpg",
                "description": "Lagos engineering practice offering structural design, structural integrity and forensic assessment, non-destructive testing and construction supervision across Nigeria, with a Lagos State licensed NDT laboratory.",
                "telephone": PHONE,
                "email": EMAIL,
                "address": {
                    "@type": "PostalAddress",
                    "streetAddress": "13 Tangayika Crescent, Crown Estate",
                    "addressLocality": "Lekki",
                    "addressRegion": "Lagos",
                    "addressCountry": "NG",
                },
                "areaServed": {"@type": "Country", "name": "Nigeria"},
                "sameAs": SOCIAL,
                "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "telephone": PHONE, "email": EMAIL, "areaServed": "NG", "availableLanguage": "English"},
                "knowsAbout": [name for name, _ in SERVICES],
                "hasOfferCatalog": {
                    "@type": "OfferCatalog",
                    "name": "Engineering services",
                    "itemListElement": [
                        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": name, "description": desc, "provider": {"@id": org_id}, "areaServed": {"@type": "Country", "name": "Nigeria"}}}
                        for name, desc in SERVICES
                    ],
                },
            },
            {
                "@type": "WebSite",
                "@id": SITE + "/#website",
                "url": SITE + "/",
                "name": "CNP Engineering Services",
                "publisher": {"@id": org_id},
                "inLanguage": "en-NG",
            },
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>"


# ----------------------------------------------------------- service pages
# One page per core service, written around the terms clients search for.
# related: (title, line, href, img, kind)
SERVICE_PAGES = [
    dict(path="structural-design.html", short="Structural design",
         title="Structural Design Services in Lagos, Nigeria | CNP Engineering Services",
         desc="Structural engineers in Lagos designing reinforced concrete and steel buildings, long-span roofs, bridges and foundations to BS 8110, Eurocode and BS 5950, with calculations and construction drawings.",
         h1="Structural design",
         lede="Reinforced concrete and steel structures for homes, commercial and public buildings, long-span roofs and bridges across Nigeria, designed in Lagos by COREN-registered engineers.",
         intro=["We take a project from the architect's drawings to a structure that can be built: the structural scheme, analysis and member design, foundations suited to the ground, and a full set of construction drawings backed by calculations.",
                "We design to BS 8110, Eurocode and BS 5950. Each structure is modelled in 3D and analysed in recognised software such as STAAD.Pro, Tekla Structural Designer and CSI SAFE, and our drawings are produced from the model so that plans, sections and details agree."],
         list_title="What we design",
         items=["Residential buildings and estates", "Multi-storey commercial and public buildings", "Industrial buildings", "Long-span steel roofs and roof trusses", "Bridges, culverts and intersections", "Towers and telecommunication masts", "Foundations: pads, rafts and piles", "Marine structures: helipads and jetties"],
         when_title="When to bring us in",
         when=["As soon as the architectural scheme is taking shape, so the structure can be planned with it", "When a design needs checking or redesigning before construction starts", "When a building is to be extended, or floors added to an existing frame"],
         get_title="What you receive",
         get=["Structural scheme and general arrangement drawings", "Design calculations to the agreed code", "Foundation design matched to the soil investigation", "Reinforcement and steelwork detail drawings with bar bending schedules", "Answers to contractor queries during construction"],
         img=("chapel-roof-steel-frame.jpg", "Steel lattice rafters of a 60.7 m span chapel roof meeting the compression ring at the crown", 1400, 788, ""),
         caption="Chapel roof, Port Harcourt: 60.7 m clear span in steel",
         related=[("Chapel roof: 60.7 m clear span", "Steel lattice roof on a concrete perimeter frame, Port Harcourt", "projects.html#chapel-roof", "chapel-roof-completed.jpg", ""),
                  ("Pedestrian bridge over a busy road", "Steel box truss on piled concrete towers, South-East Nigeria", "projects.html#pedestrian-bridge", "pedestrian-bridge-model.jpg", "model"),
                  ("Lakeside residence on a raft", "A three-level home on one raft beside the water, Lagos", "projects.html#lakeside-residence", "lakeside-residence-model.jpg", "model")]),
    dict(path="structural-integrity-assessment.html", short="Structural integrity and forensic assessment",
         title="Structural Integrity and Forensic Assessment in Lagos, Nigeria | CNP",
         desc="Structural integrity tests, condition surveys and forensic investigations of existing, fire-damaged, cracked and collapsed structures in Lagos and across Nigeria, backed by our own licensed NDT laboratory.",
         h1="Structural integrity and forensic assessment",
         lede="Is the building safe? Can it take another floor? Why did it crack or fail? We answer with site evidence, testing and analysis.",
         intro=["We assess existing buildings and structures for owners, developers and facility managers: ageing frames, fire-damaged buildings, buildings planned for extension or change of use, and structures that have cracked or failed.",
                "Every assessment combines what we see on site with what we measure, using our own Lagos State licensed NDT laboratory, and with a structural analysis of the building as it stands. The report sets out the findings in plain terms and gives clear recommendations for repair or strengthening."],
         list_title="How we assess a structure",
         items=["Visual inspection and condition survey of the structure", "Non-destructive testing: rebound hammer, ultrasonic pulse velocity, cover and rebar scanning, crack and thickness measurement", "Material tests on recovered samples where needed", "Review of drawings, earlier reports and maintenance records", "Structural analysis of the structure as found", "Findings, with repair or strengthening recommendations"],
         when_title="When you need one",
         when=["After a fire, before the building is reused or repaired", "When cracks, deflection, spalling or corroded reinforcement appear", "Before adding floors, extending or changing the use of a building", "To confirm that an ageing structure is still fit for use", "After a collapse or partial failure, to establish the cause"],
         get_title="What you receive",
         get=["A written assessment report with photographs and test results", "A clear statement on the condition and capacity of the structure", "Repair, strengthening or further investigation recommendations", "Strengthening design, if the work goes ahead"],
         img=("telecom-tower-site-evidence.jpg", "Site photographs of a collapsed telecom tower: legs buckled at about 16 m and base plates intact", 1000, 560, ""),
         caption="Forensic assessment of a collapsed 60 m telecom tower",
         related=[("Collapsed 60 m telecom tower", "Forensic assessment: why a steel lattice tower failed", "projects.html#collapsed-telecom-tower", "telecom-tower-collapsed.jpg", ""),
                  ("Bookshop House, Broad Street", "NDT appraisal of severe fire damage to the structural frame", "projects.html#surveys", "bookshop-house.jpg", ""),
                  ("Enyimba Hotel, Aba", "Integrity assessment and NDT mapping of a long-standing hotel", "projects.html#surveys", "enyimba-hotel-existing.jpg", "")]),
    dict(path="ndt-testing.html", short="Non-destructive testing (NDT)",
         title="Non-Destructive Testing (NDT) of Concrete in Lagos, Nigeria | CNP",
         desc="Lagos State licensed NDT laboratory: rebound hammer, ultrasonic pulse velocity (UPV), rebar and cover scanning, crack and thickness testing of concrete and steel structures across Nigeria.",
         h1="Non-destructive testing (NDT)",
         lede="Test the concrete and steel in a structure without breaking it open, with a laboratory licensed by the Lagos State Government.",
         intro=["NDT shows what is inside a structure: how strong and uniform the concrete is, where the reinforcement sits and how much cover protects it, and where there are cracks or voids.",
                "CNP runs its own fully equipped NDT laboratory, licensed by the Lagos State Government as a private non-destructive testing laboratory. Our engineers plan the tests, carry them out on site and interpret the results against the structure itself, so the report answers the question you asked."],
         list_title="Tests we carry out",
         items=["Rebound hammer (Schmidt hammer): surface hardness, used to estimate concrete compressive strength", "Ultrasonic pulse velocity (MATEST UPV tester): uniformity of the concrete, voids and internal defects", "Rebound hammer and UPV combined, for a better estimate of strength", "Rebar detection and cover (Profoscope, LG-G100): bar positions, spacing and cover depth", "Crack testing (HC-F600): crack measurement and micro-flaw detection", "Ultrasonic thickness gauge: thickness where only one face can be reached", "Dimensional survey with laser tape and precision calipers"],
         when_title="When NDT helps",
         when=["To check the quality of newly cast concrete", "Before buying, extending or changing the use of an existing building", "After a fire, to map the extent of the damage", "As part of a structural integrity assessment", "To locate reinforcement before drilling, coring or fixing into concrete"],
         get_title="What you receive",
         get=["A test plan agreed before work starts", "Test locations marked on drawings or sketches", "Results for every test point", "An engineer's interpretation, with conclusions and recommendations"],
         img=("enyimba-hotel-existing.jpg", "The existing Enyimba Hotel structure in Aba, assessed with extensive NDT mapping", 618, 350, ""),
         caption="Enyimba Hotel, Aba: integrity assessment with extensive NDT mapping",
         related=[("Total E&P logistics base, Oniru", "Integrity assessment and full NDT evaluation", "projects.html#surveys", "total-ep-oniru.jpg", ""),
                  ("Bookshop House, Broad Street", "NDT appraisal of a fire-damaged frame", "projects.html#surveys", "bookshop-house.jpg", ""),
                  ("Purple Mall, Lekki", "Integrity assessment to verify material capacity", "projects.html#surveys", "purple-mall-lekki.jpg", "")]),
    dict(path="construction-supervision.html", short="Project management and construction supervision",
         title="Construction Supervision and Project Management in Lagos, Nigeria | CNP",
         desc="Structural construction supervision and project management in Lagos and across Nigeria: engineers on site so that what is built matches the design, from foundations to roof.",
         h1="Project management and construction supervision",
         lede="Engineers on site, so that what is built matches what was designed.",
         intro=["We supervise structural works on site, from the foundations to the roof. A named project manager runs each job, with clear lines of responsibility to the client, the contractor and the other consultants.",
                "When the site throws up something the drawings did not expect, such as a lost pile position or a buried service in the way, we resolve it with the design team quickly so the work can carry on safely."],
         list_title="What we check on site",
         items=["Setting out and excavations against the drawings", "Reinforcement before every concrete pour: bar sizes, spacing, laps and cover", "Formwork and propping", "Concrete supply, placing, sampling and curing", "Steelwork erection, bolting and bearings", "Temporary works and the sequence of construction"],
         when_title="When to appoint us",
         when=["Before work starts on site, so supervision covers the foundations", "When a structure is complex: long spans, transfer structures, piled foundations or work over water", "When a lender, owner or regulator needs independent engineering oversight"],
         get_title="What you receive",
         get=["Regular site inspection reports", "Records of checks before each concrete pour", "Prompt answers to site queries and design changes", "A completion record of the structural works"],
         img=("piers-place-construction.jpg", "Piers Place office building in Yaba under construction", 797, 840, ""),
         caption="Piers Place, Yaba: structural design and supervision",
         related=[("Enyimba Hotel (Radisson), Aba", "Assessment, design and construction supervision", "projects.html#design", "enyimba-radisson-render.jpg", ""),
                  ("Alpha01 helipad and jetty", "From structural model to on-water concrete casting", "projects.html#marine", "alpha01-helipad-aerial.jpg", ""),
                  ("Chapel roof: 60.7 m clear span", "Erected on a temporary crown support, then released", "projects.html#chapel-roof", "chapel-roof-steel-frame.jpg", "")]),
]


def service_jsonld(sp):
    url = SITE + "/" + sp["path"]
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Service", "@id": url + "#service", "name": sp["short"], "serviceType": sp["short"],
             "description": sp["desc"], "url": url, "provider": {"@id": SITE + "/#organization"},
             "areaServed": {"@type": "Country", "name": "Nigeria"}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "/services.html"},
                {"@type": "ListItem", "position": 3, "name": sp["short"], "item": url}]},
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>"


def ticks(items):
    return '<ul class="ticks">' + "".join(f"<li>{escape(i)}</li>" for i in items) + "</ul>"


def service_page(sp):
    f, alt, w, h, kind = sp["img"]
    rel = "\n".join(
        f'<a class="rel" href="{href}"><img{" class=\"model\"" if k == "model" else ""} src="assets/img/{im}" alt="" loading="lazy"><span class="t">{escape(t)}</span><span class="s">{escape(line)}</span></a>'
        for t, line, href, im, k in sp["related"])
    others = "".join(f'<a class="btn ghost" href="{o["path"]}">{escape(o["short"])}</a>' for o in SERVICE_PAGES if o is not sp)
    intro = "".join(f"<p>{escape(x)}</p>" for x in sp["intro"])
    body = f"""<section class="page-head">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <a href="services.html">Services</a> / <span aria-current="page">{escape(sp['short'])}</span></nav>
    <h1>{escape(sp['h1'])}</h1>
    <p>{escape(sp['lede'])}</p>
  </div>
</section>

<section class="band">
  <div class="wrap svc-grid">
    <div class="svc-copy">
      {intro}
      <h2>{escape(sp['list_title'])}</h2>
      {ticks(sp['items'])}
    </div>
    <figure class="svc-fig">
      <img{' class="model"' if kind == "model" else ""} src="assets/img/{f}" alt="{escape(alt)}" width="{w}" height="{h}">
      <figcaption>{escape(sp['caption'])}</figcaption>
    </figure>
  </div>
</section>

<section class="band mist">
  <div class="wrap two">
    <div><h2>{escape(sp['when_title'])}</h2>{ticks(sp['when'])}</div>
    <div><h2>{escape(sp['get_title'])}</h2>{ticks(sp['get'])}</div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="section-head"><div><h2>Related work</h2><p>Projects where this service made the difference.</p></div><a class="btn ghost" href="projects.html">All projects</a></div>
    <div class="related">
{rel}
    </div>
  </div>
</section>

<section class="band tight">
  <div class="wrap">
    <div class="section-head"><h2>Other services</h2></div>
    <div class="svc-links">{others}<a class="btn ghost" href="services.html">All services</a></div>
  </div>
</section>

{CTA}"""
    (OUT / sp["path"]).write_text(head(sp["title"], sp["desc"], sp["path"], extra=service_jsonld(sp)) + header("services.html") + body + footer(), encoding="utf-8")

# --------------------------------------------------------------- templates
FONTS = '<link rel="preload" href="assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>'


def head(title, desc, path, extra=""):
    url = SITE + "/" + ("" if path == "index.html" else path)
    return f"""<!doctype html>
<html lang="en-NG">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/alpha01-helipad-pour.jpg">
<meta name="theme-color" content="#1e4f50">
<link rel="icon" type="image/png" sizes="32x32" href="assets/img/icon-32.png">
<link rel="apple-touch-icon" href="assets/img/icon-180.png">
{FONTS}
<link rel="stylesheet" href="assets/css/site.css">
{org_jsonld()}{extra}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(path):
    cur = ' aria-current="page"'
    links = "".join(
        f'<a href="{href}"{cur if href == path else ""}>{label}</a>' for href, label in NAV)
    return f"""<header class="site-head">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="assets/img/cnp-logo.png" width="760" height="268" alt="CNP Engineering Services"></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav" aria-label="Main">{links}<a class="btn" href="contact.html"{' aria-current="page"' if path == "contact.html" else ""}>Contact us</a></nav>
  </div>
</header>
<main id="main">
"""


def footer():
    return f"""</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="foot-logo" href="index.html"><img src="assets/img/cnp-logo.png" width="760" height="268" alt="CNP Engineering Services"></a>
        <p style="margin-top:16px">Integrated structural design, construction supervision and advanced diagnostics.</p>
      </div>
      <div>
        <h4>Office</h4>
        <p>13 Tangayika Crescent,<br>Crown Estate, Lekki,<br>Lagos, Nigeria</p>
      </div>
      <div>
        <h4>Talk to us</h4>
        <ul>
          <li><a href="tel:{PHONE_LINK}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{WHATSAPP}">WhatsApp</a></li>
        </ul>
      </div>
      <div>
        <h4>Follow</h4>
        <ul>
          <li><a href="https://www.linkedin.com/company/cnp-engineering-services/">LinkedIn</a></li>
          <li><a href="https://www.instagram.com/cnp_engineering_services/">Instagram</a></li>
          <li><a href="https://www.youtube.com/@cnpmedia9969">YouTube</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-base">
      <span>&copy; <span data-year>2026</span> CNP Engineering Services Ltd. RC 1424081.</span>
      <span>COREN-registered practice. Lagos State licensed NDT laboratory.</span>
    </div>
  </div>
</footer>
<a class="wa" href="{WHATSAPP}" aria-label="Chat with CNP on WhatsApp">WhatsApp us</a>
<script src="assets/js/site.js" defer></script>
</body>
</html>
"""


def page(path, title, desc, body):
    (OUT / path).write_text(head(title, desc, path) + header(path) + body + footer(), encoding="utf-8")


def tb(cells, wide=None, cols=None):
    style = f' style="--cols:{cols}"' if cols else ""
    w = f'<div class="wide"><span class="k">Project</span><span class="v">{escape(wide)}</span></div>' if wide else ""
    inner = "".join(f'<div><span class="k">{escape(k)}</span><span class="v">{escape(v)}</span></div>' for k, v in cells)
    return f'<div class="tb"{style}>{w}{inner}</div>'


def project_card(p):
    cls = "img model" if p.get("kind") == "model" else "img"
    return f"""<figure class="project">
  <div class="{cls}"><img src="assets/img/{p['img']}" alt="{escape(p['alt'])}" loading="lazy"></div>
  <figcaption>{tb([("Location", p['place']), ("Sector", p['sector']), ("Scope", p['scope'])], wide=p['name'])}</figcaption>
</figure>"""


def survey_row(s):
    return f"""<article class="survey">
  <img src="assets/img/{s['img']}" alt="{escape(s['alt'])}" loading="lazy">
  <div><h3>{escape(s['name'])}</h3><div class="where">{escape(s['place'])}</div><p>{escape(s['text'])}</p></div>
</article>"""


def showcase_row(c):
    imgs = "".join(
        f'<img{" class=\"model\"" if kind == "model" else ""} src="assets/img/{f}" alt="{escape(alt)}" width="{w}" height="{h}" loading="lazy">'
        for f, alt, w, h, kind in c["imgs"])
    where = " | ".join(x for x in (c["place"], c["sector"], c["year"]) if x)
    return f"""<article class="showcase" id="{c['slug']}">
  <div class="media">{imgs}</div>
  <div class="copy">
    <h3>{escape(c['name'])}</h3>
    <div class="where">{escape(where)}</div>
    <p class="scope">{escape(c['scope'])}</p>
    <dl>
      <dt>The structure</dt><dd>{escape(c['structure'])}</dd>
      <dt>The challenge</dt><dd>{escape(c['challenge'])}</dd>
      <dt>How we solved it</dt><dd>{escape(c['solution'])}</dd>
    </dl>
  </div>
</article>"""


NDT_BAND = """<section class="band on-dark grid-bg" id="ndt">
  <div class="wrap ndt">
    <div>
      <h2>Our NDT laboratory</h2>
      <p class="intro">CNP runs a fully equipped non-destructive testing laboratory, licensed by the Lagos State Government. Quality assurance managers and facility owners get clear, data-driven evidence of how their structures and materials are performing.</p>
      <ul class="checks">
        <li>Structural investigation</li>
        <li>Material appraisal</li>
        <li>Accurate data gathering</li>
      </ul>
      <p class="band-link"><a class="btn ghost" href="ndt-testing.html">Our NDT testing services</a></p>
    </div>
    <div class="equip">
      <div>
        <h3>Strength and integrity</h3>
        <h4>Equipment</h4><p>Original Schmidt hammers, MATEST ultrasonic pulse velocity tester</p>
        <h4>Purpose</h4><p>Compressive strength measurement and internal uniformity assessment, detecting voids and deep-seated anomalies</p>
      </div>
      <div>
        <h3>Sub-surface and rebar</h3>
        <h4>Equipment</h4><p>Profoscope, LG-G100 rebar detector</p>
        <h4>Purpose</h4><p>Locating embedded reinforcement, measuring concrete cover and mapping rebar grids</p>
      </div>
      <div>
        <h3>Dimensional and flaw</h3>
        <h4>Equipment</h4><p>HC-F600 crack tester, ultrasonic thickness gauge, 100 m laser tape, precision calipers</p>
        <h4>Purpose</h4><p>Micro-flaw detection, thickness measurement where only one face is accessible, and exact dimensional records</p>
      </div>
    </div>
  </div>
</section>
"""

CTA = f"""<section class="band on-dark cta">
  <div class="wrap">
    <h2>Planning a build, or worried about one?</h2>
    <p>Talk to us about structural design, a site assessment or laboratory testing.</p>
    <div class="actions">
      <a class="btn" href="tel:{PHONE_LINK}">Call {PHONE}</a>
      <a class="btn ghost" href="{WHATSAPP}">Message us on WhatsApp</a>
      <a class="btn ghost" href="mailto:{EMAIL}">Email {EMAIL}</a>
    </div>
  </div>
</section>
"""

CREDS = """<div class="creds">
  <div><h3>COREN registered</h3><p>Our engineers are registered with the Council for the Regulation of Engineering in Nigeria and hold individual certifications for the services they perform.</p></div>
  <div><h3>Licensed NDT laboratory</h3><p>Licensed by the Lagos State Government to operate as a private non-destructive testing laboratory.</p></div>
  <div><h3>Safety and standards</h3><p>Design, supervision and laboratory work follow strict safety, operational and environmental standards, with a dedicated HSE officer on our team.</p></div>
</div>"""


def build():
    OUT.mkdir(exist_ok=True)

    # ------------------------------------------------------------- home
    picks = "\n".join(project_card(DESIGN_PROJECTS[i]) for i in HOME_PICKS)
    page("index.html",
         "CNP Engineering Services | Structural Engineering and NDT, Lagos",
         "Structural design, construction supervision, structural assessment and NDT testing across Nigeria. Lagos State licensed NDT laboratory.",
         f"""<section class="hero">
  <div class="wrap">
    <div>
      <h1>Building better standards.</h1>
      <p class="lede">Integrated structural design, construction supervision and advanced diagnostics, from a Lagos practice with its own licensed NDT laboratory.</p>
      <div class="actions">
        <a class="btn" href="contact.html">Discuss a project</a>
        <a class="btn ghost" href="projects.html">See our work</a>
      </div>
    </div>
    <figure>
      <img src="assets/img/alpha01-helipad-pour.jpg" width="883" height="709" alt="Concrete pour on the Alpha01 helipad deck over the Lagos lagoon">
      <figcaption>{tb([("Location", "Victoria Island, Lagos"), ("Scope", "Structural modelling to on-water casting")], wide="Alpha01 helipad and jetty", cols=2)}</figcaption>
    </figure>
  </div>
</section>

<section class="band mist">
  <div class="wrap">
    <div class="section-head"><h2>How we work</h2></div>
    <div class="pillars">
      <div class="pillar"><h3>Multi-disciplinary design</h3><p>Design, planning and front-end project services across civil, structural, water resources and transportation engineering.</p></div>
      <div class="pillar"><h3>Project management</h3><p>A fully computerised practice using modern computer-aided design, so work is delivered promptly, accurately and in step with the wider project team.</p></div>
      <div class="pillar"><h3>NDT diagnostics</h3><p>Formal quality assurance through routine audits, backed by our in-house testing laboratory, to confirm structural integrity.</p></div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="section-head"><div><h2>Selected projects</h2><p>Commercial, hospitality, retail and institutional work across Nigeria.</p></div><a class="btn ghost" href="projects.html">All projects</a></div>
    <div class="projects">
{picks}
    </div>
  </div>
</section>

{NDT_BAND}
<section class="band">
  <div class="wrap">
    <div class="section-head"><h2>Certified and regulated</h2></div>
    {CREDS}
  </div>
</section>

{CTA}""")

    # --------------------------------------------------------- services
    page("services.html",
         "Services | CNP Engineering Services",
         "Structural design, civil infrastructure, structural investigation and appraisal, project supervision and NDT laboratory testing in Lagos and across Nigeria.",
         f"""<section class="page-head">
  <div class="wrap">
    <h1>Services</h1>
    <p>Full-spectrum engineering, from the first structural scheme to testing the concrete of a building that has stood for decades.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="caps">
      <div class="cap-group"><h3>Buildings</h3><ul><li>Residential buildings</li><li>Multi-storey commercial and public buildings</li><li>Industrial buildings</li></ul></div>
      <div class="cap-group"><h3>Infrastructure</h3><ul><li>Highway roads and drainage</li><li>Bridges, culverts and intersections</li><li>Towers and telecommunication masts</li></ul></div>
      <div class="cap-group"><h3>Assessment and delivery</h3><ul><li>Structural investigation and appraisal</li><li>Project design and supervision</li><li>Marine structures: helipads and jetties</li></ul></div>
    </div>
  </div>
</section>

<section class="band tight">
  <div class="wrap">
    <article class="service">
      <h3><a href="structural-design.html">Structural design</a></h3>
      <div><p>Analysis and design of reinforced concrete and steel structures, from homes to multi-storey commercial, hospitality and institutional buildings. We work to BS 8110, Eurocode and BS 5950, and deliver calculations and construction drawings that contractors can build from.</p><p><a class="more" href="structural-design.html">Structural design in detail</a></p></div>
    </article>
    <article class="service">
      <h3>Civil infrastructure</h3>
      <div><p>Design, planning and front-end services for roads, drainage, bridges, culverts and intersections, and for water resources and transportation works.</p></div>
    </article>
    <article class="service">
      <h3><a href="structural-integrity-assessment.html">Structural investigation and appraisal</a></h3>
      <div><p>Condition surveys and integrity assessments of existing buildings, including fire-damaged structures, ageing frames and buildings planned for extension or change of use. We combine site inspection, NDT and structural analysis, and give clear recommendations for repair or strengthening.</p><p><a class="more" href="structural-integrity-assessment.html">Structural integrity and forensic assessment in detail</a></p></div>
    </article>
    <article class="service">
      <h3><a href="construction-supervision.html">Construction supervision and project management</a></h3>
      <div><p>Supervision of structural works on site so that what is built matches the design, with a project team that keeps clear lines of responsibility with the client and other consultants.</p><p><a class="more" href="construction-supervision.html">Construction supervision in detail</a></p></div>
    </article>
  </div>
</section>

{NDT_BAND}
{CTA}""")

    # --------------------------------------------------------- projects
    cards = "\n".join(project_card(p) for p in DESIGN_PROJECTS)
    shows = "\n".join(showcase_row(c) for c in SHOWCASES)
    rows = "\n".join(survey_row(s) for s in SURVEYS)
    page("projects.html",
         "Projects | CNP Engineering Services",
         "Structural design, forensic and condition assessment, bridge, long-span roof and marine projects by CNP Engineering Services across Nigeria.",
         f"""<section class="page-head">
  <div class="wrap">
    <h1>Projects</h1>
    <p>Selected work in structural design and supervision, condition surveys, bridges, long-span roofs and marine infrastructure.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="section-head"><div><h2>Problems we have solved</h2><p>The structure, the challenge and how we resolved it, from the project showcases we share each week.</p></div></div>
    <div class="showcases">
{shows}
    </div>
  </div>
</section>

<section class="band mist" id="design">
  <div class="wrap">
    <div class="section-head"><h2>Design and construction supervision</h2></div>
    <div class="projects">
{cards}
    </div>
  </div>
</section>

<section class="band" id="surveys">
  <div class="wrap">
    <div class="section-head"><div><h2>Condition surveys and integrity appraisals</h2><p>Assessments backed by our NDT laboratory.</p></div></div>
    <div class="surveys">
{rows}
    </div>
  </div>
</section>

<section class="band mist" id="marine">
  <div class="wrap">
    <div class="section-head"><h2>Marine infrastructure</h2></div>
    <div class="feature">
      <div class="main">
        <img src="assets/img/alpha01-helipad-pour.jpg" width="883" height="709" alt="Concrete pour on the Alpha01 helipad deck" loading="lazy">
        {tb([("Location", "Victoria Island, Lagos"), ("Scope", "Structural design and construction")], wide="Alpha01 helipad and jetty", cols=2)}
      </div>
      <div class="side">
        <img class="model" src="assets/img/alpha01-helipad-model.jpg" alt="Structural model of the Alpha01 helipad and access jetty" loading="lazy">
        <img src="assets/img/alpha01-helipad-aerial.jpg" alt="Aerial view of the finished Alpha01 helipad" loading="lazy">
      </div>
    </div>
    <div class="feature-copy">
      <p>End-to-end delivery of a helipad and jetty on the Lagos lagoon, from structural modelling to on-water concrete casting and final finishing.</p>
      <p>We also designed and built a residential development beside the water at Waterfront Estate, Magodo-Isheri, Lagos.</p>
    </div>
  </div>
</section>

{CTA}""")

    # ------------------------------------------------------------ about
    leaders = "\n".join(
        f'<div class="person"><h3>{escape(p["name"])}</h3><div class="role">{escape(p["role"])}</div><div class="quals">{escape(p["quals"])}</div><p>{escape(p["text"])}</p></div>'
        for p in LEADERS)
    core = "\n".join(
        f'<div class="person"><h3>{escape(p["name"])}</h3><div class="role">{escape(p["role"])}</div><p>{escape(p["text"])}</p></div>'
        for p in CORE)
    page("about.html",
         "About | CNP Engineering Services",
         "CNP Engineering Services is a Lagos engineering practice offering structural design, construction supervision and NDT diagnostics, led by COREN-registered engineers.",
         f"""<section class="page-head">
  <div class="wrap">
    <h1>About CNP</h1>
    <p>A 21st-century engineering practice: structural design, construction and advanced diagnostics under one roof.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <p class="intro">CNP Engineering Services Ltd is a Nigerian engineering firm based in Lagos. We design new structures, supervise their construction, and investigate existing ones with our own Lagos State licensed NDT laboratory.</p>
    <p>Our practice is fully computerised, so we respond to clients quickly and accurately. Every project sits with an accountable engineer who can draw on specialist skills across the firm. Design, supervision and laboratory work all follow strict safety, operational and environmental standards.</p>
  </div>
</section>

<section class="band mist">
  <div class="wrap">
    <div class="section-head"><h2>Leadership</h2></div>
    <div class="team">
{leaders}
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="section-head"><h2>Engineering and HSE team</h2></div>
    <div class="team core">
{core}
    </div>
  </div>
</section>

<section class="band tight">
  <div class="wrap">
    <div class="section-head"><h2>Certified and regulated</h2></div>
    {CREDS}
  </div>
</section>

{CTA}""")

    # ---------------------------------------------------------- contact
    page("contact.html",
         "Contact | CNP Engineering Services",
         "Contact CNP Engineering Services in Lekki, Lagos for structural design, site assessment and NDT laboratory services.",
         f"""<section class="page-head">
  <div class="wrap">
    <h1>Contact us</h1>
    <p>To arrange a consultation for structural design, a site assessment or laboratory testing, call, message or email our team.</p>
  </div>
</section>

<section class="band">
  <div class="wrap contact">
    <div>
      <div class="tb">
        <div><span class="k">Phone</span><span class="v"><a href="tel:{PHONE_LINK}">{PHONE}</a></span></div>
        <div><span class="k">WhatsApp</span><span class="v"><a href="{WHATSAPP}">Chat with us on WhatsApp</a></span></div>
        <div><span class="k">Email</span><span class="v"><a href="mailto:{EMAIL}">{EMAIL}</a></span></div>
        <div><span class="k">Office</span><span class="v">{ADDRESS}</span></div>
      </div>
      <div class="actions">
        <a class="btn" href="tel:{PHONE_LINK}">Call us</a>
        <a class="btn ghost" href="mailto:{EMAIL}">Send an email</a>
      </div>
    </div>
    <iframe class="map" title="Map showing the CNP office at Crown Estate, Lekki" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
  </div>
</section>""")

    # ---------------------------------------------------- service pages
    for sp in SERVICE_PAGES:
        service_page(sp)

    # -------------------------------------------------------------- 404
    page("404.html", "Page not found | CNP Engineering Services", "The page you asked for is not on this site.",
         """<section class="page-head">
  <div class="wrap">
    <h1>Page not found</h1>
    <p>That page isn't on our site. It may have moved when we updated the website.</p>
    <div class="actions"><a class="btn" href="index.html">Go to the home page</a><a class="btn ghost" href="projects.html">See our projects</a></div>
  </div>
</section>""")

    # ----------------------------------------------------- sitemap/robots
    urls = "".join(f"<url><loc>{SITE}/{'' if p == 'index.html' else p}</loc></url>" for p in ["index.html", "services.html"] + [sp["path"] for sp in SERVICE_PAGES] + ["projects.html", "about.html", "contact.html"])
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print("Built", sorted(p.name for p in OUT.glob("*.*")))


if __name__ == "__main__":
    build()
