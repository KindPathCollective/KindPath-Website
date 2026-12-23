#!/usr/bin/env python3
"""
Static site generator for the KindPath Collective public website.

Run with: python build.py
Regenerates every .html file in the repo root and policies/ from the
templates and content below. Nothing here needs a build tool or server -
the output is plain static HTML/CSS, deployable to any static host
(GitHub Pages, Netlify, etc.).
"""
import re
from pathlib import Path
import markdown

ROOT = Path(__file__).parent
POLICIES_SRC = ROOT / "content" / "policies"
POLICIES_OUT = ROOT / "policies"
POLICIES_OUT.mkdir(exist_ok=True)

# Public contact email, used in the footer and on the Contact page.
EMAIL = "info@kindpathcollective.org"

# Shown in the footer. Change it whenever the public wording changes.
UPDATED = "23 December 2026"

# The one status statement. Used on Home, About and the plans page so they can't drift apart.
# Keep it consistent with what KindPath has told the ACNC.
STATUS = """
    <div class="callout" id="status">
      <p><strong>KindPath isn&rsquo;t operating yet.</strong> We have no clients, staff or income, and we&rsquo;re not taking referrals.</p>
      <ul>
        <li>We&rsquo;re an incorporated association in NSW (INC2600382).</li>
        <li>We&rsquo;re not a registered charity. Our application is with the Australian Charities and Not-for-profits Commission (ACNC).</li>
        <li>Donations to us aren&rsquo;t tax deductible.</li>
        <li>We&rsquo;re not a registered NDIS provider, and we don&rsquo;t deliver NDIS supports.</li>
      </ul>
      <p>We plan to start in about a year, once our governance is in place and Sam has finished his Master of Social Work.</p>
    </div>
"""

NAV = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("services.html", "What we plan to do"),
    ("research.html", "Research"),
    ("policies/index.html", "Our Policies"),
    ("contact.html", "Contact"),
]

# NDIS Practice Standards module grouping, matching the folio's own index.
MODULES = [
    ("Rights and Responsibilities", range(1, 8)),
    ("Governance and Operational Management", range(8, 16)),
    ("Provision of Supports", range(16, 19)),
    ("Access and Intake", range(33, 34)),
    ("Support Provision Environment", range(19, 21)),
    ("Workforce and Conduct", range(21, 33)),
]


def slugify(name: str) -> str:
    name = re.sub(r"^\d+_", "", name)
    name = name.replace("_", "-").lower()
    return name


def page(title: str, body: str, active: str = "", description: str = "") -> str:
    in_subdir = active == "policies"
    prefix = "../" if in_subdir else ""

    def nav_href(href: str) -> str:
        if in_subdir:
            # We're inside policies/, so policies/index.html -> index.html, everything else -> ../href
            return href.split("/")[-1] if href.startswith("policies/") else prefix + href
        return href

    def is_active(href: str) -> bool:
        if in_subdir:
            return href == "policies/index.html"
        return href == ("index.html" if active == "" else active)

    nav_links = []
    for href, label in NAV:
        current = ' class="active" aria-current="page"' if is_active(href) else ""
        nav_links.append(f'<a href="{nav_href(href)}"{current}>{label}</a>')
    nav_html = "\n".join(nav_links)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | KindPath Collective</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="{prefix}assets/style.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<div class="crisis-banner" role="region" aria-label="Urgent help">
  <div class="container">
    <p>In immediate danger? Call <a href="tel:000">000</a>. KindPath is not a crisis service &mdash; <a href="{prefix}get-help.html">see who to call for urgent help</a>.</p>
  </div>
