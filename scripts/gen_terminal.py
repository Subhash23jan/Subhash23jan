#!/usr/bin/env python3
"""Generates assets/terminal.svg — an auto-typing terminal for the profile README.
Edit SESSION below and run: python3 scripts/gen_terminal.py"""
from html import escape
from pathlib import Path

# Each entry: (command, [output lines]); an output line is a list of (css_class, text).
# classes: o=output, h=blue, g=green, y=yellow, d=dim, m=magenta
SESSION = [
    ("whoami", [
        [("o", "Subhash · MTS @ "), ("h", "NetApp"), ("o", " · backend engineer, part-time product person (side projects)")],
    ]),
    ("git log --oneline --reverse career", [
        [("y", "3c9a0f2"), ("o", " init: joined Instawork")],
        [("y", "7b2e4d1"), ("o", " feat: moved to Xflowpay")],
        [("y", "a1f3c9e"), ("o", " feat: MTS @ NetApp "), ("g", "(HEAD -> main)")],
    ]),
    ("ps aux | grep side-project", [
        [("d", "PID  PROJECT             STATUS    NOTE")],
        [("o", "101  "), ("y", "random-picker.app"), ("o", "   "), ("g", "running "), ("o", "  ~1k users/month, mostly Singapore, then US")],
        [("o", "102  "), ("y", "skiplogin.com"), ("o", "       "), ("h", "building"), ("o", "  ~1k users, still building")],
    ]),
    ("ls ~/lab", [
        [("y", "custom-hash-fn/"), ("d", "   # wrote my own hash function to see what makes one good (or bad)")],
        [("y", "llm-slm/"), ("d", "          # learning how LLMs & small LMs work under the hood")],
        [("y", "local-models/"), ("d", "     # running models on my own machine, seeing what small ones can do")],
        [("y", "cp/"), ("d", "               # competitive programming — still solving problems for fun")],
    ]),
    ("cat leetcode.txt", [
        [("o", "badge  : "), ("m", "Knight"), ("o", "   rating : "), ("g", "2010+")],
        [("o", "note   : leetcode hard isn't hard anymore.")],
        [("d", "         not overconfidence — it is what it is, in p98 scenarios.")],
    ]),
    ("cat ~/.product-notes", [
        [("d", "# things I try to stick to (still learning most of them)")],
        [("o", "- start from the user's problem, not the tech I want to use")],
        [("o", "- ship the smallest useful version, then listen")],
        [("o", "- usage > likes. real users taught me more than any README")],
        [("o", "- boring tech in prod, fun tech on weekends")],
        [("o", "- design for failure: retries, timeouts, idempotency")],
    ]),
    ("cat stack.yml", [
        [("h", "languages"), ("o", " : [java, c++, node.js, python]")],
        [("h", "transport"), ("o", " : [kafka, grpc, rest, redis]")],
        [("h", "storage  "), ("o", " : [postgresql, mongodb, mysql]")],
        [("h", "infra    "), ("o", " : [docker, kubernetes, aws, linux]")],
    ]),
    ("cat ~/whats-next.txt", [
        [("o", "want  : fast-paced companies, small teams, high ownership")],
        [("o", "like  : shipping often, close to users, owning things end to end")],
        [("o", "ping  : "), ("h", "x.com/ns237d")],
    ]),
    ("echo $DISCLAIMER", [
        [("o", "opinions are personal.")],
        [("o", "I still write better code than AI (for now), and I play with AI anyway.")],
    ]),
]

PROMPT = "subhash@dev:~$ "
FS = 16                   # font size (px)
W, PAD, TOP, LH, GAP = 900, 20, 62, 24, 9
CW = FS * 0.6035          # approx monospace char width
TYPE = 0.09               # seconds per typed char
OUT = 0.14                # seconds between output lines
PAUSE = 0.9               # pause after output before next command
HOLD = 120.0               # seconds the finished screen stays before the loop restarts

