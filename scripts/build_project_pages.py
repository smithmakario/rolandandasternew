#!/usr/bin/env python3
"""Generate Roland & Aster project detail pages for Design 1 and Design 2."""

from __future__ import annotations

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

WHATSAPP_SVG = (
    '<svg class="h-7 w-7" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
    '<path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.435 9.884-9.884 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.89-11.893a11.821 11.821 0 00-3.48-8.413z" />'
    "</svg>"
)

WHATSAPP_LINK = (
    'href="https://wa.me/2348186248460?text=Hello%2C%20I%27d%20like%20to%20discuss%20a%20project%20with%20Roland%20%26%20Aster." '
    'target="_blank" rel="noopener noreferrer" '
    'class="whatsapp-fab fixed bottom-6 right-6 z-50 flex h-14 w-14 cursor-pointer items-center justify-center rounded-full bg-[#25D366] text-white shadow-lg transition-colors duration-200 hover:bg-[#1fb855]" '
    'aria-label="Chat on WhatsApp"'
)

PROJECTS = [
    {
        "slug": "ineh-mic-close-terraces",
        "title": "Ineh Mic Close Terraces",
        "area": "Lekki - Igbo Efon",
        "address": "2-4 Ineh Mic Close, Igbo Efon",
        "status": "completed",
        "type": "Terraces",
        "units": "3 bedroom semi-detached - all en-suite",
        "description": (
            "Units of 3 bedroom semi-detached terraces in Igbo Efon, Lekki - "
            "each home fully en-suite with state-of-the-art facilities throughout."
        ),
        "highlights": [
            "3 bedroom semi-detached terraces",
            "All en-suite bedrooms",
            "State-of-the-art facilities",
            "Prime Lekki - Igbo Efon location",
        ],
        "hero_label": "Replace: Ineh Mic Close, Lekki",
    },
    {
        "slug": "chief-mike-inegbese-close",
        "title": "Chief Mike Inegbese Close",
        "area": "Victoria Island",
        "address": "1145 Chief Mike Inegbese Close off Amodu Ojikwutu",
        "status": "completed",
        "type": "Apartments",
        "units": "24 x 3 bedroom apartments - all en-suite",
        "description": (
            "A landmark residential development on Chief Mike Inegbese Close, "
            "Victoria Island - 24 three-bedroom apartments, all en-suite, with "
            "top-of-the-range facilities."
        ),
        "highlights": [
            "24 x 3 bedroom apartments",
            "All en-suite layouts",
            "Top-of-the-range facilities",
            "Victoria Island address off Amodu Ojikwutu",
        ],
        "hero_label": "Replace: Inegbese Close, Victoria Island",
    },
    {
        "slug": "ologun-agbaje-residences",
        "title": "Ologun Agbaje Residences",
        "area": "Victoria Island",
        "address": "39 Ologun Agbaje Street",
        "status": "completed",
        "type": "Apartments + Penthouses",
        "units": "12 x 3 bedroom apartments + 2 automated 3 bedroom penthouses",
        "description": (
            "Premium residences at 39 Ologun Agbaje Street, Victoria Island - "
            "twelve three-bedroom apartments alongside two fully automated "
            "three-bedroom penthouses with world-class amenities."
        ),
        "highlights": [
            "12 x 3 bedroom apartments",
            "2 automated 3 bedroom penthouses",
            "World-class amenities",
            "Victoria Island prime street address",
        ],
        "hero_label": "Replace: Ologun Agbaje Street, VI",
    },
    {
        "slug": "peach-road-estate",
        "title": "Peach Road Estate",
        "area": "Lekki - Pinnock Beach",
        "address": "12A Peach Road, Pinnock Beach",
        "status": "completed",
        "type": "Detached",
        "units": "4 bedroom detached with pool and cinema",
        "description": (
            "A fully detached 4 bedroom home at 12A Peach Road, Pinnock Beach, "
            "Lekki - complete with private swimming pool and dedicated cinema house."
        ),
        "highlights": [
            "4 bedroom fully detached home",
            "Private swimming pool",
            "Dedicated cinema house",
            "Pinnock Beach, Lekki location",
        ],
        "hero_label": "Replace: Peach Road, Pinnock Beach",
    },
    {
        "slug": "chevy-view-terraces",
        "title": "Chevy View Terraces",
        "area": "Chevron - Chevy View Estate",
        "address": "43A Udeco Medical Road, Chevy View Estate",
        "status": "ongoing",
        "type": "Terraces",
        "units": "4 x 4 bedroom semi-detached terraces - all en-suite",
        "description": (
            "Four units of 4 bedroom semi-detached terraces at Chevy View Estate, "
            "Chevron - all en-suite, currently in development at 43A Udeco Medical Road."
        ),
        "highlights": [
            "4 x 4 bedroom semi-detached terraces",
            "All en-suite bedrooms",
            "Chevy View Estate, Chevron",
            "Currently in development",
        ],
        "hero_label": "Replace: Chevy View Estate, Chevron",
    },
]