</div>
<header class="site-header">
  <div class="container header-inner">
    <a href="{prefix}index.html" class="brand">
      <img src="{prefix}assets/kindpath-logo-name.png" alt="KindPath Collective" class="brand-logo" width="831" height="311">
    </a>
    <nav class="site-nav" aria-label="Primary">{nav_html}</nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="container footer-inner">
    <div>
      <img src="{prefix}assets/kindpath-logo-name.png" alt="KindPath Collective" class="footer-logo" width="831" height="311">
      <p class="footer-tagline">Advocacy and research, in planning, on Bundjalung Country.</p>
    </div>
    <div class="footer-contact">
      <p>Bundjalung Country, Northern NSW</p>
      <p>Nimbin NSW</p>
      <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p>ABN 29 486 496 313 &middot; INC2600382</p>
    </div>
  </div>
  <div class="container">
    <p class="footer-links"><a href="{prefix}get-help.html">Get help now</a><a href="{prefix}get-help.html#disclaimer">Not a crisis service</a><a href="{prefix}contact.html#referrals">Referrals</a></p>
    <p class="footer-legal">&copy; 2026 KindPath Collective Inc, an incorporated association. Not yet operating. Not a registered charity or a registered NDIS provider. Website wording updated {UPDATED}.</p>
  </div>
</footer>
</body>
</html>
"""


def planned_activities() -> str:
    """The two planned activities, as described to the ACNC on 16 December 2026."""
    return """
    <ul class="service-grid">
      <li class="service-card">
        <p class="card-tag">Planned</p>
        <h3>NDIS and allied service advocacy</h3>
        <p>Staying with a person across NDIS, health, housing, family and community services. Specialist services do the specialist work. Our job would be making sure the person isn&rsquo;t lost between them.</p>
      </li>
      <li class="service-card">
        <p class="card-tag">Planned</p>
        <h3>Social advocacy</h3>
        <p>One-to-one help for people who don&rsquo;t need an NDIS plan, or whose problems sit outside it. That could mean help with letters, forms and complaints, making calls together, or going along to appointments. It would be free.</p>
      </li>
    </ul>
"""


def build_home():
    body = f"""
<section class="hero">
  <div class="container">
    <h1>One steady presence between services</h1>
    <p class="hero-sub">Advocacy and research, in planning</p>
    <p class="hero-location">Bundjalung Country, Northern NSW</p>
    <div class="hero-actions">
      <a href="services.html" class="btn btn-primary">What we plan to do</a>
      <a href="research.html" class="btn btn-outline">Our research</a>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="status-title">
  <div class="container prose">
    <h2 id="status-title">Where we&rsquo;re at</h2>
{STATUS}
    <p>If you need help today, <a href="get-help.html">these services can help right now</a>.</p>
  </div>
</section>

<section class="section section-alt" aria-labelledby="purpose-title">
  <div class="container prose">
    <h2 id="purpose-title">Why KindPath</h2>
    <p>People often get passed between services, or caught in loops of hand-offs. There&rsquo;s rarely one organisation that can stay beside them the whole way, so their advocacy ends up fragmented too.</p>
    <p>We want to be that steady presence for adults in the Northern Rivers, and to understand why the gaps keep appearing.</p>
  </div>
</section>

<section class="section" aria-labelledby="plans-title">
  <div class="container">
    <h2 id="plans-title">What we plan to do</h2>
{planned_activities()}
    <p class="section-cta"><a href="services.html">More about our plans</a></p>
  </div>
</section>

<section class="section section-alt" aria-labelledby="research-title">
  <div class="container prose">
    <h2 id="research-title">What we&rsquo;re asking</h2>
    <p>How do people in the Northern Rivers, and the workers who support them, actually experience fragmented services? And how has that changed since the NDIS began?</p>
    <p><a href="research.html">Read about our research</a></p>
  </div>
</section>
"""
    (ROOT / "index.html").write_text(
        page(
            "Home",
            body,
            description="KindPath Collective is planning advocacy and research about fragmented services in the Northern Rivers, NSW. Not operating yet.",
        ),
        encoding="utf-8",
    )


def build_about():
    body = f"""
<section class="section page-header">
  <div class="container">
    <h1>Who we are</h1>
  </div>
