"""Generate the "Whisper Nostalgia" T3 Code theme: Ember Dark pushed into the 2006-era
promo/merch look (black space, fiery nebula, white-hot starburst, WWII fighters,
iridescent moon, teal dusk, glowing spaced serif caps, film grain).
Writes whisper-nostalgia.json and preview/banner.svg beside this file."""
import json
import math
import random
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).parent
rng = random.Random(2006)


def data_uri(svg: str) -> str:
    svg = " ".join(svg.split())
    return 'url("data:image/svg+xml,' + quote(svg, safe=" =:/'.,-()") + '")'


def stars(n, w, h, rmin=.3, rmax=.8, omin=.25, omax=.95):
    return "".join(
        f"<circle cx='{rng.uniform(0, w):.1f}' cy='{rng.uniform(0, h):.1f}' "
        f"r='{rng.uniform(rmin, rmax):.2f}' fill-opacity='{rng.uniform(omin, omax):.2f}'/>"
        for _ in range(n))


def fighter(x, y, size, rot, fill="#0b0605", op=1.0):
    """Generic top-down WWII prop fighter silhouette (100-unit box, nose up)."""
    s = size / 100
    return f"""<g transform='translate({x} {y}) rotate({rot}) scale({s}) translate(-50 -50)' fill='{fill}' fill-opacity='{op}'>
 <path d='M50 9C53.5 9 55 14 55 22L55 68C55 78 52.5 86 50 93C47.5 86 45 78 45 68L45 22C45 14 46.5 9 50 9Z'/>
 <path d='M45 33L8 40C5 40.5 4 42 4 44L4 46C4 47.5 5 48 7 48L45 48Z'/>
 <path d='M55 33L92 40C95 40.5 96 42 96 44L96 46C96 47.5 95 48 93 48L55 48Z'/>
 <path d='M46 80L31 84C29.5 84.5 29 85.5 29 86.5L29 88.5L47 88Z'/>
 <path d='M54 80L69 84C70.5 84.5 71 85.5 71 86.5L71 88.5L53 88Z'/>
 <rect x='36' y='6.3' width='28' height='1.6' rx='.8' fill-opacity='.55'/>
</g>"""


def flare(x, y, scale=1.0, streak=95):
    """White-hot starburst with anamorphic streak, like the cover/nebula art."""
    return f"""
<ellipse cx='{x}' cy='{y}' rx='{streak*scale}' ry='{1.1*scale}' fill='#fff3dc' fill-opacity='.75' filter='url(#soft)'/>
<ellipse cx='{x}' cy='{y}' rx='{1*scale}' ry='{26*scale}' fill='#ffe7c2' fill-opacity='.35' filter='url(#soft)'/>
<circle cx='{x}' cy='{y}' r='{30*scale}' fill='url(#core)'/>
<circle cx='{x}' cy='{y}' r='{2.6*scale}' fill='#ffffff'/>"""


# ---- Sidebar banner: fiery nebula, starburst, a pair of fighters -----------
BW, BH = 320, 150
FX, FY = 232, 46
# Subtle motion: each fighter holds its place in the composition and drifts a few
# units forward/back along its own heading, out of phase, with a light bob.
LEAD = dict(x=92, y=66, size=44, rot=58, op=.97, drift=15, secs=13)
WING = dict(x=146, y=44, size=20, rot=52, op=.85, drift=11, secs=10)


def drift_keyframes(name, p):
    hx, hy = math.sin(math.radians(p["rot"])), -math.cos(math.radians(p["rot"]))
    d = p["drift"]
    return (f"@keyframes {name} {{ from {{ transform: translate({-hx*d:.2f}px, {-hy*d:.2f}px); }} "
            f"to {{ transform: translate({hx*d:.2f}px, {hy*d:.2f}px); }} }}")


