#!/usr/bin/env python3
"""Generates the two README/social cards. Fictional example data only.
Usage: python3 assets/make_cards.py   (needs Pillow and Liberation Sans fonts)"""
from PIL import Image, ImageDraw, ImageFont
import os

FD = "/usr/share/fonts/truetype/liberation/"
def F(size, bold=False, mono=False):
    name = ("LiberationMono-" if mono else "LiberationSans-") + ("Bold" if bold else "Regular") + ".ttf"
    return ImageFont.truetype(FD + name, size)

S = 2  # supersampling
BG = (11, 16, 32); PANEL = (20, 28, 52); PANEL2 = (26, 36, 66); LINE = (48, 62, 104)
WHITE = (241, 245, 255); MUTED = (148, 163, 200); CYAN = (56, 189, 248)
RED = (248, 113, 113); GREEN = (74, 222, 128); AMBER = (245, 158, 11); VIOLET = (167, 139, 250); TEAL = (45, 212, 191); SKY = (56, 189, 248)
OUT = os.path.dirname(os.path.abspath(__file__))

class Canvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.im = Image.new("RGB", (w * S, h * S), BG)
        # vertical gradient
        px = self.im.load()
        for y in range(h * S):
            t = y / (h * S)
            c = (int(11 + 10 * t), int(16 + 8 * t), int(32 + 26 * t))
            for x in range(w * S):
                px[x, y] = c
        self.d = ImageDraw.Draw(self.im)
        self.boxes = []
    def font(self, size, bold=False, mono=False):
        return F(size * S, bold, mono)
    def rect(self, x0, y0, x1, y1, fill, r=12, outline=None, width=2):
        self.d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=r * S, fill=fill, outline=outline, width=width * S)
    def tw(self, text, size, bold=False, mono=False, spacing=0):
        f = self.font(size, bold, mono)
        return (self.d.textlength(text, font=f) + spacing * S * max(0, len(text) - 1)) / S
    def text(self, x, y, text, size, fill=WHITE, bold=False, mono=False, spacing=0, anchor="la", maxw=None):
        f = self.font(size, bold, mono)
        w = self.tw(text, size, bold, mono, spacing)
        if maxw is not None:
            assert w <= maxw + 0.5, f"TEXT TOO WIDE ({w:.0f}>{maxw}): {text}"
        if anchor == "ra": x = x - w
        elif anchor == "ma": x = x - w / 2
        if spacing:
            cx = x * S
            for ch in text:
                self.d.text((cx, y * S), ch, font=f, fill=fill)
                cx += self.d.textlength(ch, font=f) + spacing * S
        else:
            self.d.text((x * S, y * S), text, font=f, fill=fill)
        self.boxes.append((x, y, x + w, y + size * 1.2))
        return w
    def wrap(self, text, size, maxw, bold=False):
        words, lines, cur = text.split(), [], ""
        for wd in words:
            t = (cur + " " + wd).strip()
            if self.tw(t, size, bold) <= maxw: cur = t
            else: lines.append(cur); cur = wd
        lines.append(cur)
        return lines
    def pill(self, x, y, text, size, fg, bg, padx=12, pady=5, bold=True, spacing=0.6):
        w = self.tw(text, size, bold, spacing=spacing) + 2 * padx
        h = size * 1.2 + 2 * pady
        self.rect(x, y, x + w, y + h, bg, r=h / 2)
        self.text(x + padx, y + pady, text, size, fg, bold, spacing=spacing)
        return w, h
    def save(self, name):
        im = self.im.resize((self.w, self.h), Image.LANCZOS)
        im.save(os.path.join(OUT, name), optimize=True)

def mix(c, a=0.18):
    return tuple(int(BG[i] * (1 - a) + c[i] * a + 8) for i in range(3))

