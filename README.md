# DatumX Geomatics — site aligned to the DXG logo

Drop these into your web root. No build step, no dependencies.

```
index.html  about.html  vision-mission.html  services.html
approach.html  technology.html  industries.html  contact.html
style.css   script.js   img/datumx-logo.jpg
```

---

## 1. The palette now comes from the logo, not the profile PDF

I sampled the artwork you sent rather than trusting the earlier tokens. **Your logo has
no orange in it.** The accent is red — the two rules flanking GEOMATICS and the four
dividers in MAP | MEASURE | MODEL | MANAGE. The previous build used `#FF5A1F` from the
corporate profile PDF; every instance is now red.

| Token | Hex | Sampled from | Contrast |
|---|---|---|---|
| Navy | `#013648` | D, G and DATUMX letterforms | cream on navy 11.6:1 |
| Cream | `#F3F3E7` | the X swoosh, GEOMATICS | — |
| Teal | `#12BBB4` | skyline, drone beam, map pin | 5.4:1 on navy |
| Red | `#C63A33` | GEOMATICS rules, tagline dividers | 4.6:1 on cream, 5.2:1 under white |
| Teal (text) | `#0B7C77` | accessible teal for light backgrounds | 4.5:1 on cream |

The system rule: **teal speaks on navy, red speaks on cream.** Each fails contrast on the
other ground, so neither is used there as text.

Type is Archivo set at width 118–124. Your logo's lettering is a wide, squared geometric
sans, and Archivo's variable width axis gets close to it — which is why headlines and the
`DATUMX` lockup are set expanded rather than at normal width.

## 2. Home page rebuilt on the reference site's structure

Following designbyroar.com section for section, mapped onto your content:

| Roar | DatumX |
|---|---|
| Full-screen video hero + "Scroll down" | Full-screen point-cloud scan + scroll cue |
| "we create spaces / that tell stories" — huge words on colour shapes | **MAP · MEASURE · MODEL · MANAGE** — your own tagline as the page spine |
| Big logo + one-line studio description | Lockup + positioning line |
| Sector list with hover reveal | Eight sectors, hover fills navy |
| 13+ years / 350+ projects stat block | Your four numbers |
| Four icon differentiators | Four reasons teams come back |
| Featured Projects, numbered 1/2/3 | Five disciplines, numbered 01–05 |

Your tagline turning out to be four verbs was lucky — it maps exactly onto Roar's
sequence of statement panels, so the homepage spine is your own brand line rather than
borrowed copy.

**The hero** samples the Dubai skyline drawn inside your logo — Burj Al Arab, Burj
Khalifa, the Museum of the Future torus, a tower cluster, terrain contours, a survey drone
with a LiDAR fan and a GNSS orbit trace — into ~6,800 points, then runs a registration
sweep across it. Five red control targets appear as the sweep passes them. It honours
`prefers-reduced-motion` and drops density on small screens.

## 3. Two things about the logo file you should know

**It can't be cleanly cut out.** The supplied JPEG has a baked-in grey vignette and drop
shadow. I tried keying it out; the cream elements are the same value as the background in
places, so the wordmark either disappears or keeps a grey halo. The header, footer and
hero therefore use a CSS/SVG rebuild of the lockup — an X-swoosh mark plus `DATUMX` and
`GEOMATICS` set in type — which is crisp at any size and works on navy. **Send me the
vector source (.ai, .eps or .svg) and I'll swap the real artwork in.**

**GEOMATICS sits at 2.39:1 against its own backdrop.** Cream `#F5F7F1` on grey `#9FA2A5`
— well under the 4.5:1 minimum. It only reads because of the mid-grey vignette behind it,
which means the logo breaks on white and on navy differently. Ask your designer for three
locked variants: one for light grounds (navy GEOMATICS), one for dark (cream), and a
single-colour version for stamps and drawing title blocks. `img/datumx-logo.jpg` ships as
supplied for the social preview image.

