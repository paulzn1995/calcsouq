# CalcSouq: working rules for agents

Live site: https://www.calcsouq.com (Vercel project `calcsouq-site`, root directory `site/`, deploys automatically on every push to `main`).
Owner: Paulson Jose (paulznjoz@gmail.com). Contact address on the site: contact@calcsouq.com.

## Build
- Everything in `site/` is generated. Never hand-edit `site/`; edit `build/` and rebuild:
  `python3 build/build.py site`  (settings come from `build/config.json`: url, adsense, slot, gsc)
- Calculators: `build/tools_uae.py`, `build/tools_trading.py`, `build/tools_india.py`, `build/tools_extra.py`, `build/tools_unique.py` (combined "Only on CalcSouq" tools; set `unique=True`, optional `sources=[(name, url)]`), `build/tools_photo.py` (photo resizer + preset landing pages), `build/tools_more.py` (everyday tools: image to PDF, age, percentage, SIP, compound interest, GST, dates, word counter, BMI). Translated pages: `build/i18n.py` (Hindi `hi`, Chinese `zh`, Russian `ru`; Malayalam `ml` lives in `build/ml.py`). To translate a tool, add its English label list to `KEYS` and an entry under the language with name/title/desc/keywords/h1/lede/card/body/faqs/tr. The build prints `<lang> miss:` for any label not found. Worldwide property cost tool: `build/tools_property.py` (country presets; India by state). Futures & options margin calculator (NSE, BSE, LME, CME, US options; lot sizes with a CHECKED date, margins always editable and linked to live exchange sources, never presented as live): `build/tools_margin.py`. Country tools for Chinese and Russian searchers (China salary tax, Russia NDFL, Russia property deduction, mortgage annuity vs equal principal): `build/tools_world.py`.
- Make tools international: where a rule differs by country, add a country selector (and state/region where it matters) with each rate editable, and default the country from the page language (hi/ml→India, zh→China, ru→Russia) or the visitor's time zone.
- Languages and search: every page has a header language switcher and hreflang links; a banner offers the visitor's browser language. The build writes sitemap.xml (with hreflang alternates), llms.txt (all tools in all languages, for AI assistants) and an IndexNow key file. Optional verification keys in config: `yandex`, `bing`, `baidu`.
- Guides: `build/articles.py` (one `A(...)` call per article; `tool` must be an existing calculator slug)
- Layout, theme, ads, search, share bar: `build/base.py`. Site search index is generated automatically from tools and guides.
- Design: clean product style (Inter, gold #f5c300 used sparingly). Keep copy plain and specific; avoid hype, slogans and generic marketing phrases.
- Longer second half, extra FAQs and sources for guides: `build/guides_more.py`. Page-specific text for photo pages: `_MORE` in `build/tools_photo.py`.
- Dates: `build/pagedates.py` + `build/page_dates.json` set "Updated" and sitemap dates from real content changes. Always commit `page_dates.json`; never bump dates by hand.
- `NOINDEX` in `build/build.py`: thin pages hidden from search and shown without ads. Expand the text, then remove the page from the list.
- Topic ideas waiting to be written: `build/backlog.md`

## Content rules
- Social content direction (Paulson, 24 Nov 2026): read `build/CONTENT_STRATEGY.md` before making any reel, Short or video. Curiosity first: new information people watch and share; cinematic 3D curiosity reels (Format A) daily when ElevenLabs credits allow; every post opens a curiosity gap and ends with a share or comment prompt.
- Reels and videos (Paulson's standing rule): viewers must be able to read everything in one viewing. Not too fast, not too slow: 18–25 s per reel, every line and number visible at least 3 s after it appears, at most 2 new text items at once, reveal holds 3–4 s, end card 4 s. Reference: build/reel_fed_hike.py (SLOW = 1.75).
- Positioning: CalcSouq is a general, worldwide site of free calculators and tools. In site-wide text (home, about, footer, descriptions, social posts) do not describe it as a site for expats, NRIs or Gulf/UAE residents, and do not say where it is made. Country-specific tools (UAE gratuity, Kerala land, NRI accounts) may name their country on their own pages.
- Facts that can change (laws, tax rates, fees, contract specs, session times) must be checked against a current source with web search before writing. If unsure, leave it out.
- Author (Paulson, 27 Dec 2026): show his name, Paulson Jose, on guides and the About page. Name only: never add his experience, job title or employer.
- AdSense rejected the site for "low value content" (Dec 2026). No empty ad boxes, no thin pages, no text copied between similar pages. Do not resubmit for him.
- Original writing only. No copied text, no fake reviews or testimonials, no invented statistics.
- Each guide: clear H1 that matches a real search question, 450–900 words, at least one worked example or table, 2–4 FAQs, links to its calculator.
- British spelling, plain English, short paragraphs.
- Never add content about gambling, adult topics, or anything against Google AdSense policies. Never write "click the ads" or place ads to look like content.
- No personalised investment advice; keep the existing disclaimers.

## Before every push
1. `python3 build/build.py site` must succeed.
2. Every page script must pass `node --check` and every page must load in headless Chrome without console errors or horizontal overflow at 375px.
3. Commit with a clear message and push to `main`.