</section>
<section class="section">
  <div class="container prose">
    <p>KindPath Collective is a small incorporated association based in Nimbin, on Bundjalung Country. We&rsquo;re planning advocacy for people who get lost between services, and research into why that happens.</p>

    <h2>Where we&rsquo;re at</h2>
{STATUS}

    <h2>Our founders</h2>
    <p>KindPath was co-founded by Samuel Cross and Tristina Hay, who are partners in life as well as in this work.</p>
    <ul>
      <li><strong>Sam</strong> has a Bachelor of Social Science (Social Welfare) and a Diploma of Disability, and is halfway through a Master of Social Work at Charles Sturt University. He has worked in disability services since 2014.</li>
      <li><strong>Tris</strong> is working towards a Diploma of Community Services.</li>
    </ul>

    <h2 id="separate">Our own work is separate</h2>
    <p>Sam and Tris each work as independent NDIS support workers, and Sam also provides support coordination. They do that as individual sole traders, under their own ABNs and their own agreements. It isn&rsquo;t KindPath&rsquo;s work, and KindPath receives nothing from it.</p>
    <p>None of that work would move into KindPath without committee approval, written agreements, and any NDIS registration it needs.</p>

    <h2>Why we&rsquo;ll stay small</h2>
    <p>Staying with someone takes time. When we start, we plan to keep a small caseload and work alongside other services, not try to replace them.</p>
  </div>
</section>
"""
    (ROOT / "about.html").write_text(
        page("About", body, active="about.html", description="Who is behind KindPath Collective, and where the organisation is up to."),
        encoding="utf-8",
    )


def build_services():
    body = f"""
<section class="section page-header">
  <div class="container">
    <h1>What we plan to do</h1>
  </div>
</section>

<section class="section">
  <div class="container prose">
{STATUS}
  </div>
</section>

<section class="section section-alt" aria-labelledby="activities-title">
  <div class="container">
    <h2 id="activities-title">Two kinds of advocacy</h2>
{planned_activities()}
  </div>
</section>

<section class="section">
  <div class="container prose">
    <h2>Who it would be for</h2>
    <p>Adults living in the Northern Rivers, including people in rural and remote areas who can&rsquo;t easily get to services.</p>

    <h2>How it would work</h2>
    <ul>
      <li><strong>By referral from another service</strong>, such as a support coordinator, GP or local community service, and only with the person&rsquo;s agreement.</li>
      <li><strong>The person decides.</strong> We&rsquo;d start with what matters to them, not the paperwork.</li>
      <li><strong>Private.</strong> We&rsquo;d share only what the person agrees to, with who they agree to, unless the law requires otherwise or someone&rsquo;s safety is at serious risk.</li>
      <li><strong>Honest about limits.</strong> If we were full, or not the right fit, we&rsquo;d say so straight away and help point to other options.</li>
    </ul>

    <h2>What we wouldn&rsquo;t do</h2>
    <p>We wouldn&rsquo;t give legal or financial advice. We&rsquo;re not a crisis or statutory service. No one would deliver supports through KindPath without a cleared NDIS Worker Screening Check.</p>
  </div>
</section>
"""
    (ROOT / "services.html").write_text(
        page(
            "What we plan to do",
            body,
            active="services.html",
            description="The advocacy KindPath Collective plans to offer adults in the Northern Rivers. Not operating yet.",
        ),
        encoding="utf-8",
    )


def build_research():
    body = """
<section class="section page-header">
  <div class="container">
    <h1>Research</h1>
  </div>