# ---------------------------------------------------------------- verdict card 1280x640
def verdict():
    c = Canvas(1280, 640)
    c.text(56, 34, "AI DECISION COUNCIL  ·  VERDICT AUDIT CARD", 17, CYAN, True, spacing=2.2)
    c.pill(1280 - 56 - 262, 28, "ILLUSTRATIVE EXAMPLE", 14, MUTED, PANEL2)
    c.text(56, 68, "$3,500 Local Workstation vs. $600/yr SaaS", 46, WHITE, True, maxw=1168)

    # reversal bar
    y0, y1 = 140, 238
    c.rect(56, y0, 520, y1, mix(RED, 0.22), r=14, outline=RED, width=2)
    c.text(78, y0 + 14, "INITIAL BLIND CONSENSUS", 15, RED, True, spacing=1.6, maxw=420)
    c.text(78, y0 + 40, "4–1  BUY", 44, WHITE, True, maxw=420)
    c.text(570, y0 + 26, "→", 52, WHITE, True, anchor="ma")
    c.rect(620, y0, 1224, y1, mix(GREEN, 0.20), r=14, outline=GREEN, width=2)
    c.text(642, y0 + 14, "AFTER CHAIR AUDIT:  REVERSED", 15, GREEN, True, spacing=1.6, maxw=560)
    c.text(642, y0 + 40, "4–1  DO NOT BUY", 44, WHITE, True, maxw=560)

    # falsified assumptions
    c.text(56, 262, "BRIDGE ASSUMPTIONS TESTED BY THE CHAIR", 15, MUTED, True, spacing=2)
    rows = [
        ("H1", "“Owning is cheaper”", "3-yr total cost:  local $4,185  vs.  SaaS $2,025"),
        ("H3", "“Usage justifies hardware”", "Team averages ~6 h of audio per month: far too light"),
    ]
    y = 292
    for hid, quote, detail in rows:
        c.rect(56, y, 1224, y + 78, PANEL, r=14, outline=LINE, width=1)
        c.pill(76, y + 22, hid, 22, BG, CYAN, padx=14, pady=4)
        c.text(142, y + 12, quote, 27, WHITE, True, maxw=470)
        c.text(142, y + 46, detail, 19, MUTED, maxw=800)
        w = c.tw("FALSIFIED", 20, True, spacing=1.5) + 36
        c.rect(1224 - 20 - w, y + 20, 1224 - 20, y + 58, RED, r=19)
        c.text(1224 - 20 - w + 18, y + 28, "FALSIFIED", 20, BG, True, spacing=1.5)
        y += 92

    # bottom chips
    yb = 484
    c.rect(56, yb, 640, yb + 82, PANEL2, r=14, outline=LINE, width=1)
    c.text(76, yb + 12, "5-TIER EVIDENCE GATE", 16, TEAL, True, spacing=1.6, maxw=540)
    c.text(76, yb + 40, "Unverified claims blocked from the verdict", 22, WHITE, True, maxw=540)
    c.rect(656, yb, 1224, yb + 82, PANEL2, r=14, outline=LINE, width=1)
    c.text(676, yb + 12, "MINORITY DISSENT PRESERVED", 16, AMBER, True, spacing=1.6, maxw=530)
    c.text(676, yb + 40, "Kept verbatim in the final report", 22, WHITE, True, maxw=530)

    c.text(56, 592, "Free Web Chats  ·  Zero API Keys  ·  MIT", 22, WHITE, True, maxw=640)
    c.text(1224, 596, "github.com/hanadrienli-max/ai-decision-council", 17, MUTED, anchor="ra", maxw=520)
    c.text(1224, 574, "Fictional example data", 14, MUTED, anchor="ra")
    c.save("verdict-card.png")