def e(value: str) -> str:
    return escape(value, quote=True)


def status_label(status: str) -> str:
    return "Completed" if status == "completed" else "Ongoing"


def highlights_html(highlights: list[str], *, v2: bool) -> str:
    if v2:
        items = "".join(
            f'<li class="flex gap-3 text-sm text-charcoal/80">'
            f'<span class="mt-2 h-px w-4 shrink-0 bg-champagne" aria-hidden="true"></span>'
            f"<span>{e(item)}</span></li>"
            for item in highlights
        )
        return (
            f'<ul class="mt-6 space-y-4">{items}</ul>'
        )

    items = "".join(
        f'<li class="flex gap-3 text-sm text-charcoal/75">'
        f'<svg class="mt-0.5 h-4 w-4 shrink-0 text-champagne" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2" aria-hidden="true">'
        f'<path stroke-linecap="round" stroke-linejoin="round" d="M5 13l4 4L19 7" /></svg>'
        f"<span>{e(item)}</span></li>"
        for item in highlights
    )
    return f'<ul class="mt-6 space-y-3">{items}</ul>'


def sidebar_rows(project: dict) -> list[tuple[str, str]]:
    return [
        ("Status", status_label(project["status"])),
        ("Type", project["type"]),
        ("Units", project["units"]),
        ("Address", project["address"]),
        ("Area", project["area"]),
    ]


