"""The drawings. Each function gives three layers: what is behind, the ground (water, bench), and what is in front of it. Wider pictures put their own, longer ground in the middle. Every mark is drawn on a square of 256, and comes in up to three versions: full, small for 48 pixels and below, and tiny for exactly 16."""

INDIGO, DEEP, NIGHT, LILAC, MIST, INK = '#5243bd', '#32278a', '#1d1650', '#b3a9ff', '#f3f1ff', '#17122f'
CORAL, SPICE, EMBER, CREAM, PINE, MINT, PLATE = '#ff9a86', '#f59342', '#b9521a', '#fff4e4', '#0f5f5a', '#6fd3bd', '#e9e8f2'


def eye(x, y, h=30, colour=INK, shine=True):
    """The same eye for the whole family."""
    w = h * .74
    e = f'<ellipse cx="{x}" cy="{y}" rx="{w / 2:.1f}" ry="{h / 2:.1f}" fill="{colour}"/>'
    return e + (f'<circle cx="{x + w * .13:.1f}" cy="{y - h * .2:.1f}" r="{h * .15:.1f}" fill="#fff"/>' if shine else '')


def line(d, colour, width):
    return f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'


def fill(d, colour, more=''):
    return f'<path d="{d}" fill="{colour}"{more}/>'


def pixels(points, colour):
    """Squares of 16, so that they land exactly on the pixels of a 16-pixel icon."""
    return ''.join(f'<rect x="{x * 16}" y="{y * 16}" width="16" height="16" fill="{colour}"/>' for x, y in points)


def porpoise(size='full'):
    """Peeking out of the water, seen from the front."""
    s = fill('M100 86C104 58 120 38 154 30C147 48 150 66 162 86Z', LILAC) + fill('M34 256V178C34 108 74 64 128 64S222 108 222 178V256Z', LILAC)
    if size == 'tiny':
        return (s + fill('M64 256V208L80 176H176L192 208V256Z', MIST) + pixels([(x, y) for x in (4, 5, 10, 11) for y in (7, 8, 9)] + [(6, 11), (7, 12), (8, 12), (9, 11)], INK),
                f'<rect y="224" width="256" height="32" fill="{DEEP}"/>', '')
    if size == 'small':
        return (s + fill('M58 256C58 190 88 164 128 164S198 190 198 256Z', MIST) + eye(80, 146, 46, shine=False) + eye(176, 146, 46, shine=False)
                + line('M102 182Q128 208 154 182', INK, 13), fill('M0 224Q32 208 64 224T128 224T192 224T256 224V256H0Z', DEEP), '')
    return (s + fill('M58 256C58 192 88 162 128 162S198 192 198 256Z', MIST) + eye(80, 146, 34) + eye(176, 146, 34) + line('M100 180Q128 204 156 180', INK, 7.5)
            + f'<ellipse cx="66" cy="180" rx="13" ry="8.500" fill="{CORAL}"/><ellipse cx="190" cy="180" rx="13" ry="8.500" fill="{CORAL}"/>',
            fill('M0 214Q32 198 64 214T128 214T192 214T256 214V256H0Z', DEEP) + line('M22 238Q38 230 54 238M178 240Q194 232 210 240', LILAC, 5), '')


def gcdev(size='full'):
    """A screen that looks over the edge of the workbench. Its left eye is a prompt."""
    if size == 'tiny':
        return (f'<rect x="32" y="32" width="192" height="192" rx="32" fill="{CREAM}"/><rect x="48" y="48" width="160" height="144" rx="16" fill="{INK}"/>'
                + pixels([(4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (5, 7), (5, 8), (4, 8), (9, 5), (10, 5), (9, 6), (10, 6), (9, 7), (10, 7), (9, 8), (10, 8)], CREAM), f'<rect y="208" width="256" height="48" fill="{EMBER}"/>', '')
    if size == 'small':
        return (f'<rect x="30" y="32" width="196" height="190" rx="44" fill="{CREAM}"/><rect x="52" y="54" width="152" height="136" rx="28" fill="{INK}"/>'
                + line('M80 98L108 121L80 144', CREAM, 19) + f'<ellipse cx="164" cy="121" rx="17" ry="25" fill="{CREAM}"/>' , fill('M0 208H256V256H0Z', EMBER), '')
    return (f'<rect x="32" y="28" width="192" height="194" rx="44" fill="{CREAM}"/><rect x="53" y="49" width="150" height="126" rx="28" fill="{INK}"/>'
            + line('M80 87L103 105L80 123', CREAM, 12) + f'<ellipse cx="162" cy="105" rx="12.500" ry="18" fill="{CREAM}"/>' + line('M108 138Q128 154 148 138', CREAM, 8)
            + f'<ellipse cx="78" cy="146" rx="11" ry="7" fill="{SPICE}"/><ellipse cx="178" cy="146" rx="11" ry="7" fill="{SPICE}"/>',
            fill('M0 210H256V256H0Z', EMBER) + line('M28 232H84M150 236H224', SPICE, 5),
            ''.join(f'<rect x="{x}" y="196" width="28" height="25" rx="11" fill="{CREAM}" stroke="{EMBER}" stroke-width="4"/>' for x in (60, 168)))


ICONS = {
    'porpoise': '<path d="M3.500 17.500V16C3.500 10.500 7 7.500 12 7.500s8.500 3 8.500 8.500v1.500M10 7.700C10.200 5.500 11.500 4 14.200 3.500c-.7 1.500-.6 2.800.1 4.200M8 13v1M16 13v1M10 16.200q2 1.600 4 0M2 20.500q1.700-1.200 3.300 0t3.300 0 3.400 0 3.300 0 3.300 0 3.400 0"/>',
    'gcdev': '<path d="M4.500 18V7A3 3 0 0 1 7.500 4h9a3 3 0 0 1 3 3v11M2 20.500h20M8.500 8.500l2.300 2-2.300 2M15.500 9.500v2M10 15.500q2 1.300 4 0"/>',
}
GROUND = {'porpoise': INDIGO, 'gcdev': SPICE}
DRAW = {'porpoise': porpoise, 'gcdev': gcdev}


def tile(name, look='full', radius=58, size=256):
    """The mark on its own ground. A radius of 0 fills the square, for places that round it themselves."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="{size}" height="{size}"><clipPath id="c"><rect width="256" height="256" rx="{radius}"/></clipPath>'
            f'<g clip-path="url(#c)"><rect width="256" height="256" fill="{GROUND[name]}"/>{''.join(DRAW[name](look))}</g></svg>\n')
