# KindPath Collective — Public Website

Static site for KindPath Collective Inc, an incorporated association in the
Northern Rivers, NSW, planning advocacy and research. It is not operating yet.

## Structure

- `content/policies/*.md` — source text for each practice-standard/policy
  page, extracted from the organisation's governance folio. Edit these,
  not the generated HTML.
- `build.py` — static site generator. Regenerates every `.html` file from
  the templates and content in this script plus `content/policies/`.
- `assets/` — logo and stylesheet.
- `policies/` — generated policy pages (do not hand-edit; rebuild instead).
- `index.html`, `about.html`, `services.html`, `research.html`, `contact.html`, `get-help.html` — generated
  top-level pages (do not hand-edit; rebuild instead).

## Editing content

Home/About/Services/Contact/Get Help copy lives directly in `build.py` (see the
`build_home`, `build_about`, `build_services`, `build_research`, `build_contact`, `build_get_help`
functions).
Policy copy lives in `content/policies/*.md` — edit the markdown, then
rebuild.

## Building

```bash
python build.py
```

Regenerates all HTML from the current content. Install the one dependency
first:

```bash
pip install -r requirements.txt
```

## Previewing locally

```bash
python -m http.server 8090
```

Then open http://localhost:8090.

## Deploying

This is plain static HTML/CSS with no server-side dependency — deploy the
whole repo root to any static host (GitHub Pages, Netlify, Cloudflare
Pages, etc.).

## Content provenance note

Public wording follows KindPath's 16 December 2026 reply to the ACNC. KindPath
Collective Inc is not operating. The founders' NDIS support work is their own
sole-trader work and is not KindPath's. The policy pages are prepared for when
KindPath starts. Keep that framing until the facts change.

Never put details of a real participant's situation in a policy, even unnamed.