</section>
<section class="section">
  <div class="container prose">
    <div class="callout"><strong>Early days.</strong> This research is at the planning stage. We have no findings to report, and we&rsquo;re not recruiting participants.</div>

    <h2>The question</h2>
    <p>What is the reality of service fragmentation for workers and the people they support in the Northern Rivers, and how has it changed since the NDIS began?</p>
    <p>Put another way: what kind of fragmentation replaced what kind, and who carries the cost of the difference now?</p>

    <h2>Why it matters</h2>
    <p>When services don&rsquo;t connect, someone has to do the connecting. Often that&rsquo;s the person who needs the help, their family, or a worker doing it unpaid. We want to describe that work properly, so it can be seen and dealt with.</p>

    <h2>Where we&rsquo;re looking</h2>
    <p>Seven local government areas: Tweed, Byron, Ballina, Lismore, Richmond Valley, Kyogle and Clarence Valley.</p>

    <h2>How we&rsquo;ll go about it</h2>
    <ol>
      <li><strong>Public sources first.</strong> We&rsquo;re starting with published reports, inquiries and service information to map what exists and where the hand-offs are.</li>
      <li><strong>People only with ethics approval.</strong> We won&rsquo;t interview or survey anyone until the project has been through a proper ethics review.</li>
      <li><strong>No client information.</strong> We don&rsquo;t use information from Sam&rsquo;s or Tris&rsquo;s support work as research data.</li>
      <li><strong>Checked, then shared.</strong> We&rsquo;ll publish what we find once it has been checked, including anything that shows we were wrong.</li>
    </ol>

    <h2>Being straight about evidence</h2>
    <p>When we publish, we&rsquo;ll say which claims rest on solid sources, which are our own argument, and which are still untested.</p>

    <h2>Interested?</h2>
    <p>If you research or work in this area, we&rsquo;d like to hear from you. Email <a href="mailto:%s?subject=Research">%s</a>. Please don&rsquo;t send information that could identify a client.</p>
  </div>
</section>
""" % (EMAIL, EMAIL)
    (ROOT / "research.html").write_text(
        page("Research", body, active="research.html", description="KindPath's planned research into service fragmentation across the Northern Rivers, NSW."),
        encoding="utf-8",
    )


def build_contact():
    body = f"""
<section class="section page-header">
  <div class="container">
    <h1>Get in touch</h1>
  </div>
</section>
<section class="section">
  <div class="container prose">
    <div class="callout"><strong>Need help right now?</strong> KindPath is not a crisis or 24-hour service. In immediate danger, call <a href="tel:000">000</a>. For other urgent support, see <a href="get-help.html">Get help now</a>.</div>

    <h2 id="referrals">Referrals</h2>
    <p><strong>We&rsquo;re not taking referrals yet.</strong> KindPath isn&rsquo;t operating, so please don&rsquo;t send us anyone&rsquo;s personal details.</p>
    <p>If you&rsquo;re looking for support now:</p>
    <ul class="pathway-list">
      <li><strong>Already working with a service?</strong> Your support worker, support coordinator, case manager or GP can help you find an advocate.</li>
      <li><strong>Not connected to a service?</strong> For disability supports, the <a href="get-help.html">Disability Gateway</a> is a good first call. Your GP or local neighbourhood centre can help too.</li>
    </ul>
    <p>When we start, referrals will come from other services, with the person&rsquo;s agreement. We&rsquo;ll post the details here.</p>

    <h2>Contact details</h2>
    <ul class="contact-list">
      <li><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li><strong>Location:</strong> Nimbin NSW (Bundjalung Country)</li>
      <li><strong>ABN:</strong> 29 486 496 313</li>
      <li><strong>Incorporation number:</strong> INC2600382</li>
    </ul>
    <h2>Want to make a complaint or give feedback?</h2>
    <p>You can tell us directly, in whatever way is easiest for you. If your complaint is about NDIS supports from any provider, you can also contact
    the NDIS Quality and Safeguards Commission on <a href="tel:1800035544">1800 035 544</a>. See our
    <a href="policies/feedback-and-complaints-management-policy.html">Feedback and Complaints Management Policy</a>
    for the full detail.</p>
  </div>
</section>
"""
    (ROOT / "contact.html").write_text(
        page("Contact", body, active="contact.html", description="How to contact KindPath Collective. We are not taking referrals yet."),
        encoding="utf-8",
    )


def build_get_help():
    body = """<section class="section page-header">
  <div class="container">
    <h1>Get help now</h1>
  </div>