banner = f"""
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {BW} {BH}' preserveAspectRatio='xMidYMin slice'>
<defs>
 <filter id='neb' x='0' y='0' width='100%' height='100%' color-interpolation-filters='sRGB'>
  <feTurbulence type='fractalNoise' baseFrequency='.0065 .014' numOctaves='5' seed='4'/>
  <feColorMatrix values='2.1 0 0 0 -.62  2.1 0 0 0 -.62  2.1 0 0 0 -.62  0 0 0 0 1'/>
  <feComponentTransfer>
   <feFuncR type='table' tableValues='0 .16 .55 .92 1 1'/>
   <feFuncG type='table' tableValues='0 .03 .14 .38 .7 .93'/>
   <feFuncB type='table' tableValues='0 .02 .05 .12 .38 .8'/>
  </feComponentTransfer>
 </filter>
 <radialGradient id='fall' cx='{FX}' cy='{FY}' r='210' gradientUnits='userSpaceOnUse' gradientTransform='translate({FX} {FY}) scale(1.25 .7) translate(-{FX} -{FY})'>
  <stop offset='0' stop-color='#fff'/><stop offset='.4' stop-color='#fff' stop-opacity='.7'/>
  <stop offset='1' stop-color='#fff' stop-opacity='0'/>
 </radialGradient>
 <mask id='m'><rect width='{BW}' height='{BH}' fill='url(#fall)'/></mask>
 <radialGradient id='core'>
  <stop offset='0' stop-color='#fffaf0'/><stop offset='.12' stop-color='#ffd79a' stop-opacity='.9'/>
  <stop offset='.4' stop-color='#ff8a3a' stop-opacity='.35'/><stop offset='1' stop-color='#ff6a20' stop-opacity='0'/>
 </radialGradient>
 <filter id='soft' x='-50%' y='-50%' width='200%' height='200%'><feGaussianBlur stdDeviation='1.6'/></filter>
</defs>
<style>
 .d1 {{ animation: d1 {LEAD["secs"]}s ease-in-out -4s infinite alternate; }}
 .d2 {{ animation: d2 {WING["secs"]}s ease-in-out -7s infinite alternate; }}
 .bob1 {{ animation: bob 6s ease-in-out infinite; }}
 .bob2 {{ animation: bob 4.5s ease-in-out -2s infinite; }}
 {drift_keyframes("d1", LEAD)}
 {drift_keyframes("d2", WING)}
 @keyframes bob {{ 0%, 100% {{ transform: translate(0, 0); }} 50% {{ transform: translate(0.8px, -2.6px); }} }}
 @media (prefers-reduced-motion: reduce) {{ .d1, .d2, .bob1, .bob2 {{ animation: none; }} }}
</style>
<rect width='{BW}' height='{BH}' fill='#050304'/>
<rect width='{BW}' height='{BH}' filter='url(#neb)' mask='url(#m)'/>
<g fill='#fff4e6'>{stars(70, BW, BH)}</g>
{flare(FX, FY)}
<g class='d1'><g class='bob1'>{fighter(LEAD["x"], LEAD["y"], LEAD["size"], LEAD["rot"], op=LEAD["op"])}</g></g>
<g class='d2'><g class='bob2'>{fighter(WING["x"], WING["y"], WING["size"], WING["rot"], op=WING["op"])}</g></g>
</svg>"""

# ---- Chat backdrop pieces ---------------------------------------------------
stardust = (f"<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'>"
            f"<g fill='#fff1dc'>{stars(22, 300, 300, .4, .9, .1, .38)}</g></svg>")
grain = """<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'>
<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/>
<feColorMatrix values='0 0 0 0 1 0 0 0 0 .93 0 0 0 0 .85 0 0 0 .06 0'/></filter>
<rect width='100%' height='100%' filter='url(#n)'/></svg>"""

# Twinkle layers: two sparse star tiles of coprime-ish sizes on the chat area's
# ::before/::after, each fading in and out on its own slow cycle. Only layer opacity
# animates (compositor-only), so nothing repaints.
trng = random.Random(1982)