def generate_v1(project: dict) -> str:
    title = project["title"]
    slug = project["slug"]
    status = project["status"]
    ongoing_badge = ""
    if status == "ongoing":
        ongoing_badge = (
            '<span class="rounded-full border border-champagne/40 bg-champagne/90 px-3 py-1 '
            'text-[0.65rem] font-semibold uppercase tracking-widest text-charcoal">Ongoing</span>'
        )

    sidebar = "".join(
        f'<div class="border-b border-charcoal/10 py-4 last:border-b-0">'
        f'<p class="text-xs font-semibold uppercase tracking-widest text-charcoal/45">{e(label)}</p>'
        f'<p class="mt-1 text-sm text-charcoal">{e(value)}</p>'
        f"</div>"
        for label, value in sidebar_rows(project)
    )

    return f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="description" content="{e(title)} - Roland &amp; Aster Development Limited project portfolio." />
    <link rel="icon" href="../assets/images/logo-icon.svg" type="image/svg+xml" />
    <title>Roland &amp; Aster Development Limited | {e(title)}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
      tailwind.config = {{ theme: {{ extend: {{ colors: {{ black: "#000000", champagne: "#E6D19B", charcoal: "#231F20", offwhite: "#F2F2F2" }}, fontFamily: {{ sans: ["Montserrat", "system-ui", "sans-serif"] }}, letterSpacing: {{ widest2: "0.2em" }} }} }} }};
    </script>
    <link rel="stylesheet" href="../assets/css/custom.css" />
  </head>
  <body class="antialiased">
    <header class="fixed left-4 right-4 top-4 z-50">
      <nav id="site-nav" class="mx-auto flex max-w-7xl items-center justify-between rounded-2xl border border-white/10 bg-charcoal/95 px-5 py-3 backdrop-blur-md transition-shadow duration-200 md:px-8" aria-label="Main navigation">
        <a href="../index.html" class="group flex cursor-pointer items-center gap-3"><img src="../assets/images/logo-icon.svg" alt="" class="h-9 w-9" width="36" height="42" /><span class="hidden leading-tight sm:block"><span class="block text-[0.6rem] font-medium uppercase tracking-widest2 text-champagne">Roland &amp; Aster</span><span class="block text-[0.55rem] uppercase tracking-widest text-white/70">Development Limited</span></span></a>
        <div class="hidden items-center gap-8 lg:flex"><a href="../about.html" class="nav-link cursor-pointer text-xs font-medium uppercase tracking-widest text-white/80 hover:text-champagne">About</a><a href="../team.html" class="nav-link cursor-pointer text-xs font-medium uppercase tracking-widest text-white/80 hover:text-champagne">Team</a>
          <a href="../services.html" class="nav-link cursor-pointer text-xs font-medium uppercase tracking-widest text-white/80 hover:text-champagne">Services</a><a href="../portfolio.html" aria-current="page" class="nav-link is-active cursor-pointer text-xs font-medium uppercase tracking-widest text-white/80 hover:text-champagne">Portfolio</a><a href="../contact.html" class="nav-link cursor-pointer rounded-full border border-champagne/50 bg-champagne px-5 py-2.5 text-xs font-semibold uppercase tracking-widest text-charcoal transition-colors duration-200 hover:bg-white">Contact</a></div>
        <button id="menu-toggle" type="button" class="cursor-pointer rounded-lg p-2 text-champagne lg:hidden" aria-expanded="false" aria-controls="mobile-menu" aria-label="Toggle menu"><svg class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5"><path stroke-linecap="round" stroke-linejoin="round" d="M4 6h16M4 12h16M4 18h16" /></svg></button>
      </nav>
      <div id="mobile-menu" class="mx-auto mt-2 hidden max-w-7xl rounded-2xl border border-white/10 bg-charcoal p-6 lg:hidden"><div class="flex flex-col gap-4"><a href="../about.html" class="cursor-pointer text-sm font-medium uppercase tracking-widest text-white/80 hover:text-champagne">About</a><a href="../team.html" class="cursor-pointer text-sm font-medium uppercase tracking-widest text-white/80 hover:text-champagne">Team</a>
          <a href="../services.html" class="cursor-pointer text-sm font-medium uppercase tracking-widest text-white/80 hover:text-champagne">Services</a><a href="../portfolio.html" aria-current="page" class="nav-link is-active cursor-pointer text-sm font-medium uppercase tracking-widest text-white/80 hover:text-champagne">Portfolio</a><a href="../contact.html" class="cursor-pointer rounded-full border border-champagne/50 bg-champagne px-5 py-3 text-center text-xs font-semibold uppercase tracking-widest text-charcoal">Contact</a></div></div>
    </header>
    <main class="page-main">
      <section class="bg-offwhite py-16 md:py-24">
        <div class="mx-auto max-w-7xl px-4 md:px-8">
          <nav class="reveal mb-8 text-xs uppercase tracking-widest text-charcoal/50" aria-label="Breadcrumb">
            <a href="../portfolio.html" class="cursor-pointer transition-colors duration-200 hover:text-charcoal">Portfolio</a>
            <span class="mx-2" aria-hidden="true">/</span>
            <span class="text-charcoal">{e(title)}</span>
          </nav>

          <div class="reveal relative overflow-hidden rounded-2xl bg-charcoal">
            <div class="placeholder-image aspect-[21/9] w-full md:aspect-[16/7]">
              <span class="placeholder-label">{e(project["hero_label"])}</span>
            </div>
            {f'<div class="absolute right-4 top-4 z-10">{ongoing_badge}</div>' if ongoing_badge else ""}
          </div>

          <div class="reveal mt-12 grid gap-10 lg:grid-cols-12 lg:gap-12">
            <div class="lg:col-span-7">
              <p class="text-xs font-semibold uppercase tracking-widest2 text-charcoal/50">{e(project["area"])}</p>
              <h1 class="mt-2 text-3xl font-bold tracking-tight text-charcoal md:text-4xl">{e(title)}</h1>
              <p class="mt-6 text-sm leading-relaxed text-charcoal/75 md:text-base">{e(project["description"])}</p>
              <div class="mt-10">
                <h2 class="text-xs font-semibold uppercase tracking-widest text-charcoal/50">Project Highlights</h2>
                {highlights_html(project["highlights"], v2=False)}
              </div>
            </div>
            <aside class="lg:col-span-5">
              <div class="rounded-2xl border border-charcoal/10 bg-white p-6 md:p-8">
                <h2 class="text-xs font-semibold uppercase tracking-widest text-charcoal/50">Project Details</h2>
                <div class="mt-4">{sidebar}</div>
              </div>
            </aside>
          </div>
        </div>
      </section>

      <section class="bg-charcoal py-14">
        <div class="reveal mx-auto flex max-w-4xl flex-col items-center px-4 text-center md:px-8">
          <p class="text-xs uppercase tracking-widest text-white/60">Interested in {e(title)}?</p>
          <p class="mt-3 max-w-lg text-sm text-white/70">Speak with our team about availability, viewings, or investment opportunities for this development.</p>
          <div class="mt-6 flex flex-wrap justify-center gap-4">
            <a href="../contact.html" class="cursor-pointer rounded-full bg-champagne px-8 py-3 text-xs font-semibold uppercase tracking-widest text-charcoal transition-colors duration-200 hover:bg-white">Contact Us</a>
            <a href="https://wa.me/2348186248460?text=Hello%2C%20I%27d%20like%20to%20enquire%20about%20{e(title.replace(' ', '%20'))}." target="_blank" rel="noopener noreferrer" class="cursor-pointer rounded-full border border-white/30 px-8 py-3 text-xs font-semibold uppercase tracking-widest text-white transition-colors duration-200 hover:border-champagne hover:text-champagne">WhatsApp</a>
          </div>
        </div>
      </section>
    </main>
    <footer class="border-t border-white/10 bg-black py-16"><div class="mx-auto max-w-7xl px-4 md:px-8"><div class="flex flex-col gap-10 md:flex-row md:items-start md:justify-between"><div class="flex items-center gap-4"><img src="../assets/images/logo-icon.svg" alt="" class="h-10 w-10" width="40" height="47" /><div class="leading-tight"><p class="text-[0.65rem] font-medium uppercase tracking-widest2 text-champagne">Roland &amp; Aster</p><p class="text-[0.6rem] uppercase tracking-widest text-white/50">Development Limited</p></div></div><nav class="flex flex-wrap gap-6" aria-label="Footer navigation"><a href="../index.html" class="cursor-pointer text-xs uppercase tracking-widest text-white/50 transition-colors duration-200 hover:text-champagne">Home</a><a href="../about.html" class="cursor-pointer text-xs uppercase tracking-widest text-white/50 transition-colors duration-200 hover:text-champagne">About</a><a href="../team.html" class="cursor-pointer text-xs uppercase tracking-widest text-white/50 transition-colors duration-200 hover:text-champagne">Team</a>
            <a href="../services.html" class="cursor-pointer text-xs uppercase tracking-widest text-white/50 transition-colors duration-200 hover:text-champagne">Services</a><a href="../portfolio.html" class="cursor-pointer text-xs uppercase tracking-widest text-white/50 transition-colors duration-200 hover:text-champagne">Portfolio</a><a href="../contact.html" class="cursor-pointer text-xs uppercase tracking-widest text-white/50 transition-colors duration-200 hover:text-champagne">Contact</a><a href="../designs.html" class="cursor-pointer text-xs uppercase tracking-widest text-white/50 transition-colors duration-200 hover:text-champagne">Compare designs</a></nav></div><div class="mt-12 flex flex-col gap-4 border-t border-white/10 pt-8 md:flex-row md:items-center md:justify-between"><p class="text-xs text-white/40">&copy; <span id="current-year"></span> Roland &amp; Aster Development Limited. All rights reserved.</p><p class="text-xs text-white/40">Lagos, Nigeria</p></div></div></footer>
    <a {WHATSAPP_LINK}>{WHATSAPP_SVG}</a>
    <script src="../assets/js/main.js"></script>
  </body>