One note on the second file you sent: `white_image.jpg` is byte-for-byte identical to the
first upload — same 1264×843 artwork, same grey vignette, same 2.39:1 on GEOMATICS. It
doesn't solve the white-background problem, so nothing changed on the strength of it.

## 4. Service detail pages

Each of the five service cards now carries a **Read more** link, and the whole tile is
clickable — the link's `::after` stretches over the card, so the target is the full tile
rather than a few words of text. The same link sits on the numbered list on the home page.

Five new pages sit behind them:

```
reality-capture.html        scan-to-bim.html
engineering-surveying.html  digital-surveying.html
inspection-services.html
```

Each follows the same structure: masthead with breadcrumb, an intro with an "At a glance"
spec panel, the parts of the service as cards, a four-step "How it runs" band, typical
applications and deliverable formats side by side, then the other four services as a
cross-link list. They inherit `services.html` as the active nav item, so the top navigation
stays a flat seven items rather than growing a dropdown.

The copy on these pages is written from what your existing site already claimed, extended
to page length. **It is the part of this build most in need of your review** — it describes
how you work, and I wrote it from the outside. Read `scan-to-bim.html` first: the LOD
discussion and the deviation-reporting claim are the two places I've been most specific
about your process.

## 5. Service imagery

Each service now carries an image — on the card in the services grid, on the numbered row
on the home page, and as a full-width band under the masthead on its own page.

**These are generated, not photographed.** You have no project photography yet, and putting
stock or web-sourced images on a commercial site is a licensing exposure I won't hand you.
So each one is a point-cloud render built in the same visual language as the hero canvas:
navy ground, cream and teal points, red control targets.

| Image | What it depicts |
|---|---|
| Reality Capture | A scanner on a tripod sweeping a building elevation, arcs radiating onto the face |
| Scan-to-BIM | The same building section twice — raw noisy cloud on the left, clean model on the right, red transition line between |
| Engineering Surveying | Contoured ground with a control traverse between surveyed stations, total station and levelling staff |
| Digital Surveying | A triangulated terrain mesh with extruded blocks, structured as twin geometry |
| Inspection Services | A drone working a façade grid, with located defects circled in red |

Files are `img/svc-*.png`, 1200×675, quantized to a 96-colour palette — 51–110 KB each,
396 KB for all five.

**Swap these for real photography the moment you have it.** The markup is a plain `<img>`
inside `.card-media` / `.feat-media` / `.page-media`, all set to `object-fit: cover`, so any
16:9 photo drops straight in with no CSS changes. A real point-cloud screenshot or Revit
view of an actual DatumX project will always beat a generated illustration — the
illustrations are a placeholder that doesn't embarrass you, not a destination.

Generators are kept at `make_service_art.py` and `make_circle_art.py` in case you want more
(an approach-page header, an about-page band) in the same style.

## 6. Home page circles, drone and pin cursor

**The four discs beside the manifesto panels** now carry artwork instead of flat colour.
Each is a square point-cloud render masked into the organic blob shape, tinted with its
panel's tone (`mix-blend-mode: screen` at 26%) and ringed in that colour:

| Disc | What it shows |
|---|---|
| Map | Contoured ground with a control traverse running between five surveyed stations |
| Measure | A scanner sweeping a building face, with a dimension line drawn across it |
| Model | An isometric BIM frame of slabs and columns, built out of a ghosted point cloud |
| Manage | A building in plan with monitored assets reporting in, and repeat-survey rings |

Content is kept inside an inscribed circle so the blob mask never clips anything that
matters. Files are `img/circle-*.png`, 900×900, 36–63 KB each.

**A drone crosses the hero** in front of the point cloud and behind the lockup — the same
aircraft that appears in your logo, with spinning rotors, a gimbal camera and a teal LiDAR
beam pulsing beneath it. It flies edge to edge over 38 seconds with a slow bob and tilt.
Under `prefers-reduced-motion` it parks on the left and stops moving.