def twinkle_tile(size, n, glints):
    dots = "".join(
        f"<circle cx='{trng.uniform(0, size):.1f}' cy='{trng.uniform(0, size):.1f}' "
        f"r='{trng.uniform(.85, 1.5):.2f}' fill-opacity='{trng.uniform(.75, 1):.2f}'/>"
        for _ in range(n))
    sparks = ""
    for _ in range(glints):
        x, y, s = trng.uniform(10, size - 10), trng.uniform(10, size - 10), trng.uniform(3.6, 5.2)
        sparks += (f"<path d='M{x:.1f} {y-s:.1f}L{x+s*.2:.1f} {y-s*.2:.1f}L{x+s:.1f} {y:.1f}"
                   f"L{x+s*.2:.1f} {y+s*.2:.1f}L{x:.1f} {y+s:.1f}L{x-s*.2:.1f} {y+s*.2:.1f}"
                   f"L{x-s:.1f} {y:.1f}L{x-s*.2:.1f} {y-s*.2:.1f}Z' fill-opacity='.9'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{size}' height='{size}'>"
            f"<g fill='#fff3e2'>{dots}{sparks}</g></svg>")


twinkle_a = twinkle_tile(340, 26, 3)
twinkle_b = twinkle_tile(430, 34, 4)

# Reading band behind the message column: full strength inside the column, then an
# eased (smoothstep) fade from BAND_INNER to BAND_OUTER rem past each column edge. Many stops along a
# curve avoid the visible "corner" a two-stop linear ramp leaves at its ends.
BAND_ALPHA = 0.6
BAND_INNER = -2.0      # rem from the column edge where the fade starts (inside)
BAND_OUTER = 10.0      # rem from the column edge where it reaches zero (outside)
BAND_STEPS = 12


def reading_band():
    def stop(t, side):
        off = BAND_INNER + (BAND_OUTER - BAND_INNER) * t
        a = BAND_ALPHA * (1 - t * t * (3 - 2 * t))
        sign = "-" if side < 0 else "+"          # column edge: 50% -/+ half width
        out = sign if off >= 0 else ("+" if side < 0 else "-")   # outward = away from center
        return (f"oklch(0.13 0.012 40 / {a:.3f}) "
                f"calc(50% {sign} var(--chat-content-max-width) / 2 {out} {abs(off):.2f}rem)")
    ts = [i / BAND_STEPS for i in range(BAND_STEPS + 1)]
    left = [stop(t, -1) for t in reversed(ts)]
    right = [stop(t, +1) for t in ts]
    return "linear-gradient(90deg,\n    " + ",\n    ".join(left + right) + ")"


# ---- Palette (dark) ---------------------------------------------------------
WHITE = "oklch(0.95 0.012 75)"
INK = "oklch(0.17 0.02 40)"
EMBER = "oklch(0.76 0.135 52)"
TEAL = "oklch(0.72 0.095 210)"       # steel-sky / teal-dusk wallpapers
CANVAS = "oklch(0.165 0.012 40)"     # space, barely warm
RAISED = "oklch(0.225 0.016 40)"
SIDEBAR = "oklch(0.135 0.01 40)"
colors = {
    "canvas": CANVAS, "chrome": CANVAS, "toolbar": CANVAS,
    "toolbarForeground": WHITE, "toolbarBorder": "oklch(0.3 0.03 45)",
    "toolbarControl": "oklch(0.25 0.025 45)", "toolbarControlForeground": WHITE,
    "toolbarControlHover": "oklch(0.31 0.04 48)",
    "surface": CANVAS, "surfaceRaised": RAISED, "surfaceOverlay": "oklch(0.25 0.018 40)",
    "text": WHITE, "textMuted": "oklch(0.7 0.02 60)",
    "border": "oklch(0.32 0.03 45)", "input": "oklch(0.4 0.04 48)",
    "focus": TEAL, "accent": EMBER, "accentForeground": INK,
    "secondary": "oklch(0.26 0.03 47)", "secondaryForeground": WHITE,
    "muted": "oklch(0.23 0.02 45)", "mutedForeground": "oklch(0.68 0.02 60)",
    "placeholder": "oklch(0.58 0.02 60)", "secondaryLabel": "oklch(0.7 0.02 60)",
    "iconMuted": "oklch(0.66 0.025 60)",
    "error": "oklch(0.66 0.21 25)", "errorForeground": "oklch(0.72 0.18 24)",
    "errorSurface": "oklch(0.27 0.06 25)",
    "warning": "oklch(0.8 0.15 75)", "warningForeground": "oklch(0.85 0.15 82)",
    "warningSurface": "oklch(0.29 0.05 70)",
    "update": TEAL, "updateForeground": "oklch(0.84 0.07 210)", "updateSurface": "oklch(0.3 0.05 215)",
    "accentSurface": "oklch(0.33 0.06 48)", "accentSurfaceForeground": WHITE,
    "messageSurface": "oklch(0.3 0.055 45)", "messageForeground": WHITE,
    "messageAction": "oklch(0.74 0.15 48)", "messageActionForeground": INK,
    "messageActionHover": "oklch(0.8 0.13 55)",
    "codeBackground": "oklch(0.185 0.022 230)", "codeForeground": WHITE,
    "searchMatchBackground": "oklch(0.55 0.1 85)", "searchMatchForeground": "oklch(0.970151 0 0)",
    "searchMatchActiveBackground": "oklch(0.774202 0.151946 74.331)",
    "searchMatchActiveForeground": "oklch(0.216164 0.028283 77.423)",
    "sidebar": SIDEBAR, "sidebarForeground": "oklch(0.93 0.012 75)",
    "sidebarMutedForeground": "oklch(0.64 0.02 55)",
    "sidebarControlSurface": "oklch(0.24 0.02 45)",
    "sidebarRowHover": "oklch(0.21 0.02 45)",
    "sidebarRowActive": "oklch(0.27 0.05 46)", "sidebarRowSelected": "oklch(0.3 0.06 46)",
    "sidebarBorder": "oklch(0.24 0.02 45)",
    "terminalBackground": "oklch(0.15 0.01 40)", "terminalForeground": WHITE,
    "terminalCursor": EMBER, "terminalSelection": "oklch(0.36 0.06 48)",
    "terminalScrollbar": "oklch(0.4 0.03 45)", "terminalScrollbarHover": "oklch(0.52 0.05 50)",
}