y, t = TOP, 0.4
body, clips, anims = [], [], []  # anims: (id, kind, start, typed_dur, chars, w0, w1)
for i, (cmd, outs) in enumerate(SESSION):
    dur = round(len(cmd) * TYPE, 2)
    full = (len(PROMPT) + len(cmd)) * CW + 30
    pw = len(PROMPT) * CW
    clips.append(
        f'<clipPath id="c{i}"><rect x="{PAD}" y="{y-LH+5}" height="{LH+2}" width="{full:.0f}" '
        f'id="r{i}"/></clipPath>')
    anims.append((f"r{i}", "type", t, dur, len(cmd), pw, full))
    anims.append((f"p{i}", "show", t, 0, 0, 0, 0))
    body.append(
        f'<text x="{PAD}" y="{y}" clip-path="url(#c{i})" id="p{i}" class="ln">'
        f'<tspan class="g">subhash@dev</tspan><tspan class="d">:</tspan><tspan class="h">~</tspan>'
        f'<tspan class="d">$ </tspan><tspan class="c">{escape(cmd)}</tspan></text>')
    t += dur + 0.5
    for segs in outs:
        y += LH
        spans = "".join(f'<tspan class="{c}">{escape(s)}</tspan>' for c, s in segs)
        oid = f"o{len(anims)}"
        anims.append((oid, "show", t, 0, 0, 0, 0))
        body.append(f'<text x="{PAD}" y="{y}" id="{oid}" class="ln">{spans}</text>')
        t += OUT
    t += PAUSE
    y += LH + GAP

H = y + 24
body.append(
    f'<g id="fin" class="ln"><text x="{PAD}" y="{y}">'
    f'<tspan class="g">subhash@dev</tspan><tspan class="d">:</tspan><tspan class="h">~</tspan>'
    f'<tspan class="d">$ </tspan></text>'
    f'<rect x="{PAD + len(PROMPT)*CW:.0f}" y="{y-FS+2}" width="{CW+1:.0f}" height="{FS+4}" fill="#c9d1d9" class="cur"/></g>')

anims.append(("fin", "show", t, 0, 0, 0, 0))
T = t + HOLD
pc = lambda x: f"{100 * x / T:.3f}%"
css = []
for eid, kind, st, d, n, w0, w1 in anims:
    if kind == "show":
        css.append(f"@keyframes k{eid}{{0%,{pc(st)}{{opacity:0}}{pc(st+0.01)},99%{{opacity:1}}100%{{opacity:0}}}}"
                   f"#{eid}{{animation:k{eid} {T:.2f}s linear infinite}}")
    else:
        css.append(f"@keyframes k{eid}{{0%,{pc(st)}{{width:{w0:.0f}px;animation-timing-function:steps({n},end)}}"
                   f"{pc(st+d)},100%{{width:{w1:.0f}px}}}}"
                   f"#{eid}{{animation:k{eid} {T:.2f}s linear infinite}}")
CSS = chr(10).join(css)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>
text {{ font: {FS}px ui-monospace, SFMono-Regular, Menlo, Consolas, "DejaVu Sans Mono", "Liberation Mono", monospace; white-space: pre; }}
.c {{ fill: #e6edf3; }} .o {{ fill: #8b949e; }} .h {{ fill: #58a6ff; }} .g {{ fill: #3fb950; }}
.y {{ fill: #d29922; }} .d {{ fill: #6e7681; }} .m {{ fill: #bc8cff; }}
.ln {{ opacity: 0; }}
.cur {{ animation: blink 1s step-end infinite; }}
{CSS}
@keyframes blink {{ 50% {{ opacity: 0; }} }}
</style>
<rect width="{W}" height="{H}" rx="10" fill="#0d1117"/>
<path d="M0 10a10 10 0 0 1 10-10h{W-20}a10 10 0 0 1 10 10v24h-{W}z" fill="#161b22"/>
<circle cx="22" cy="17" r="6" fill="#ff5f56"/><circle cx="42" cy="17" r="6" fill="#ffbd2e"/><circle cx="62" cy="17" r="6" fill="#27c93f"/>
<text x="{W//2}" y="22" text-anchor="middle" class="d" style="font-size:13px">subhash@dev: ~ — zsh</text>
<defs>
{chr(10).join(clips)}
</defs>
{chr(10).join(body)}
</svg>
'''
Path(__file__).resolve().parent.parent.joinpath("assets/terminal.svg").write_text(svg)
print(f"wrote assets/terminal.svg ({W}x{H}, {T:.1f}s loop)")