# ---------------------------------------------------------------- claim ledger card 1200x675
def ledger():
    c = Canvas(1200, 675)
    c.text(40, 28, "AI DECISION COUNCIL  ·  CLAIM LEDGER", 16, CYAN, True, spacing=2.2)
    c.pill(1200 - 40 - 246, 22, "ILLUSTRATIVE EXAMPLE", 14, MUTED, PANEL2)
    c.text(40, 56, "Every claim is checked before anyone votes", 38, WHITE, True, maxw=1120)

    cols = [(40, 336, "CLAIM"), (392, 216, "EVIDENCE TIER"), (624, 276, "PRIMARY SOURCE CHECK"), (916, 244, "IMPACT ON VERDICT")]
    yh = 116
    for x, w, label in cols:
        c.text(x, yh, label, 13, MUTED, True, spacing=1.6)
    c.d.line([40 * S, (yh + 24) * S, 1160 * S, (yh + 24) * S], fill=LINE, width=2)

    TIER = {"VENDOR CLAIM": AMBER, "FIRST-PRINCIPLES": VIOLET, "SINGLE TEST": SKY, "UNVERIFIED": RED, "INDEPENDENT BENCHMARK": TEAL}
    rows = [
        ("SaaS costs $600/yr (+12% year over year)", "VENDOR CLAIM", "✓ Pricing page checked (price only)", "Cost baseline", None),
        ("3-yr cost: local $4,185 vs. SaaS $2,025", "FIRST-PRINCIPLES", "✓ Arithmetic re-run by the Chair", "H1 “Owning is cheaper”: FALSIFIED", RED),
        ("Team averages ~6 h of audio per month", "SINGLE TEST", "✓ Usage export checked", "H3 “Usage justifies hardware”: FALSIFIED", RED),
        ("Local model: 8% error vs. SaaS 6%", "SINGLE TEST", "✓ Small sample (20 clips): caveat", "Shifts H5; noted as risk", None),
        ("“Local inference is always faster”", "UNVERIFIED", "✗ No primary source found", "BLOCKED from verdict", RED),
    ]
    y = yh + 36
    RH = 82
    for claim, tier, src, impact, flag in rows:
        blocked = tier == "UNVERIFIED"
        c.rect(40, y, 1160, y + RH - 8, mix(RED, 0.16) if blocked else PANEL, r=12, outline=RED if blocked else LINE, width=2 if blocked else 1)
        lines = c.wrap(claim, 20, cols[0][1] - 20, True)
        assert len(lines) <= 2, claim
        ty = y + (RH - 8) / 2 - len(lines) * 12.5
        for i, ln in enumerate(lines):
            c.text(cols[0][0] + 14, ty + i * 25, ln, 20, WHITE, True, maxw=cols[0][1] - 14)
        col = TIER[tier]
        c.pill(cols[1][0], y + 17, tier, 14, BG, col, padx=12, pady=5, spacing=0.8)
        sl = c.wrap(src, 18, cols[2][1] - 6)
        assert len(sl) <= 2, src
        sty = y + (RH - 8) / 2 - len(sl) * 11.5
        ok = src.startswith("✓")
        sym_col = GREEN if ok else RED
        sl = c.wrap(src[2:], 18, cols[2][1] - 34)
        assert len(sl) <= 2, src
        sty = y + (RH - 8) / 2 - len(sl) * 11.5
        sf = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20 * S)
        c.d.text((cols[2][0] * S, (sty - 2) * S), "✓" if ok else "✗", font=sf, fill=sym_col)
        for i, ln in enumerate(sl):
            c.text(cols[2][0] + 28, sty + i * 23, ln, 18, sym_col, maxw=cols[2][1] - 28)
        il = c.wrap(impact, 18, cols[3][1] - 6, True)
        assert len(il) <= 3, impact
        ity = y + (RH - 8) / 2 - len(il) * 11.5
        for i, ln in enumerate(il):
            c.text(cols[3][0], ity + i * 23, ln, 18, RED if (flag or blocked) else WHITE, True, maxw=cols[3][1])
        y += RH
    # legend + footer
    yl = y + 6
    c.text(40, yl + 4, "TIERS", 13, MUTED, True, spacing=1.6)
    x = 104
    for name in ["INDEPENDENT BENCHMARK", "SINGLE TEST", "VENDOR CLAIM", "FIRST-PRINCIPLES", "UNVERIFIED"]:
        w, _ = c.pill(x, yl, name, 12, BG, TIER[name], padx=10, pady=4, spacing=0.6)
        x += w + 10
    c.text(40, 626, "Unverified claims are blocked from the verdict  ·  Bridge assumptions H1 and H3 falsified  ·  MIT", 17, WHITE, True, maxw=1120)
    c.text(1160, 652, "Fictional example data  ·  github.com/hanadrienli-max/ai-decision-council", 12, MUTED, anchor="ra")
    c.save("claim-ledger-card.png")

if __name__ == "__main__":
    verdict(); ledger(); print("ok")
