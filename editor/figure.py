"""Draw the continuous, half-twisted ribbon shared by both home pages."""
from math import cos, hypot, pi, sin, tau
from pathlib import Path

TARGET = Path(__file__).resolve().parents[1] / 'dist/assets/intersection.svg'


def point(t, v):
    """Project a strand at offset v (-1 to 1). One circuit reverses its offset."""
    x = 250 + 208 * cos(t) - 13 * cos(t)**2
    y = 91 + 50 * sin(2 * t)
    # The periodic terms concentrate the half twist at the left bend.
    angle = t / 2 + .16 + .31 * sin(2 * t) - .06 * sin(t)
    slope = 100 * cos(2 * t) / 208
    width = 34 * v
    lift = width * sin(angle) / hypot(1, slope)
    return (x + width * cos(angle) * cos(t) + lift * slope * sin(t), y + lift)


def pair(p):
    return ' '.join(f'{a:.2f}'.rstrip('0').rstrip('.') for a in p)


def curve(start, end, v, steps=24):
    """Fit cubic segments with common tangents, including at the two joins."""
    dt = (end - start) / steps

    def handle(t, sign):
        h = 1e-5
        return tuple(a + sign * (b - c) * dt / (6 * h) for a, b, c in
                     zip(point(t, v), point(t + h, v), point(t - h, v)))

    path = 'M' + pair(point(start, v))
    for k in range(steps):
        t = start + k * dt
        path += 'C' + ' '.join(map(pair, (handle(t, 1), handle(t + dt, -1), point(t + dt, v))))
    return path


def first_positive(fn, lo, hi):
    """Bisect a crossing to subpixel accuracy in the 500-unit view box."""
    assert fn(lo) <= 0 <= fn(hi)
    for _ in range(17):
        mid = (lo + hi) / 2
        if fn(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def underpass(v, side):
    # Find the point where this thread emerges from behind the front ribbon.
    # Extending the near edge a little leaves a narrow strip of negative space.
    back = pi / 2 + side * pi
    edge = 1.13 * side

    def clearance(dt):
        x, y = point(back - side * dt, v)
        t = first_positive(lambda u: x - point(u, edge)[0], .55, pi - .55)
        return side * (y - point(t, edge)[1])

    return back - side * first_positive(clearance, 0, .53)


def ribbon():
    # Each stroke goes around both bends without a break. Its far end joins
    # the opposite colour on the reverse pass, hidden behind the crossing.
    lines = []
    for i in range(-8, 9):
        v = i / 8
        ink = 'url(#gold)' if i > 0 else 'url(#sea)' if i < 0 else '#7c9285'
        kind = 'edge' if abs(i) == 8 else 'fine' if i % 2 else 'thread'
        opacity = .46 + .54 * abs(v)
        path = curve(underpass(v, -1), underpass(v, 1), v)
        lines.append(f'<path class="{kind}" stroke="{ink}" opacity="{opacity:.2f}" d="{path}"/>')
    return '\n'.join(lines)


def draw():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="500" height="182" viewBox="0 0 500 182" fill="none">
<title>Seeing Theology · 莫比乌斯环</title>
<desc>科学与神学沿同一条莫比乌斯带相连。Science and theology follow a single continuous Möbius strip.</desc>
<style>
.edge{{stroke-width:2}} .thread,.fine{{stroke-width:1.12}}
@media(max-width:270px){{
  .fine{{display:none}} .edge{{stroke-width:3.6}} .thread{{stroke-width:2.1}}
}}
@media(max-width:155px){{
  .edge{{stroke-width:5}} .thread{{stroke-width:3.3}}
  .orbit{{stroke-width:3.5}} .cross{{stroke-width:5.2}}
}}
</style>
<defs>
  <linearGradient id="sea" gradientUnits="userSpaceOnUse" x1="17" x2="483">
    <stop stop-color="#0d5966"/><stop offset=".26" stop-color="#137984"/>
    <stop offset=".53" stop-color="#0a5262"/><stop offset=".83" stop-color="#19818a"/><stop offset="1" stop-color="#116875"/>
  </linearGradient>
  <linearGradient id="gold" gradientUnits="userSpaceOnUse" x1="17" x2="483">
    <stop stop-color="#ad651c"/><stop offset=".28" stop-color="#ce892c"/>
    <stop offset=".56" stop-color="#ae6017"/><stop offset=".82" stop-color="#d69332"/><stop offset="1" stop-color="#b76a1e"/>
  </linearGradient>
</defs>
<g stroke-linecap="round" stroke-linejoin="round">
{ribbon()}
</g>
<g transform="translate(250 91)">
  <circle r="21.2" fill="white"/>
  <g transform="rotate(-29)" stroke="#116875" stroke-width="1.9">
    <ellipse class="orbit" rx="19.5" ry="7.6"/>
    <circle cx="15.6" cy="-4.56" r="2.8" fill="#116875" stroke="white" stroke-width="1"/>
  </g>
  <path d="M0-16V17M-8.5-5.5H8.5" stroke="white" stroke-width="6.5"/>
  <path class="cross" d="M0-16V17M-8.5-5.5H8.5" stroke="#bb711f" stroke-width="3.5"/>
  <path class="orbit" transform="rotate(-29)" d="M19.5 0A19.5 7.6 0 0 1 -19.5 0" stroke="#116875" stroke-width="1.9"/>
</g>
</svg>
'''


if __name__ == '__main__':
    for v in (-1, -.5, 0, .5, 1):
        assert pair(point(0, v)) == pair(point(tau, -v))
    TARGET.write_text(draw(), encoding='utf-8', newline='\n')