</section>
<section class="section">
  <div class="container prose">
    <div class="callout"><strong>If you or someone else is in immediate danger, call <a href="tel:000">000</a></strong> (police, ambulance, fire).</div>
    <p>KindPath is not a crisis or 24-hour service, and we may not see messages quickly. If you need help now, these services can help.</p>
    <h2>Right now, any time</h2>
    <ul class="help-list">
      <li><strong>Lifeline</strong> &mdash; <a href="tel:131114">13 11 14</a><span>Crisis support and suicide prevention, 24/7. Text and online chat also available.</span></li>
      <li><strong>13YARN</strong> &mdash; <a href="tel:139276">13 92 76</a><span>Crisis support for Aboriginal and Torres Strait Islander people, 24/7, from mob.</span></li>
      <li><strong>NSW Mental Health Line</strong> &mdash; <a href="tel:1800011511">1800 011 511</a><span>Links you with NSW Health mental health services, 24/7. Also for worried family, friends and workers.</span></li>
      <li><strong>1800RESPECT</strong> &mdash; <a href="tel:1800737732">1800 737 732</a><span>Sexual assault, domestic and family violence counselling, 24/7.</span></li>
      <li><strong>Kids Helpline</strong> &mdash; <a href="tel:1800551800">1800 55 1800</a><span>Counselling for young people aged 5 to 25, 24/7.</span></li>
      <li><strong>Child Protection Helpline (NSW)</strong> &mdash; <a href="tel:132111">132 111</a><span>If you think a child or young person is at risk of significant harm, 24/7.</span></li>
      <li><strong>Link2home</strong> &mdash; <a href="tel:1800152152">1800 152 152</a><span>NSW homelessness information and referral, 24/7.</span></li>
      <li><strong>Police (non-emergency)</strong> &mdash; <a href="tel:131444">131 444</a><span>Police assistance when it isn&rsquo;t an emergency.</span></li>
    </ul>
    <h2>Business hours</h2>
    <ul class="help-list">
      <li><strong>Disability Gateway</strong> &mdash; <a href="tel:1800643787">1800 643 787</a><span>Information and referral for people with disability, families and carers. Monday to Friday, 8am to 8pm AEST.</span></li>
    </ul>
    <h2>If you need an interpreter or relay</h2>
    <p>Call TIS National on <a href="tel:131450">131 450</a> and ask them to connect you to any service above. If you are deaf or have difficulty hearing or speaking, use the National Relay Service &mdash; TTY users call <a href="tel:133677">133 677</a>, Speak and Listen users call <a href="tel:1300555727">1300 555 727</a>, then ask for the number you need.</p>
    <h2 id="disclaimer">KindPath is not a crisis service</h2>
    <p>KindPath Collective is not operating yet. We are not a crisis line, emergency service or 24-hour service. If you are in danger, in distress, or need urgent help outside our hours, contact 000 or one of the services above.</p>
    <p>Using this website, or contacting us through it, does not create a client or support relationship with KindPath. Information on this site is general and isn&rsquo;t a substitute for advice about your own situation.</p>
    <p class="footer-note" style="color:var(--muted);font-size:13px">Numbers checked 24 September 2026. If a number doesn&rsquo;t work, call 000 in an emergency and <a href="contact.html">let us know</a> so we can fix it.</p>
  </div>
</section>
"""
    (ROOT / "get-help.html").write_text(
        page("Get help now", body, active="get-help.html", description="Urgent and after-hours help in NSW. KindPath Collective is not a crisis service."),
        encoding="utf-8",
    )


def build_policies():
    files = sorted(POLICIES_SRC.glob("*.md"))
    entries = []  # (number, title, slug)
    for f in files:
        m = re.match(r"(\d+)_(.+)", f.stem)
        num = int(m.group(1))
        try:
            raw_md = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            # markitdown's stdout redirect on Windows can mangle smart quotes into cp1252
            raw_md = f.read_text(encoding="cp1252")
        title_match = re.search(r"^#\s+(.+)$", raw_md, re.MULTILINE)
        title = title_match.group(1).strip() if title_match else f.stem
        slug = slugify(f.stem)
        entries.append((num, title, slug))

        html_body = markdown.markdown(raw_md, extensions=["extra", "sane_lists"])
        body = f"""