**The cursor is now the logo's location pin.** The pin tip sits exactly on the pointer, so
it points at what you're pointing at, with a pulse ring at the contact point and the live
E/N readout beside it. It turns red over anything interactive and swaps its outline to
cream over navy bands. Touch devices get the normal system cursor.

## 7. Home page section removal and colour realignment

The "Five disciplines" featured block and the closing CTA band have been removed from
`index.html`. The home page now runs:

```
scan-hero (navy) > manifesto (cream) > statement (navy)
  > sector list (cream) > stats + differentiators (navy)
```

Alternating cleanly, no two grounds of the same value touching.

**Three colour corrections came out of the realignment:**

1. **The manifesto discs used four tones; your logo only has two accents.** Model was
   ringed in cream — invisible against the cream page — and Manage duplicated Map's teal.
   The four now alternate teal / red / teal / red, which is the whole accent range the
   logo actually contains. Inventing a third and fourth accent would have put colours on
   the site that aren't in your brand. Each disc gets its own blob geometry instead, so
   the repeat reads as rhythm rather than a mistake.

2. **The page now ends on a navy section sitting directly on the navy footer** — only one
   value step apart (`#013648` to `#01242F`), which reads as a single muddy dark block.
   The footer takes a 2px red top rule, echoing the rules flanking GEOMATICS in your logo.

3. **Two navy sections stacking back to back** (About and Vision & mission both do this,
   where a navy band is followed by the navy CTA). A general rule steps the second one to
   `--navy-deep` with a hairline join and tighter top padding, so it reads as a closing
   plate rather than eight more rems of the same dark field.

**Two things the removal cost you, worth deciding on deliberately:**

- **The home page no longer links to any of the five service detail pages.** They're now
  reachable only via Services in the top nav, then a card. That's one extra click for every
  visitor and one fewer internal link for each page — which matters for search.
- **There's no call to action at the foot of the home page.** "Request a quote" still sits
  in the fixed header and in the hero, so a visitor is never stranded, but the page now
  ends on a stat block rather than an ask. Most people who read to the bottom are the ones
  most ready to enquire.

The `.feat` / `.feat-media` / `.featured` styles and the `featured_html()` generator are
left in place, so restoring either block is an uncomment away rather than a rebuild.

## 8. The real logo is now in the hero — and it works

The CSS lockup in the hero is replaced with your actual artwork. I solved the keying
problem I'd previously said couldn't be solved; here's what changed.

**The key.** The separator I'd missed is warmth. Your cream elements are warm — the X
swoosh, GEOMATICS and the linework all sit at R−B between +1 and +12. The grey vignette is
*cool*, 0 to −7, and the drop shadow is −58. So the matte is: saturated ink (navy, teal,
red) OR warm bright ink. The vignette and the shadow both fall out on the same test, which
is why earlier attempts kept leaving halos. Plus a close/open pass for JPEG specks and a
component filter that removed three stray marks in the left margin.

**The recolour.** Keying alone wasn't enough: your letterforms are navy `#013648`, which
is *exactly* the hero background, so a clean cut-out gave hollow, invisible letters. Two
variants now exist:

| File | Ground | Treatment |
|---|---|---|
| `datumx-logo-reversed.png/.webp` | Navy — used in the hero | D/G/DATUMX → cream, X swoosh + GEOMATICS → teal |
| `datumx-logo-light.png/.webp` | Cream — supplied, not yet used on the site | Navy stays navy, X swoosh + GEOMATICS → `#0B7C77` deep teal |

Making the X teal on the dark variant matches how the CSS lockup already treated it, and it
fixes the 2.39:1 GEOMATICS problem in both directions — that element now passes on whichever
ground it sits on.

**Weight.** At `fetchpriority="high"` this is the LCP image, so it's served as WebP (75 KB)
with a PNG fallback (340 KB) through a `<picture>` element. Colour-quantized to 64 and the
alpha feather posterized to 16 steps.

