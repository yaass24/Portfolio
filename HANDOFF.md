# Portfolio handoff (for a new chat)

Owner: Yasmin Almomen. Final-year CIS student at Imam Abdulrahman Bin Faisal University.
Live site: https://yaass24.github.io/Portfolio/ (GitHub Pages, served from the `gh-pages` branch)
Repo: yaass24/Portfolio. Always push to both branches: `git push origin main main:gh-pages`.

**Talk to Yasmin in Saudi Arabic (Gulf dialect), keep replies short, and no emoji in the design.**

## How the site is built
- `index.html` is generated. Do not edit it by hand.
- The source is `src/build.py`, a Python script built from big f-strings (HTML + CSS + JS in one file). Run `python3 src/build.py` from the repo root and it rewrites `index.html`.
  - Inside the f-string, JS braces are doubled: `{{ }}`.
  - `T('arabic','english')` outputs `<span class="ar">…</span><span class="en">…</span>`.
  - `src/build.py` reads the existing `index.html` once to copy the `<meta og…>` block. Keep that block in `index.html`.
- `assets/` holds the logos and images.
  - Dark and light logo pairs are wired through `data-dark` and `data-light`, using the `SZ` and `LIGHT` dicts in `build.py`.
  - When you change an image, use a new file name (for example `-v5`) so phones don't show the old cached copy.
- Older designs are kept as branches: `theme-terminal` (this design, saved before the redesign), `theme-board-zoom`, `theme-bento` and others.

## Modes
- **Normal page (default):** desktop and phone are both a normal scrolling page. Sections have numbered headings: 01 About, 02 Projects, 03 Experience, 04 Contact. The nav at the top has About · Projects · Experience · Contact.
- **`?board`:** the zoomable board on desktop and the swipe deck on phone. Yasmin uses it to record LinkedIn videos.
- **`?intro`:** forces the intro to show. Normally it shows only on a visitor's first visit (stored in localStorage `introSeen`).
- **Intro:** a figure in hijab, seen from behind, at a desk with a laptop on a planet. The scene is night in dark mode and day in light mode. Clicking zooms into the laptop screen, then crossfades into the site.
- **Theme:** follows the visitor's local time: light from 5:00 to 17:59, dark otherwise. If the visitor clicked the toggle, their choice is stored (localStorage `theme`) and used instead. Language defaults to English, and `lang=ar` is stored if they switch.
- **Things Yasmin rejected:** snapping one card per screen, page-by-page sections (felt heavy and showed a side scrollbar), side dots navigation, scroll-linked tilt effects. She wants it light, fast and practical for HR, with no side scrollbar (it is hidden).

## Content (keep it accurate, never invent anything)
- **Hero:** "I build digital solutions for real problems", final-year CIS student. Buttons: Explore my work, Contact me.
- **Quote:** Crown Prince quote.
- **About:**
  - bio and motto
  - "My projects serve Vision 2030 programs": Quality of Life · Health Sector Transformation · Financial Sector Development · Human Capability Development
  - focus chips and tools
- **Vision 2030:** three pillars.
- **Projects:** each card has a logo, the name in English and Arabic, a hook, a description, Type / Tools / Status, and Try / Figma / GitHub links.
  - Hajar
  - Mu'een
  - Wadeh
  - Rawiyyah
  - DHAD ضاد: Game · React/TS/Vite · Live · try https://yaass24.github.io/DHAD/ · GitHub
  - KHALAF خَلَف: AI Language Model · Python/NLP/LLM · Research Prototype · no links yet · green logo
  - Upcoming projects: +2
  - More: Greno, EduTrack, FitPass+, two Power BI dashboards
- **Experience, learning:**
  - KAUST Academy · Bioinformatics, ongoing, with courses completed inside it via Coursera:
    - Fundamental Skills in Bioinformatics (KAUST)
    - Python Programming Essentials (Rice)
    - Linux Commands & Shell Scripting (IBM)
  - Completed:
    - AWS Solutions Architect – Associate (SAA-C03), a course completion and not the AWS exam
    - AI Foundations (OpenAI Academy)
    - Intro to UI/UX (Tarmiz)
    - Intro to AI & ML on Google Cloud (MCIT)
- **Experience, volunteering:** 181 hours in 2025–2026 (CCSIT Clubs, IAU), plus 5 clubs.
- **Experience, hackathons:** 6. Two are ongoing: Military Health DX and Nmkkn AI 2026.
- **Contact:** LinkedIn https://www.linkedin.com/in/yasmin-almomen-9a45a13a5 · GitHub https://github.com/yaass24 · Email yasssssmin38@gmail.com

## Still missing
- `assets/cv.pdf` and `assets/cv-en.pdf`. The CV buttons appear automatically once these files exist.
- Links for KHALAF and a Figma link for DHAD.

## Next task, requested but not started: redesign to the reference style
References are in `docs/refs/`. The main ones (Yasmin sent them again) are **ref2-pet-app.jpg** (cream app, black outlines, yellow buttons, colored pills, cartoon mascot) and **ref1-doodle-challenges.png** (yellow dotted background, line-art avatar, doodle shapes, hard shadows). ref3-language-app.png is secondary. The shared style:
- cream background (#fbf6e9-ish) with a subtle dot grid
- cards with thick black outlines (2–3px), big radius (~24px) and a hard offset shadow (5px 5px 0 #1d1d1b)
- yellow accent (#ffc933) for pill buttons, which also get a black border and a hard shadow
- a yellow marker highlight behind the name
- pastel colored pills and section tints: teal, pink, green, orange, blue
- small doodle shapes (pen-tool vector, triangle, squares)
- friendly rounded fonts: Lexend for Latin text and Baloo Bhaijaan 2 for Arabic
- **a line-art avatar of a girl wearing hijab**, used in the hero and the intro (Yasmin asked for the girl to be in hijab)
- also restyle the intro to match: a phone card with the avatar and a yellow start button, zooming into the site
- keep a dark mode variant: dark background, cream outlines, yellow shadow
- keep all content, modes and accessibility (contrast, focus states, reduced motion)