<section class="section page-header">
  <div class="container">
    <p class="breadcrumb"><a href="index.html">&larr; All policies</a></p>
  </div>
</section>
<section class="section">
  <div class="container prose policy-doc">
    {html_body}
  </div>
</section>
"""
        (POLICIES_OUT / f"{slug}.html").write_text(
            page(title, body, active="policies", description=f"{title} - KindPath Collective practice standards."),
            encoding="utf-8",
        )

    entries.sort(key=lambda e: e[0])
    by_module = []
    for mod_name, mod_range in MODULES:
        mod_entries = [e for e in entries if e[0] in mod_range]
        by_module.append((mod_name, mod_entries))

    list_html = ""
    for mod_name, mod_entries in by_module:
        items = "\n".join(
            f'<li><a href="{slug}.html">{num}. {title}</a></li>'
            for num, title, slug in mod_entries
        )
        list_html += f"""
    <div class="policy-module">
      <h3>{mod_name}</h3>
      <ul class="policy-list">
{items}
      </ul>
    </div>
"""

    body = f"""
<section class="section page-header">
  <div class="container">
    <h1>Our policies &amp; practice standards</h1>
  </div>
</section>
<section class="section">
  <div class="container prose">
    <p>KindPath isn&rsquo;t operating yet. These are the policies we&rsquo;ve prepared for when it does, written with the NDIS Practice Standards in mind. Having them here doesn&rsquo;t mean KindPath is registered with, or approved by, the NDIS Commission.</p>
    <p>Sam&rsquo;s and Tris&rsquo;s own support work is separate, and is covered by their own agreements with the people they support. <a href="../about.html#separate">More about that</a>.</p>
  </div>
</section>
<section class="section section-alt">
  <div class="container">
    <div class="policy-modules">
{list_html}
    </div>
  </div>
</section>
"""
    (POLICIES_OUT / "index.html").write_text(
        page("Our Policies", body, active="policies", description="The policies KindPath Collective has prepared for when it starts operating."),
        encoding="utf-8",
    )


def build_css():
    css = """