TITLE_FONT = ('"Trajan Pro", "Trajan Pro 3", "Perpetua Titling MT", "Cinzel", "Optima", '
              '"Palatino Linotype", "Book Antiqua", serif')
EMBER_GLOW = "0 0 14px oklch(0.7 0.17 45 / 0.6), 0 0 34px oklch(0.6 0.18 38 / 0.35)"

css = f"""
/* ===== Whisper Nostalgia: black space, fiery nebula, fighters, moonrise, teal arcs ===== */
.dark ::selection {{ background: oklch(0.6 0.14 48 / 0.45); }}

/* Sidebar: nebula banner with a starburst and a pair of fighters */
.dark [data-slot="sidebar-inner"] {{
  background:
    linear-gradient(to bottom, transparent 70px, {SIDEBAR} 150px) top / 100% 150px no-repeat,
    {data_uri(banner)} top / 100% 150px no-repeat,
    {SIDEBAR} !important;
}}

/* Sidebar search: a soft ember haze that eases in, not a hard opaque block over the banner.
   Targets the wrapper of the thread-search combobox (input sits 1-3 levels down). */
.dark [data-slot="sidebar-inner"] div:is(
    :has(> input[type="search"][role="combobox"]),
    :has(> * > input[type="search"][role="combobox"]),
    :has(> * > * > input[type="search"][role="combobox"])) {{
  transition: background-color 260ms ease-out, color 260ms ease-out, box-shadow 260ms ease-out;
}}
.dark [data-slot="sidebar-inner"] div:is(
    :has(> input[type="search"][role="combobox"]),
    :has(> * > input[type="search"][role="combobox"]),
    :has(> * > * > input[type="search"][role="combobox"])):hover {{
  background-color: oklch(0.2 0.04 44 / 0.55) !important;
}}
.dark [data-slot="sidebar-inner"] div:is(
    :has(> input[type="search"][role="combobox"]),
    :has(> * > input[type="search"][role="combobox"]),
    :has(> * > * > input[type="search"][role="combobox"])):hover:not(:focus-within) {{
  box-shadow: inset 0 0 0 1px oklch(0.78 0.1 58 / 0.12), 0 0 18px -8px oklch(0.7 0.15 48 / 0.35);
}}
.dark [data-slot="sidebar-inner"] div:is(
    :has(> input[type="search"][role="combobox"]),
    :has(> * > input[type="search"][role="combobox"]),
    :has(> * > * > input[type="search"][role="combobox"])):focus-within {{
  background-color: oklch(0.2 0.04 44 / 0.7) !important;
}}
@media (prefers-reduced-motion: reduce) {{
  .dark [data-slot="sidebar-inner"] div:has(input[type="search"][role="combobox"]) {{ transition: none; }}
}}

/* Chat: deep space, ember nebula haze, teal dusk, a moon rising off the bottom edge */
.dark [data-workspace-area="conversation"] {{
  background:
    {data_uri(grain)},
    {data_uri(stardust)},
    radial-gradient(circle 900px at 84% calc(100% + 820px), oklch(0.12 0.012 260) 0 897px,
      oklch(0.75 0.1 200 / 0.55) 899px, oklch(0.7 0.12 300 / 0.25) 902px, transparent 960px),
    radial-gradient(circle 900px at calc(84% + 6px) calc(100% + 820px), transparent 0 898px,
      oklch(0.8 0.12 60 / 0.45) 900px, transparent 930px),
    radial-gradient(55% 42% at 88% -6%, oklch(0.45 0.15 38 / 0.38), transparent 70%),
    radial-gradient(40% 30% at 70% 4%, oklch(0.6 0.16 50 / 0.12), transparent 70%),
    radial-gradient(55% 45% at 6% 100%, oklch(0.42 0.07 195 / 0.2), transparent 72%),
    {CANVAS} !important;
  isolation: isolate;
}}

/* Twinkling stars: two sparse layers behind the messages, fading out of phase.
   Masked off the moon so no stars show through its face. */
.dark [data-workspace-area="conversation"]::before,
.dark [data-workspace-area="conversation"]::after {{
  content: "";
  position: absolute;
  inset: 0;
  z-index: -1;
  pointer-events: none;
  will-change: opacity;
  -webkit-mask-image: radial-gradient(circle 900px at 84% calc(100% + 820px), transparent 0 899px, #000 901px);
  mask-image: radial-gradient(circle 900px at 84% calc(100% + 820px), transparent 0 899px, #000 901px);
}}
.dark [data-workspace-area="conversation"]::before {{
  background: {data_uri(twinkle_a)} 37px 81px;
  animation: whisper-twinkle 4.5s ease-in-out infinite alternate;
}}
.dark [data-workspace-area="conversation"]::after {{
  background: {data_uri(twinkle_b)} 152px 19px;
  animation: whisper-twinkle 6.5s ease-in-out -3s infinite alternate-reverse;
}}
@keyframes whisper-twinkle {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
@media (prefers-reduced-motion: reduce) {{
  .dark [data-workspace-area="conversation"]::before,
  .dark [data-workspace-area="conversation"]::after {{ animation: none; opacity: 0.6; }}
}}

/* Reading band: a soft darker veil behind the message column so stars don't compete
   with text. Follows the user's chat width setting and feathers out at both edges. */
.dark .messages-timeline-scroll {{
  background: {reading_band()} !important;
}}

/* Title type: spaced serif small caps with an ember halo */
.dark .chat-markdown :is(h1, h2, h3) {{
  font-family: {TITLE_FONT};
  font-variant-caps: small-caps;
  font-weight: 500;
  letter-spacing: 0.14em;
  color: oklch(0.97 0.012 75);
  text-shadow: {EMBER_GLOW};
}}
.dark .chat-markdown h3 {{ letter-spacing: 0.1em; text-shadow: 0 0 12px oklch(0.7 0.17 45 / 0.45); }}
.dark .chat-markdown :is(h1, h2) {{
  padding-bottom: 0.35em;
  background: linear-gradient(90deg, transparent, {TEAL} 12%, oklch(0.72 0.095 210 / 0.25) 60%, transparent)
    bottom left / 100% 1px no-repeat;
}}
.dark .chat-markdown strong {{ color: oklch(0.88 0.09 65); }}
.dark .chat-markdown a {{ color: {TEAL}; text-underline-offset: 3px; }}
.dark .chat-markdown blockquote {{ border-left-color: {TEAL} !important; }}

/* User messages: lit by the nebula */
.dark [data-user-message-bubble] {{
  background: linear-gradient(165deg, oklch(0.34 0.075 45), oklch(0.24 0.05 35)) !important;
  border: 1px solid oklch(0.6 0.12 50 / 0.4) !important;
  box-shadow: 0 0 30px -10px oklch(0.68 0.17 45 / 0.5), inset 0 1px 0 oklch(0.92 0.06 70 / 0.16);
}}

/* Composer: light breaking over the horizon along its top edge */
.dark [data-slot="composer-host"] {{
  background:
    linear-gradient(90deg, transparent 4%, oklch(0.6 0.16 40 / 0.7) 30%, oklch(0.98 0.03 80) 62%,
      oklch(0.6 0.16 40 / 0.7) 82%, transparent 96%) top / 100% 1px no-repeat,
    radial-gradient(40% 70% at 62% 0%, oklch(0.6 0.16 45 / 0.16), transparent 70%),
    {RAISED} !important;
  border-color: oklch(0.36 0.035 45) !important;
  box-shadow: 0 -14px 40px -22px oklch(0.7 0.17 48 / 0.55), 0 18px 40px -20px rgb(0 0 0 / 0.8);
}}

/* Composer context strip (environment / access row under the composer): join it to the
   card as one rounded unit instead of a square bar hanging off the bottom. */
.dark [data-slot="composer-shell"][data-context-row] [data-slot="composer-host"],
.dark [data-slot="composer-shell"][data-context-row] [data-slot="composer-host"]::before {{
  border-bottom-left-radius: 0 !important;
  border-bottom-right-radius: 0 !important;
}}
.dark [data-slot="composer-shell"][data-context-row] [data-slot="composer-host"] {{
  box-shadow: 0 -14px 40px -22px oklch(0.7 0.17 48 / 0.55) !important;
}}
.dark [data-slot="composer-context-strip"] {{
  background: linear-gradient(to bottom, oklch(0.185 0.015 40 / 0.94), oklch(0.165 0.013 40 / 0.94)) !important;
  border: 1px solid var(--chat-composer-outline);
  border-top: 1px solid oklch(0.32 0.03 45 / 0.45);
  border-radius: 0 0 16px 16px;
  margin-top: -1px;
  padding-bottom: 6px;
  box-shadow: 0 18px 40px -20px rgb(0 0 0 / 0.8), inset 0 1px 0 oklch(0.85 0.1 60 / 0.04);
}}

/* Code blocks: cold steel sky, teal edge */
.dark .chat-markdown-codeblock {{
  border: 1px solid oklch(0.3 0.03 220) !important;
  box-shadow: inset 3px 0 0 oklch(0.6 0.09 210);
}}

/* Floating panels: ember rim light */
.dark :is([data-slot="dialog-popup"], [data-slot="popover-popup"], [data-slot="menu-popup"]) {{
  box-shadow: inset 0 1px 0 oklch(0.85 0.1 60 / 0.25), 0 0 0 1px oklch(0.3 0.03 45),
    0 26px 60px -12px rgb(0 0 0 / 0.75) !important;
}}
/* Scrollbars: ember filament */
.dark ::-webkit-scrollbar {{ width: 10px; height: 10px; }}
.dark ::-webkit-scrollbar-thumb {{
  background: oklch(0.5 0.09 48 / 0.5); border-radius: 99px;
  border: 3px solid transparent; background-clip: padding-box;
}}
.dark ::-webkit-scrollbar-thumb:hover {{ background-color: oklch(0.66 0.13 52 / 0.8); }}
.dark [data-slot="scroll-area-thumb"] {{ background: oklch(0.55 0.1 50 / 0.55) !important; }}

svg.lucide {{ stroke-width: 1.75; }}
"""

theme = {"name": "Whisper Nostalgia", "appearance": "dark", "version": 1,
         "accent": "#e29a5c", "canvas": "#120d0b", "colors": colors, "css": css}
(HERE / "whisper-nostalgia.json").write_text(json.dumps(theme, indent=1))
(HERE / "preview" / "banner.svg").write_text(banner)
print(f"css chars: {len(css)}")