Two things to be aware of:

- **The header and footer still use the SVG mark plus type,** not the raster logo. At 34px
  the full lockup would be an illegible smudge — GEOMATICS is already only 8px tall in the
  source. That's the correct call for a small lockup, but it means the header and the hero
  aren't literally the same artwork.
- **These are derived from a 1264×843 JPEG.** The X swoosh carries some visible blocking
  along its edges at hero size. Vector source would remove that and let me generate both
  variants exactly rather than by classification. It's still the outstanding item.

## 9. The logo, background removed

The white background is gone. Three cut-outs ship, all transparent PNG + WebP:

| File | Colours | Use |
|---|---|---|
| `datumx-logo-transparent` | exactly as supplied | mid-tone grounds, print, anywhere you want the artwork untouched |
| `datumx-logo-reversed` | navy → cream, cream → teal | dark grounds — **this is what the hero uses** |
| `datumx-logo-light` | navy stays, cream → `#0B7C77` | light grounds |

**Optical centring.** The CSS was already centring the logo correctly — `.lk-logo` has
`margin:0 auto` inside a flex-centred hero, so the *box* sat dead centre. The artwork
didn't, because the G's swoosh tail, the orbit arc and the satellite all extend right with
nothing balancing them on the left. Measured against the box centre:

```
DXG monogram      +87px      GEOMATICS   +61px
DATUMX wordmark   +59px      tagline     +45px
```

The fix is in the asset, not the CSS: 126px of transparency added to the right edge of all
three variants, which moves the box centre onto the lockup's optical centre. All three now
measure 0.0px off. Doing it in the file rather than with a CSS nudge means it stays centred
everywhere the logo is used — header, footer, social preview, print — instead of only where
a correction has been applied. Intrinsic size is now 1268×745, and the `width`/`height`
attributes in the markup were updated to match.

**How the key works.** The separator is warmth. Your cream elements are warm — the X
swoosh, GEOMATICS and the linework sit at R−B between +1 and +12. The grey vignette is
*cool*, 0 to −7, and the drop shadow is −58. So the matte is: saturated ink, or warm bright
ink. Vignette and shadow both fall out on the same test. Then a close/open pass for JPEG
specks and a component filter for three stray marks in the left margin.

**Why the hero doesn't use your original colours.** I tested it rather than assuming, and
measured the weakest element in each option against the navy hero:

| | tagline (navy in source) | GEOMATICS (cream in source) |
|---|---|---|
| Cut-out, true colour | 4.40:1 fail | 6.86:1 pass |
| Cut-out + light halo behind it | 1.31:1 fail | 2.68:1 fail |
| Reversed variant | **9.02:1 pass** | **5.36:1 pass** |

The halo idea is the interesting failure. Lifting the ground to mid-tone to rescue the navy
tagline simultaneously destroys the cream GEOMATICS — it made *both* worse. That is the
structural problem with the artwork: it contains navy text and cream text in the same
lockup, so no single background serves both. Its own grey vignette is the only ground that
works, which is presumably why the designer put it there.

Recolouring is therefore not a stylistic preference, it's the only way the full lockup
reads on a dark hero. Every element of the shipped version now clears 4.5:1:

```
D / G monogram    9.54:1     GEOMATICS                        5.36:1
DATUMX wordmark   9.36:1     MAP | MEASURE | MODEL | MANAGE   9.02:1
```

If you want your literal colours in the hero regardless, change the two paths in the
`<picture>` to `datumx-logo-transparent` — the file is in the build. The tagline will sit
at 4.40:1.

`white_image.jpg` and `white_image.webp` remain at the site root, unused, in case you want
the original back.

## 10. Header and footer now use the logo image

The SVG mark plus HTML wordmark is replaced with `img/datumx-logo-reversed.png`, served as
WebP with a PNG fallback. That snippet appeared **twice** — header and footer — so both
changed. Sized by height so the nav bar height stays predictable:

```css
.logo-img              { height: clamp(42px, 5.2vw, 52px); }   /* ~88px wide at 52 */
.site-footer .logo-img { height: clamp(56px, 8vw,  78px); }
@media (max-width:400px) { .logo-img { height: 38px; } }
```

**What you lose at this size, measured.** The lockup is 1268x745. Its ink bands are:

| element | height in file | rendered at a 52px logo |
|---|---|---|
| DXG monogram + skyline | 447 px | 31 px |
| DATUMX | 124 px | 8.7 px |
| GEOMATICS | 37 px | 2.6 px |
| MAP \| MEASURE \| MODEL \| MANAGE | 30 px | 2.1 px |

Screen text needs roughly 7px of cap height to be legible. So the monogram and DATUMX
survive; GEOMATICS and the tagline render at 2-3px and read as grey texture rather than
words. Making the logo taller doesn't fix it — the tagline only reaches 7px when the logo
is about 175px tall, which is not a header.

**The alternative, if you want those words readable.** `img/datumx-mark.png` is the
monogram cropped out of the same reversed artwork (1126x502, 39 KB as WebP). Used at 38px
alongside live HTML text, GEOMATICS is set in real type at a real size instead of being a
smudge. The CSS for it is already in `style.css` — `.logo .mark`, `.wordmark`, `.wm-1`,
`.wm-2` are all still there. To switch:

```html
<a href="index.html" class="logo keyboard-focus" aria-label="DatumX Geomatics — home">
  <img class="logo-img" src="img/datumx-mark.png" alt="" style="height:38px">
  <span class="wordmark">
    <span class="wm-1">DATUM<i>X</i></span>
    <span class="wm-2">GEOMATICS</span>
  </span>
</a>
```

**One correction to your uploaded file.** Your `index.html` declared the hero logo as
`width="1142" height="745"`, but the file is 1268x745 — you were working from a copy taken
before the last regeneration. Wrong intrinsic width means the browser reserves the wrong
box and the hero shifts as it loads. The build now declares 1268x745 everywhere.

## 11. Content still carrying over from the old template

The Approach page originally described a **US cadastral practice** — NGS monuments, NAD83,
county filing, licensed PLS sign-off. All five method panels are rewritten around what
your tabs actually name: total station, GNSS, UAV, laser scanners, echo sounding.

Before publishing, confirm:

1. **Echo sounding.** Your tab said "Echo Scanners" with nothing behind it. I've written
   it as bathymetric / marine survey. If DatumX doesn't do hydrographic work, delete the
   tab and the matching option in the contact form.
2. **Instrument readouts** in the Approach panels are claims about your service. Check each.
3. **Phone number** is still `+971 00 000 0000` and the office is just "United Arab
   Emirates" — the same gap as page 23 of the corporate profile.
4. **Stats.** "05 years active" next to "10+ years combined team experience" reads oddly.
5. **The contact form has no backend.** Point it at your mail handler before launch.

## 12. Bugs fixed along the way

- Approach tabs 04 and 05 shared `data-tab="deliverable"`, so "Echo Scanners" opened the
  Scanners panel. Five tabs, five panels, arrow-key navigation.
- No mobile menu existed — below 980px the nav was hidden with nothing behind it.
- `RTV` → `RVT`; "experienc" → "experience".
- Contact form had a **Company** field asking for "Boundary retracement, ALTA survey, topo".
- Page titles were bare; every meta description still said "Benchmark".
- `cursor:none` applied over text inputs.
- Added skip link, favicon, OG tags, focus rings, `aria-current`.

## 13. Still worth doing

- **Real project photography** to replace the generated service artwork, and imagery on
  the home page — Roar's homepage carries on its pictures; yours still carries mostly on
  typography.
- Case studies — one page per project: site, method, deliverable, outcome.
- Arabic version, given the UAE government and contractor audience.