:root {
  --navy: #154A73;
  --yellow: #F7BC0D;
  --ink: #1a242c;
  --muted: #3d4c59;
  --bg: #f4f7f8;
  --surface: #ffffff;
  --border: #d5e0e8;
  --on-navy: #ffffff;
  --on-navy-soft: #e7eef3;
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
:target { scroll-margin-top: 11.5rem; }
body {
  margin: 0;
  font-family: -apple-system, 'Inter', system-ui, sans-serif;
  color: var(--ink);
  background: var(--bg);
  line-height: 1.6;
  font-size: 1.0625rem;
}
img { max-width: 100%; }
.container { width: min(67.5rem, 100%); margin-inline: auto; padding-inline: 1rem; }
a { color: var(--navy); text-decoration: underline; text-underline-offset: 0.15em; }
h1, h2, h3 { color: var(--navy); line-height: 1.25; text-align: left; }
h1 { font-size: clamp(1.75rem, 4vw + 1rem, 2.75rem); margin: 0 0 0.5rem; }
h2 { font-size: clamp(1.35rem, 1.5vw + 1rem, 1.7rem); margin: 0 0 1rem; }
h3 { font-size: 1.125rem; margin: 0 0 0.4rem; }

.skip-link {
  position: absolute;
  left: 0.75rem;
  top: 0;
  transform: translateY(-120%);
  background: var(--yellow);
  color: var(--navy);
  border: 2px solid var(--navy);
  padding: 0.6rem 0.9rem;
  z-index: 30;
  font-weight: 700;
  text-decoration: none;
}
.skip-link:focus { transform: none; top: 0.5rem; }

.site-header {
  background: var(--surface);
  border-bottom: 3px solid var(--navy);
  position: sticky;
  top: 0;
  z-index: 10;
}
.header-inner {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 0.25rem;
  padding-block: 0.75rem;
}
.brand-logo { display: block; height: 44px; width: auto; max-width: 70vw; }
.site-nav { display: flex; flex-wrap: wrap; gap: 0.15rem 0.85rem; width: 100%; }
.site-nav a {
  color: var(--muted);
  text-decoration: none;
  font-weight: 600;
  font-size: 1rem;
  min-height: 44px;
  display: inline-flex;
  align-items: center;
  padding: 0.35rem 0.1rem;
  border-bottom: 3px solid transparent;
}
.site-nav a:hover, .site-nav a.active { color: var(--navy); border-bottom-color: var(--navy); }

.hero { background: var(--navy); color: var(--on-navy); padding: 2.5rem 0 2.25rem; text-align: center; }
.hero h1, .hero h2, .hero h3 { color: var(--on-navy); text-align: center; }
.hero-sub { font-size: 1.25rem; color: var(--yellow); font-weight: 700; margin: 0 0 0.35rem; }
.hero-location { color: var(--on-navy-soft); margin: 0 0 1.5rem; font-size: 1rem; }
.hero-actions { display: flex; flex-direction: column; gap: 0.75rem; align-items: stretch; }

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  padding: 0.7rem 1.25rem;
  border-radius: 999px;
  text-decoration: none;
  font-weight: 700;
  font-size: 1rem;
  line-height: 1.2;
}
.btn-primary { background: var(--yellow); color: var(--navy); border: 2px solid var(--navy); }
.btn-primary:hover { background: #fff; }
.btn-outline { border: 2px solid var(--on-navy); color: var(--on-navy); background: transparent; }
.btn-outline:hover { background: rgba(255,255,255,.12); }

.section { padding: 2.5rem 0; }
.section-alt { background: var(--surface); border-top: 1px solid var(--border); border-bottom: 1px solid var(--border); }
.page-header { padding: 2rem 0 0.25rem; }
.page-header h1 { margin-bottom: 0; }

.promise-grid, .service-grid {
  list-style: none;
  padding: 0;
  margin: 1.25rem 0 0;
  display: grid;
  grid-template-columns: 1fr;
  gap: 1rem;
}
.promise-card, .service-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-top: 4px solid var(--navy);
  border-radius: 14px;
  padding: 1.15rem 1.15rem 1.25rem;
}
.card-tag { margin: 0 0 0.35rem; font-size: 0.9rem; font-weight: 700; color: var(--muted); }
.callout > :last-child { margin-bottom: 0; }
.callout ul { padding-left: 1.25rem; margin: 0 0 1rem; }
.section-cta { margin-top: 1.5rem; }
.section-cta a { font-weight: 700; }

.prose { max-width: 42rem; }
.prose h2 { margin-top: 2rem; }
.prose > h2:first-child { margin-top: 0; }
.prose p { margin: 0 0 1rem; }
.contact-list { list-style: none; padding: 0; }
.contact-list li { padding: 0.55rem 0; border-bottom: 1px solid var(--border); }

.policy-modules { display: grid; grid-template-columns: 1fr; gap: 1.5rem; }
.policy-module h3 { color: var(--navy); border-bottom: 3px solid var(--navy); padding-bottom: 0.4rem; }
.policy-list { list-style: none; padding: 0; margin: 0; }
.policy-list li { padding: 0.35rem 0; }
.policy-list a { color: var(--ink); }

