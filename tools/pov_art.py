"""Pictures for first-person ADVENTURE: the path ahead, enemies seen from the front, and the hero's own fists.

Only art lives here (plain SVG strings); the game logic is in build_legends_sb3.py (build_pov).
Coordinates: the stage is 480 x 360, the path vanishes at (240, 140) in SVG units (stage y = 40).
"""

import math

VP_X, VP_Y = 240, 140      # vanishing point (SVG units)
NEAR_Y = 330               # where the floor meets a fighter's feet at depth 0 (stage y = -150)


def svg_doc(width, height, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0,0,{width},{height}">{body}</svg>')


def depth_scale(z):
    """How big things look at depth z (0 = right in front of you, 1 = far away)."""
    return 1 / (1 + 4 * z)


def at(x_world, z):
    """Screen point (SVG units) of a spot x_world to the side of the path, at depth z, on the floor."""
    s = depth_scale(z)
    return VP_X + x_world * s, VP_Y + (NEAR_Y - VP_Y) * s


# --------------------------------------------------------------------------------------------- the path ahead
def _sky(top, bottom):
    return (f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="480" height="{VP_Y + 4}" fill="url(#sky)"/>')


def _floor(ground, path, edge, width=170):
    """Ground to the horizon, a path down the middle, and faint lines for the three lanes."""
    lx, ly = at(-width, -0.12)
    rx, ry = at(width, -0.12)
    out = (f'<rect y="{VP_Y}" width="480" height="{360 - VP_Y}" fill="{ground}"/>'
           f'<polygon points="{VP_X - 6},{VP_Y} {VP_X + 6},{VP_Y} {rx:.0f},{ry:.0f} {lx:.0f},{ly:.0f}" fill="{path}"/>'
           f'<polyline points="{VP_X - 6},{VP_Y} {lx:.0f},{ly:.0f}" stroke="{edge}" stroke-width="4" fill="none"/>'
           f'<polyline points="{VP_X + 6},{VP_Y} {rx:.0f},{ry:.0f}" stroke="{edge}" stroke-width="4" fill="none"/>')
    for lane in (-1, 1):   # lane dividers
        x, y = at(lane * width / 3, -0.12)
        out += f'<polyline points="{VP_X},{VP_Y} {x:.0f},{y:.0f}" stroke="#ffffff" stroke-width="2" opacity="0.12" stroke-dasharray="10 12"/>'
    return out


def _receding(draw, zs=(0.95, 0.7, 0.5, 0.34, 0.22, 0.12, 0.04)):
    """Draw something on both sides of the path at several depths, far first so near ones overlap."""
    return "".join(draw(side, z, depth_scale(z)) for z in zs for side in (-1, 1))


def pov_backdrop_svg(key):
    if key == "yard":
        body = (_sky("#7dd3fc", "#e0f2fe")
                + '<path d="M0 144 Q80 110 160 136 Q240 104 330 132 Q410 112 480 140 L480 144 L0 144 Z" fill="#86efac"/>'
                + _floor("#4ade80", "#c08a50", "#8a5a2b"))

        def post(side, z, s):
            x, y = at(side * 230, z)
            return (f'<rect x="{x - 5 * s:.1f}" y="{y - 60 * s:.1f}" width="{10 * s:.1f}" height="{60 * s:.1f}" fill="#92400e"/>'
                    f'<rect x="{min(x, VP_X + side * 50 * s):.1f}" y="{y - 46 * s:.1f}" width="{abs(x - (VP_X + side * 50 * s)):.1f}" '
                    f'height="{6 * s:.1f}" fill="#b45309" opacity="0.8"/>')
        body += _receding(post)
    elif key == "bamboo":
        body = _sky("#14532d", "#bbf7d0") + _floor("#166534", "#a8a29e", "#57534e")

        def stalk(side, z, s):
            x, y = at(side * (210 + 30 * ((z * 10) % 2)), z)
            seg = "".join(f'<rect x="{x - 6 * s:.1f}" y="{y - 40 * s * (k + 1):.1f}" width="{12 * s:.1f}" height="{38 * s:.1f}" '
                          f'rx="{3 * s:.1f}" fill="#65a30d" stroke="#3f6212" stroke-width="{1.5 * s:.1f}"/>' for k in range(8))
            return seg + f'<ellipse cx="{x + side * 14 * s:.1f}" cy="{y - 200 * s:.1f}" rx="{20 * s:.1f}" ry="{6 * s:.1f}" fill="#4d7c0f"/>'
        body += _receding(stalk)
    elif key == "factory":
        body = (_sky("#334155", "#64748b") + _floor("#475569", "#57534e", "#facc15"))

        def wall(side, z, s):
            x, y = at(side * 250, z)
            return (f'<rect x="{x - 14 * s:.1f}" y="{y - 150 * s:.1f}" width="{28 * s:.1f}" height="{150 * s:.1f}" fill="#64748b" '
                    f'stroke="#1e293b" stroke-width="{2 * s:.1f}"/>'
                    f'<circle cx="{x:.1f}" cy="{y - 120 * s:.1f}" r="{6 * s:.1f}" fill="#ef4444"/>'
                    f'<rect x="{x - 14 * s:.1f}" y="{y - 70 * s:.1f}" width="{28 * s:.1f}" height="{8 * s:.1f}" fill="#facc15"/>')
        body += _receding(wall)
        body += '<rect x="0" y="20" width="480" height="14" fill="#1e293b"/>'
    elif key == "volcano":
        body = (_sky("#7f1d1d", "#fb923c")
                + f'<path d="M150 {VP_Y} L240 40 L330 {VP_Y} Z" fill="#451a03"/><path d="M228 52 L240 40 L252 52 L246 62 L234 62 Z" fill="#ef4444"/>'
                + f'<path d="M240 40 Q220 0 260 -10" stroke="#9ca3af" stroke-width="16" fill="none" opacity="0.5"/>'
                + _floor("#ea580c", "#57534e", "#1c1917", width=140))
        lx, ly = at(-140, -0.12)
        rx, ry = at(140, -0.12)
        body += (f'<polygon points="{VP_X - 6},{VP_Y} 0,{VP_Y + 10} 0,360 {lx:.0f},{ly:.0f}" fill="#f97316" opacity="0.6"/>'
                 f'<polygon points="{VP_X + 6},{VP_Y} 480,{VP_Y + 10} 480,360 {rx:.0f},{ry:.0f}" fill="#f97316" opacity="0.6"/>')

        def rock(side, z, s):
            x, y = at(side * 300, z)
            return f'<path d="M{x - 30 * s:.1f} {y:.1f} L{x - 10 * s:.1f} {y - 40 * s:.1f} L{x + 24 * s:.1f} {y - 30 * s:.1f} L{x + 34 * s:.1f} {y:.1f} Z" fill="#292524"/>'
        body += _receding(rock)
    else:  # castle
        body = (_sky("#1e1b4b", "#4c1d95") + _floor("#312e81", "#4338ca", "#a5b4fc"))
        body += (f'<rect x="{VP_X - 30}" y="{VP_Y - 50}" width="60" height="50" fill="#1e1b4b"/>'
                 f'<path d="M{VP_X - 14} {VP_Y - 50} l6 -10 l8 8 l8 -8 l6 10 Z" fill="#facc15"/>')

        def pillar(side, z, s):
            x, y = at(side * 220, z)
            return (f'<rect x="{x - 16 * s:.1f}" y="{y - 210 * s:.1f}" width="{32 * s:.1f}" height="{210 * s:.1f}" fill="#4c1d95" '
                    f'stroke="#1e1b4b" stroke-width="{2 * s:.1f}"/>'
                    f'<ellipse cx="{x:.1f}" cy="{y - 150 * s:.1f}" rx="{6 * s:.1f}" ry="{10 * s:.1f}" fill="#fb923c"/>'
                    f'<ellipse cx="{x:.1f}" cy="{y - 156 * s:.1f}" rx="{3 * s:.1f}" ry="{6 * s:.1f}" fill="#fde047"/>')
        body += _receding(pillar)
    return svg_doc(480, 360, body)


# --------------------------------------------------------------------------------------------- enemies, from the front
POV_KINDS = {
    # key: (colour, gear) ; the small enemies first, then the bosses
    "grunt": ("#64748b", "bandana"), "ninja": ("#1f2937", "ninja"), "robot": ("#64748b", "robot"),
    "brute": ("#dc2626", "horns"), "kage": ("#111827", "ninja boss"), "megaspike": ("#7f1d1d", "robot spikes"),
    "quake": ("#ea580c", "spikes"), "shadow": ("#1e1b4b", "crown"),
}
FRONT_POSES = {
    #          head      neck      hips      L elbow   L hand    R elbow   R hand    L knee     L foot     R knee     R foot
    "idle":   ((50, 38), (50, 56), (50, 104), (30, 82), (40, 66), (70, 82), (60, 66), (42, 136), (36, 166), (58, 136), (64, 166)),
    "walk 1": ((49, 39), (50, 57), (50, 105), (31, 84), (38, 72), (69, 80), (62, 62), (41, 134), (33, 164), (59, 138), (64, 156)),
    "walk 2": ((51, 39), (50, 57), (50, 105), (31, 80), (38, 62), (69, 84), (62, 72), (41, 138), (36, 156), (59, 134), (67, 164)),
    "windup": ((47, 38), (49, 56), (50, 104), (30, 82), (40, 66), (80, 56), (76, 32), (40, 136), (32, 166), (60, 136), (68, 166)),
    "strike": ((52, 44), (51, 60), (50, 104), (30, 84), (34, 72), (58, 72), (52, 70), (42, 136), (36, 166), (58, 136), (64, 166)),
    "hurt":   ((56, 32), (54, 52), (50, 104), (24, 60), (14, 48), (76, 60), (86, 48), (44, 138), (40, 166), (60, 138), (66, 166)),
}


def _line(points, color, width):
    pts = " ".join(f"{x},{y}" for x, y in points)
    return (f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{width}" '
            'stroke-linecap="round" stroke-linejoin="round"/>')


def front_fighter_svg(kind, pose):
    """An enemy walking toward you, seen from the front (100 x 180, feet at y=168)."""
    color, gear = POV_KINDS[kind]
    h, n, p, le, lh, re_, rh, lk, lf, rk, rf = FRONT_POSES[pose]
    robot = gear.startswith("robot")
    limbs = [(n, le, lh), (n, re_, rh), (p, lk, lf), (p, rk, rf)]
    out = []
    # white outline first so dark fighters show up on dark paths
    for seg in limbs + [(n, p)]:
        out.append(_line(seg, "#ffffff", 13))
    out.append(f'<circle cx="{h[0]}" cy="{h[1]}" r="19" fill="#ffffff"/>')
    for seg in limbs:
        out.append(_line(seg, color, 8))
    if robot:
        out.append(f'<rect x="34" y="58" width="32" height="48" rx="5" fill="{color}" stroke="#1e293b" stroke-width="2.5"/>'
                   '<rect x="40" y="70" width="20" height="12" fill="#facc15" stroke="#1e293b" stroke-width="1.5"/>'
                   '<path d="M41 72 l6 8 M49 72 l6 8" stroke="#1e293b" stroke-width="2"/>')
    else:
        out.append(_line((n, p), color, 9))
    # fists (the punching fist comes at you, big)
    big = 15 if pose == "strike" else 5.5
    out.append(f'<circle cx="{lh[0]}" cy="{lh[1]}" r="5.5" fill="{color}" stroke="#ffffff" stroke-width="2"/>')
    out.append(f'<circle cx="{rh[0]}" cy="{rh[1]}" r="{big}" fill="{color}" stroke="#ffffff" stroke-width="2.5"/>')
    if pose == "strike":
        out.append(f'<path d="M{rh[0] - 8} {rh[1] - 4} h16 M{rh[0] - 8} {rh[1] + 2} h16" stroke="#ffffff" stroke-width="1.5" opacity="0.7"/>')
    hx, hy = h
    if robot:
        out.append(f'<rect x="{hx - 16}" y="{hy - 16}" width="32" height="30" rx="5" fill="{color}" stroke="#1e293b" stroke-width="2.5"/>'
                   f'<rect x="{hx - 11}" y="{hy - 6}" width="22" height="8" rx="3" fill="#ef4444"/>'
                   f'<line x1="{hx}" y1="{hy - 16}" x2="{hx}" y2="{hy - 26}" stroke="#1e293b" stroke-width="2.5"/>'
                   f'<circle cx="{hx}" cy="{hy - 28}" r="3.5" fill="#ef4444"/>')
        if gear == "robot spikes":
            for k in range(7):
                a = math.pi * (0.1 + 0.8 * k / 6)
                x0, y0 = 50 + 18 * math.cos(a + math.pi), 82 + 26 * math.sin(a + math.pi)
                out.append(f'<path d="M{x0 - 4:.1f} {y0:.1f} L{x0 + 4:.1f} {y0:.1f} L{50 + 34 * math.cos(a + math.pi):.1f} '
                           f'{82 + 40 * math.sin(a + math.pi):.1f} Z" fill="#fda4af" stroke="#1e293b" stroke-width="1.2"/>')
    else:
        out.append(f'<circle cx="{hx}" cy="{hy}" r="16" fill="{color}"/>')
        if gear.startswith("ninja"):
            out.append(f'<rect x="{hx - 15}" y="{hy - 6}" width="30" height="10" rx="4" fill="#f1f5f9"/>'
                       f'<circle cx="{hx - 6}" cy="{hy - 1}" r="2.6" fill="#111"/><circle cx="{hx + 6}" cy="{hy - 1}" r="2.6" fill="#111"/>'
                       f'<path d="M{hx - 10} {hy - 6} l7 2 M{hx + 10} {hy - 6} l-7 2" stroke="#111" stroke-width="1.8"/>')
            if gear == "ninja boss":
                out.append(f'<path d="M{hx + 14} {hy - 2} q16 -6 22 6 q-12 -2 -20 4 Z" fill="#dc2626"/>')
        else:
            # an angry face looking right at you
            out.append(f'<circle cx="{hx - 6}" cy="{hy - 1}" r="3.2" fill="#ffffff"/><circle cx="{hx + 6}" cy="{hy - 1}" r="3.2" fill="#ffffff"/>'
                       f'<circle cx="{hx - 6}" cy="{hy}" r="1.6" fill="#111"/><circle cx="{hx + 6}" cy="{hy}" r="1.6" fill="#111"/>'
                       f'<path d="M{hx - 11} {hy - 7} l8 3 M{hx + 11} {hy - 7} l-8 3" stroke="#111" stroke-width="2"/>'
                       f'<path d="M{hx - 6} {hy + 8} q6 -4 12 0" stroke="#111" stroke-width="2" fill="none"/>')
        if gear == "bandana":
            out.append(f'<path d="M{hx - 16} {hy - 8} Q{hx} {hy - 14} {hx + 16} {hy - 8} L{hx + 16} {hy - 3} Q{hx} {hy - 9} {hx - 16} {hy - 3} Z" fill="#475569"/>')
        elif gear == "horns":
            out.append(f'<path d="M{hx - 12} {hy - 10} q-10 -10 -6 -22 q4 10 12 14 Z" fill="#f5f5f4" stroke="#57534e"/>'
                       f'<path d="M{hx + 12} {hy - 10} q10 -10 6 -22 q-4 10 -12 14 Z" fill="#f5f5f4" stroke="#57534e"/>')
        elif gear == "spikes":
            out.append("".join(f'<path d="M{hx + dx - 5} {hy - 13} L{hx + dx} {hy - 26} L{hx + dx + 5} {hy - 13} Z" fill="#fde047" '
                               'stroke="#9a3412" stroke-width="1"/>' for dx in (-10, 0, 10)))
        elif gear == "crown":
            out.append(f'<path d="M{hx - 14} {hy - 12} l4 -14 l6 8 l4 -12 l4 12 l6 -8 l4 14 Z" fill="#facc15" stroke="#a16207" stroke-width="1.5"/>'
                       f'<circle cx="{hx}" cy="{hy - 16}" r="2.5" fill="#dc2626"/>')
    return svg_doc(100, 180, "".join(out))


# --------------------------------------------------------------------------------------------- the hero's own fists
HAND_POSES = {
    # (left fist x, y, size), (right fist x, y, size), kick?  -- arms come up from the bottom corners
    "idle":    ((150, 262, 1.0), (330, 262, 1.0), False),
    "punch L": ((236, 176, 1.45), (350, 300, 0.9), False),
    "punch R": ((130, 300, 0.9), (244, 176, 1.45), False),
    "kick":    ((110, 312, 0.85), (370, 312, 0.85), True),
    "dodge L": ((70, 268, 0.95), (230, 282, 0.95), False),
    "dodge R": ((250, 282, 0.95), (410, 268, 0.95), False),
    "hurt":    ((110, 336, 0.9), (370, 336, 0.9), False),
    "spin":    ((36, 214, 1.0), (444, 214, 1.0), False),
}


def _arm_and_fist(x, y, size, side, color, dark):
    """An arm from the bottom corner to a fist at (x, y)."""
    bx = 60 if side < 0 else 420
    w = 34 * size
    arm = (f'<path d="M{bx - w:.0f} 380 L{x - w * 0.6:.0f} {y + 18 * size:.0f} L{x + w * 0.6:.0f} {y + 18 * size:.0f} L{bx + w:.0f} 380 Z" '
           f'fill="{color}" stroke="#ffffff" stroke-width="5" stroke-linejoin="round"/>'
           f'<path d="M{bx:.0f} 380 L{x:.0f} {y + 20 * size:.0f}" stroke="{dark}" stroke-width="{6 * size:.1f}" opacity="0.35"/>')
    fw, fh = 70 * size, 58 * size
    fist = (f'<rect x="{x - fw / 2:.0f}" y="{y - fh / 2:.0f}" width="{fw:.0f}" height="{fh:.0f}" rx="{18 * size:.0f}" '
            f'fill="{color}" stroke="#ffffff" stroke-width="6"/>'
            + "".join(f'<line x1="{x + k * fw / 4:.0f}" y1="{y - fh / 2 + 6:.0f}" x2="{x + k * fw / 4:.0f}" y2="{y - 2 * size:.0f}" '
                      f'stroke="{dark}" stroke-width="{3 * size:.1f}" stroke-linecap="round"/>' for k in (-1, 0, 1))
            + f'<path d="M{x - side * fw / 2:.0f} {y + 6 * size:.0f} q{-side * 12 * size:.0f} {6 * size:.0f} {side * 4 * size:.0f} {18 * size:.0f}" '
              f'stroke="{dark}" stroke-width="{4 * size:.1f}" fill="none" stroke-linecap="round"/>'
            + f'<ellipse cx="{x - fw * 0.18:.0f}" cy="{y - fh * 0.22:.0f}" rx="{fw * 0.18:.0f}" ry="{fh * 0.1:.0f}" fill="#ffffff" opacity="0.3"/>')
    return arm + fist


def hands_svg(color, dark, pose):
    """What you see of yourself in first person: two fists (or a kick) at the bottom of the screen (480 x 360)."""
    (lx, ly, ls), (rx, ry, rs), kick = HAND_POSES[pose]
    out = _arm_and_fist(lx, ly, ls, -1, color, dark) + _arm_and_fist(rx, ry, rs, 1, color, dark)
    if kick:   # a foot shoots up from the bottom middle
        out += (f'<path d="M190 380 L222 236 L268 236 L290 380 Z" fill="{dark}" stroke="#ffffff" stroke-width="5"/>'
                '<path d="M196 250 Q206 168 246 158 Q290 160 294 214 L298 244 L190 252 Z" fill="#1f2937" stroke="#ffffff" stroke-width="5"/>'
                '<path d="M200 236 L294 230" stroke="#f8fafc" stroke-width="5"/>'
                '<path d="M226 176 l20 -6 M222 192 l26 -6" stroke="#94a3b8" stroke-width="4" stroke-linecap="round"/>')
    if pose == "spin":
        out += ('<path d="M60 150 Q240 60 420 150" stroke="#ffffff" stroke-width="6" fill="none" opacity="0.6" stroke-dasharray="40 18"/>'
                '<path d="M90 250 Q240 330 390 250" stroke="#7dd3fc" stroke-width="5" fill="none" opacity="0.6" stroke-dasharray="30 16"/>')
    return svg_doc(480, 360, out)


def aim_svg():
    """A glowing mark on the path showing which lane you are facing."""
    return svg_doc(120, 40, '<ellipse cx="60" cy="20" rx="56" ry="15" fill="#facc15" opacity="0.28"/>'
                            '<ellipse cx="60" cy="20" rx="56" ry="15" fill="none" stroke="#fde047" stroke-width="4" opacity="0.8"/>'
                            '<path d="M48 14 L60 4 L72 14" stroke="#fde047" stroke-width="4" fill="none" stroke-linecap="round"/>')


def flash_svg(color):
    return svg_doc(480, 360, f'<rect width="480" height="360" fill="{color}"/>')


def shot_svg():
    """The spiky ball a boss throws at you."""
    spikes = "".join(f'<path d="M{30 + 16 * math.cos(a):.1f} {30 + 16 * math.sin(a):.1f} L{30 + 28 * math.cos(a + 0.2):.1f} '
                     f'{30 + 28 * math.sin(a + 0.2):.1f} L{30 + 16 * math.cos(a + 0.4):.1f} {30 + 16 * math.sin(a + 0.4):.1f} Z" '
                     'fill="#fda4af" stroke="#1e293b" stroke-width="1.5"/>' for a in [k * math.pi / 4 for k in range(8)])
    return svg_doc(60, 60, spikes + '<circle cx="30" cy="30" r="17" fill="#7f1d1d" stroke="#ffffff" stroke-width="3"/>')