</html>
"""


def generate_v2(project: dict) -> str:
    title = project["title"]
    status = project["status"]
    ongoing_badge = ""
    if status == "ongoing":
        ongoing_badge = (
            '<span class="absolute right-3 top-3 border border-champagne/50 bg-champagne px-2 py-1 '
            'text-[0.6rem] font-semibold uppercase tracking-widest text-charcoal">Ongoing</span>'
        )

    sidebar = "".join(
        f'<div class="border-b border-charcoal/10 py-4 last:border-b-0">'
        f'<p class="text-[0.65rem] font-medium uppercase tracking-widest text-charcoal/45">{e(label)}</p>'
        f'<p class="mt-1 text-sm text-charcoal">{e(value)}</p>'
        f"</div>"
        for label, value in sidebar_rows(project)
    )

    return f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="description" content="{e(title)} - Roland &amp; Aster Design 2 project portfolio." />
    <link rel="icon" href="../../assets/images/logo-icon.svg" type="image/svg+xml" />
    <title>Roland &amp; Aster | Design 2 - {e(title)}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
      tailwind.config = {{ theme: {{ extend: {{ colors: {{ black: "#000000", champagne: "#E6D19B", charcoal: "#231F20", offwhite: "#F2F2F2" }}, fontFamily: {{ sans: ["Montserrat", "system-ui", "sans-serif"] }}, letterSpacing: {{ widest2: "0.2em", widest3: "0.35em" }} }} }} }};
    </script>
    <link rel="stylesheet" href="../assets/css/custom.css" />
  </head>
  <body class="antialiased">
    <header id="site-header" class="fixed left-0 right-0 top-0 z-50 border-b border-white/10 bg-black transition-shadow duration-200"><div class="mx-auto flex max-w-[90rem] items-center justify-between px-4 py-4 md:px-8"><a href="../index.html" class="flex cursor-pointer items-center gap-3"><img src="../../assets/images/logo-icon.svg" alt="" class="h-8 w-8" width="32" height="37" /><span class="hidden leading-tight sm:block"><span class="block text-[0.55rem] font-medium uppercase tracking-widest2 text-champagne">Roland &amp; Aster</span><span class="block text-[0.5rem] uppercase tracking-widest text-white/50">Development Limited</span></span></a><nav class="hidden items-center gap-8 lg:flex" aria-label="Main navigation"><a href="../about.html" class="nav-link cursor-pointer text-[0.65rem] font-medium uppercase tracking-widest text-white/70 hover:text-champagne">About</a><a href="../team.html" class="nav-link cursor-pointer text-[0.65rem] font-medium uppercase tracking-widest text-white/70 hover:text-champagne">Team</a><a href="../services.html" class="nav-link cursor-pointer text-[0.65rem] font-medium uppercase tracking-widest text-white/70 hover:text-champagne">Services</a><a href="../portfolio.html" aria-current="page" class="nav-link is-active cursor-pointer text-[0.65rem] font-medium uppercase tracking-widest text-white/70 hover:text-champagne">Portfolio</a><a href="../contact.html" class="nav-link cursor-pointer border border-champagne/60 px-5 py-2 text-[0.65rem] font-semibold uppercase tracking-widest text-champagne transition-colors duration-200 hover:bg-champagne hover:text-charcoal">Contact</a></nav><button id="menu-toggle" type="button" class="cursor-pointer p-2 text-champagne lg:hidden" aria-expanded="false" aria-controls="mobile-menu" aria-label="Toggle menu"><svg class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5"><path stroke-linecap="round" stroke-linejoin="round" d="M4 6h16M4 12h16M4 18h16" /></svg></button></div><div id="mobile-menu" class="hidden border-t border-white/10 bg-black px-4 py-6 lg:hidden"><div class="flex flex-col gap-4"><a href="../about.html" class="cursor-pointer text-sm uppercase tracking-widest text-white/70">About</a><a href="../team.html" class="cursor-pointer text-sm uppercase tracking-widest text-white/70">Team</a><a href="../services.html" class="cursor-pointer text-sm uppercase tracking-widest text-white/70">Services</a><a href="../portfolio.html" aria-current="page" class="nav-link is-active cursor-pointer text-sm uppercase tracking-widest text-white/70">Portfolio</a><a href="../contact.html" class="cursor-pointer border border-champagne/60 px-5 py-3 text-center text-xs uppercase tracking-widest text-champagne">Contact</a></div></div></header>
    <main class="pt-[4.25rem]">
      <section class="bg-offwhite py-16 md:py-24">
        <div class="mx-auto max-w-[90rem] px-4 md:px-8">
          <nav class="reveal mb-8 text-[0.65rem] uppercase tracking-widest text-charcoal/45" aria-label="Breadcrumb">
            <a href="../portfolio.html" class="cursor-pointer transition-colors duration-200 hover:text-charcoal">Portfolio</a>
            <span class="mx-2" aria-hidden="true">/</span>
            <span class="text-charcoal">{e(title)}</span>
          </nav>

          <div class="reveal relative">
            <div class="placeholder-image aspect-[21/9] w-full md:aspect-[16/7]">
              <span class="placeholder-label">{e(project["hero_label"])}</span>
            </div>
            {ongoing_badge}
          </div>

          <div class="reveal mt-12 grid gap-10 border-t border-charcoal/10 pt-12 lg:grid-cols-12 lg:gap-12">
            <div class="lg:col-span-7">
              <p class="text-[0.65rem] font-medium uppercase tracking-widest2 text-charcoal/40">{e(project["area"])}</p>
              <h1 class="mt-2 text-3xl font-bold text-charcoal md:text-4xl">{e(title)}</h1>
              <p class="mt-6 text-sm leading-relaxed text-charcoal/75 md:text-base">{e(project["description"])}</p>
              <div class="mt-10">
                <h2 class="text-[0.65rem] font-medium uppercase tracking-widest text-charcoal/40">Project Highlights</h2>
                {highlights_html(project["highlights"], v2=True)}
              </div>
            </div>
            <aside class="lg:col-span-5">
              <div class="border border-charcoal/10 bg-white p-6 md:p-8">
                <h2 class="text-[0.65rem] font-medium uppercase tracking-widest text-charcoal/40">Project Details</h2>
                <div class="mt-4">{sidebar}</div>
              </div>
            </aside>
          </div>
        </div>
      </section>

      <section class="border-t border-charcoal/10 bg-charcoal py-14">
        <div class="reveal mx-auto flex max-w-4xl flex-col items-center px-4 text-center md:px-8">
          <p class="text-[0.65rem] uppercase tracking-widest3 text-white/55">Interested in {e(title)}?</p>
          <p class="mt-3 max-w-lg text-sm text-white/70">Speak with our team about availability, viewings, or investment opportunities for this development.</p>
          <div class="mt-6 flex flex-wrap justify-center gap-4">
            <a href="../contact.html" class="cursor-pointer border border-champagne/60 bg-champagne px-8 py-3 text-[0.65rem] font-semibold uppercase tracking-widest text-charcoal transition-colors duration-200 hover:bg-white">Contact Us</a>
            <a href="https://wa.me/2348186248460?text=Hello%2C%20I%27d%20like%20to%20enquire%20about%20{e(title.replace(' ', '%20'))}." target="_blank" rel="noopener noreferrer" class="cursor-pointer border border-white/30 px-8 py-3 text-[0.65rem] font-semibold uppercase tracking-widest text-white transition-colors duration-200 hover:border-champagne hover:text-champagne">WhatsApp</a>
          </div>
        </div>
      </section>
    </main>
    <footer class="border-t border-white/10 bg-black py-12"><div class="mx-auto flex max-w-[90rem] flex-col gap-8 px-4 md:flex-row md:items-center md:justify-between md:px-8"><div class="flex items-center gap-3"><img src="../../assets/images/logo-icon.svg" alt="" class="h-9 w-9" width="36" height="42" /><div class="leading-tight"><p class="text-[0.6rem] font-medium uppercase tracking-widest2 text-champagne">Roland &amp; Aster</p><p class="text-[0.55rem] uppercase tracking-widest text-white/45">Development Limited</p></div></div><nav class="flex flex-wrap gap-5" aria-label="Footer navigation"><a href="../index.html" class="text-[0.65rem] uppercase tracking-widest text-white/35 transition-colors duration-200 hover:text-champagne">Home</a><a href="../about.html" class="text-[0.65rem] uppercase tracking-widest text-white/35 transition-colors duration-200 hover:text-champagne">About</a><a href="../team.html" class="text-[0.65rem] uppercase tracking-widest text-white/35 transition-colors duration-200 hover:text-champagne">Team</a><a href="../services.html" class="text-[0.65rem] uppercase tracking-widest text-white/35 transition-colors duration-200 hover:text-champagne">Services</a><a href="../portfolio.html" class="text-[0.65rem] uppercase tracking-widest text-white/35 transition-colors duration-200 hover:text-champagne">Portfolio</a><a href="../contact.html" class="text-[0.65rem] uppercase tracking-widest text-white/35 transition-colors duration-200 hover:text-champagne">Contact</a><a href="../../designs.html" class="text-[0.65rem] uppercase tracking-widest text-white/35 transition-colors duration-200 hover:text-champagne">Compare designs</a></nav><p class="text-[0.65rem] text-white/35">&copy; <span id="current-year"></span> Roland &amp; Aster Development Limited - Lagos, Nigeria</p></div></footer>
    <a {WHATSAPP_LINK}>{WHATSAPP_SVG}</a>
    <script src="../assets/js/main.js"></script>
  </body>
</html>
"""


def write_pages() -> list[Path]:
    v1_dir = ROOT / "projects"
    v2_dir = ROOT / "v2" / "projects"
    v1_dir.mkdir(parents=True, exist_ok=True)
    v2_dir.mkdir(parents=True, exist_ok=True)

    generated: list[Path] = []

    for project in PROJECTS:
        slug = project["slug"]

        v1_path = v1_dir / f"{slug}.html"
        v1_path.write_text(generate_v1(project), encoding="utf-8")
        generated.append(v1_path)

        v2_path = v2_dir / f"{slug}.html"
        v2_path.write_text(generate_v2(project), encoding="utf-8")
        generated.append(v2_path)

    return generated


def main() -> None:
    generated = write_pages()
    print(f"Generated {len(generated)} project pages:")
    for path in generated:
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