.breadcrumb a { font-size: 0.95rem; color: var(--muted); }
.policy-doc { overflow-x: auto; }
.policy-doc h1 { font-size: 1.6rem; }
.policy-doc h2 { font-size: 1.15rem; margin-top: 1.6rem; }
.policy-doc ul, .policy-doc ol { padding-left: 1.25rem; }
.policy-doc table { width: 100%; border-collapse: collapse; margin: 1rem 0; font-size: 0.95rem; }
.policy-doc th, .policy-doc td { border: 1px solid var(--border); padding: 0.5rem 0.6rem; text-align: left; vertical-align: top; }
.policy-doc th { background: var(--bg); }

.site-footer { background: var(--navy); color: var(--on-navy-soft); padding: 2.5rem 0 1.25rem; margin-top: 2rem; }
.footer-inner { display: flex; flex-direction: column; gap: 1.5rem; }
.footer-logo {
  display: block;
  height: 44px;
  width: auto;
  max-width: 70vw;
  background: #fff;
  padding: 6px 8px;
  border-radius: 8px;
  margin-bottom: 0.75rem;
}
.footer-tagline { color: var(--yellow); font-weight: 700; margin: 0; max-width: 28rem; }
.footer-contact p { margin: 0.15rem 0; font-size: 1rem; }
.footer-contact a { color: var(--on-navy); }
.footer-legal {
  font-size: 0.875rem;
  color: var(--on-navy-soft);
  margin-top: 1.5rem;
  padding-top: 1rem;
  border-top: 1px solid rgba(255,255,255,.45);
}
.footer-links a {
  color: var(--on-navy);
  display: inline-block;
  margin: 0.15rem 1rem 0.15rem 0;
  padding-block: 0.45rem;
}

.crisis-banner { background: var(--navy); color: var(--on-navy); font-size: 1rem; }
.crisis-banner p { margin: 0; padding: 0.7rem 0; text-align: center; }
.crisis-banner a { color: var(--yellow); font-weight: 700; }
:focus-visible { outline: 3px solid var(--navy); outline-offset: 3px; }
.hero :focus-visible,
.site-footer :focus-visible,
.crisis-banner :focus-visible { outline-color: var(--yellow); }
.help-list { list-style: none; padding: 0; margin: 0 0 1.5rem; }
.help-list li { padding: 0.75rem 0; border-bottom: 1px solid var(--border); }
.help-list strong { color: var(--navy); }
.help-list a[href^="tel"] { font-weight: 700; }
.help-list span { display: block; color: var(--muted); font-size: 0.95rem; }
.callout {
  background: var(--surface);
  border: 1px solid var(--border);
  border-left: 4px solid var(--navy);
  border-radius: 10px;
  padding: 1rem 1.15rem;
  margin: 0 0 1.5rem;
}
.pathway-list { padding-left: 1.25rem; }
.pathway-list li { margin-bottom: 0.75rem; }

@media (min-width: 40rem) {
  .hero-actions { flex-direction: row; justify-content: center; }
  .hero-actions .btn { width: auto; }
  .service-grid { grid-template-columns: 1fr 1fr; }
}
@media (min-width: 48rem) {
  :target { scroll-margin-top: 6rem; }
  .container { padding-inline: 1.5rem; }
  .header-inner { flex-direction: row; align-items: center; justify-content: space-between; }
  .site-nav { width: auto; justify-content: flex-end; }
  .brand-logo, .footer-logo { height: 48px; }
  .section { padding: 4rem 0; }
  .hero { padding: 4.5rem 0 3.5rem; }
  .policy-modules { grid-template-columns: 1fr 1fr; gap: 2rem 3rem; }
  .footer-inner { flex-direction: row; justify-content: space-between; align-items: flex-start; }
}
@media (min-width: 64rem) {
  .promise-grid { grid-template-columns: repeat(3, 1fr); }
}
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
}
"""
    (ROOT / "assets").mkdir(exist_ok=True)
    (ROOT / "assets" / "style.css").write_text(css, encoding="utf-8")


if __name__ == "__main__":
    build_css()
    build_home()
    build_about()
    build_services()
    build_research()
    build_contact()
    build_get_help()
    build_policies()
    print("Built site into", ROOT)
