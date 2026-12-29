"""Generate the no-script SVG from the same geometry as the interactive strip."""
import json
from pathlib import Path
import subprocess

TARGET = Path(__file__).resolve().parents[1] / 'dist/assets/intersection.svg'
MODEL = Path(__file__).with_name('mobius.js')
EMBLEM = '''<g transform="translate(250 169) scale(1.55)">
  <g transform="rotate(-29)" stroke="#116875" stroke-width="1.9">
    <ellipse class="orbit" rx="19.5" ry="7.6"/>
    <circle cx="15.6" cy="-4.56" r="2.8" fill="#116875" stroke="white" stroke-width="1"/>
  </g>
  <path d="M0-16V17M-8.5-5.5H8.5" stroke="white" stroke-width="6.5"/>
  <path class="cross" d="M0-16V17M-8.5-5.5H8.5" stroke="#bb711f" stroke-width="3.5"/>
  <path class="orbit" transform="rotate(-29)" d="M19.5 0A19.5 7.6 0 0 1 -19.5 0" stroke="#116875" stroke-width="1.9"/>
</g>'''


def pair(point):
    return ' '.join(f'{v:.1f}' for v in point)


def ribbon():
    # A patch has three sampled cross sections, ordered back to front.
    patches = json.loads(subprocess.check_output(['node', MODEL]))
    # The front ends of the two half-turns must meet in reverse order.
    right = patches[len(patches)//2 - 1][2]
    left = patches[-1][2]
    assert list(map(pair, right)) == list(map(pair, reversed(left)))
    for start, mid, end, colors, grid in patches:
        corners = (start[0], mid[0], end[0], end[-1], mid[-1], start[-1])
        outline = ' '.join(map(pair, corners))
        yield f'<path fill="white" d="M{outline}Z"/>'
        if grid:
            yield f'<path class="grid" d="M{pair(end[0])}L{pair(end[-1])}"/>'
        for i, color in enumerate(colors):
            kind = 'edge' if i in (0, len(colors)-1) else 'fine' if i % 2 else 'thread'
            path = f'M{pair(start[i])}L{pair(mid[i])} {pair(end[i])}'
            yield f'<path class="{kind}" stroke="{color}" d="{path}"/>'


def draw():
    paths = '\n'.join(ribbon())
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="500" height="356" viewBox="0 0 500 356" fill="none">
<title>Seeing Theology · 莫比乌斯环</title>
<desc>科学与神学沿同一条莫比乌斯带相连。Science and theology follow a single continuous Möbius strip.</desc>
<style>
.edge{{stroke-width:2.5}} .thread,.fine{{stroke-width:1.5}}
.grid{{stroke:#bbc9c3;stroke-width:.75}}
@media(max-width:255px){{
  .fine,.grid{{display:none}} .edge{{stroke-width:4}} .thread{{stroke-width:2.6}}
}}
</style>
<g stroke-linecap="round" stroke-linejoin="round">
{paths}
</g>
{EMBLEM}
</svg>
'''


if __name__ == '__main__':
    TARGET.write_text(draw(), encoding='utf-8', newline='\r\n')
