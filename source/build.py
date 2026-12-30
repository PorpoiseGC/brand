"""Makes every file of the brand set from marks.py and letters.json: python3 source/build.py
Needs rsvg-convert, and ImageMagick for the icons made from the rendered GameCube (source/render.mjs). It opens no network connection."""
import base64, json, shutil, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from marks import *

HERE = Path(__file__).parent; TOP = HERE.parent
LETTERS = json.loads((HERE / 'letters.json').read_text()); jobs = []
ROUND, PLAIN, MONO = 'Fredoka 600', 'Geist 450', 'Geist Mono 500'
STRONG = {'light': '#1a1824', 'dark': '#f3f2f8'}


def width(text, size, face=ROUND): return LETTERS[face][text]['width'] * size / 100


def words(text, x, y, size, colour, face=ROUND):
    """Words as outlines. y is the line that the letters stand on."""
    return f'<path transform="translate({x:g} {y:g}) scale({size / 100:g})" fill="{colour}" d="{LETTERS[face][text]["d"]}"/>'


def svg(w, h, body, radius=0):
    clip = f'<clipPath id="r"><rect width="{w:g}" height="{h:g}" rx="{radius}"/></clipPath>' if radius else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}">{clip}' + (f'<g clip-path="url(#r)">{body}</g>' if radius else body) + '</svg>\n'


def save(path, text, *sizes):
    """Writes the SVG, and a PNG for each (name, width)."""
    p = TOP / path; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text)
    for name, w in sizes: jobs.append(['rsvg-convert', '-w', str(w), '-o', str(p.parent / name), str(p)])


def at(body, x, y, k=1.0): return f'<g transform="translate({x:g} {y:g}) scale({k:g})">{body}</g>'


def sea(w, h, y, colour, step=64, high=16, shift=0):
    """Water from one side to the other, down to the bottom."""
    d = f'M{-shift:g} {y:g}q{step / 2:g} {-high:g} {step:g} 0'; x = step - shift
    while x < w: d += f't{step:g} 0'; x += step
    return fill(d + f'V{h:g}H{-shift:g}Z', colour)


def ripples(places, colour, k=1.0): return ''.join(line(f'M{x:g} {y:g}q{16 * k:g} {-8 * k:g} {32 * k:g} 0', colour, 5 * k) for x, y in places)


# ---- One face each ----
for name, title in (('porpoise', 'Porpoise'), ('gcdev', 'gcdev')):
    save(f'{name}/mark.svg', tile(name)); save(f'{name}/mark-square.svg', tile(name, radius=0), ('apple-touch-icon.png', 180), ('avatar-512.png', 512))
    save(f'{name}/mark-small.svg', tile(name, 'small'), ('favicon-32.png', 32), ('favicon-48.png', 48)); save(f'{name}/mark-tiny.svg', tile(name, 'tiny'), ('favicon-16.png', 16))
    for w in (96, 192, 512): jobs.append(['rsvg-convert', '-w', str(w), '-o', str(TOP / name / f'icon-{w}.png'), str(TOP / name / 'mark.svg')])
    save(f'{name}/line-icon.svg', f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>\n')
    for mode, colour in STRONG.items():
        w = width(title, 100); save(f'{name}/wordmark-{mode}.svg', svg(w + 8, 116, words(title, 4, 86, 100, colour)))
        inside = tile(name).split('\n')[0].replace('<svg ', '<svg x="0" y="0" ', 1).replace('width="256" height="256">', 'width="128" height="128">', 1)
        w = 128 + 30 + width(title, 92) + 6; save(f'{name}/lockup-{mode}.svg', svg(w, 128, inside + words(title, 158, 94, 92, colour)), (f'lockup-{mode}.png', round(w * 2)))

# ---- The site keeps its own rendered cube, made again without lettering ----
(TOP / 'gamecube.guide').mkdir(exist_ok=True); CLEAN = str(HERE / 'gamecube.png')   # the console without any lettering
subprocess.run(['magick', CLEAN, '-trim', '+repage', '-filter', 'Lanczos', '-resize', '96x96', '-background', 'none', '-gravity', 'center', '-extent', '96x96', '-strip', str(TOP / 'gamecube.guide/favicon-96.png')], check=True)
for file, w, part in (('icon-192', 192, .72), ('icon-512', 512, .72), ('apple-touch-icon', 180, .8)): subprocess.run(['magick', CLEAN, '-trim', '+repage', '-resize', f'{round(w * part)}x', '-background', '#0f0d1c', '-gravity', 'center', '-extent', f'{w}x{w}', '-strip', str(TOP / f'gamecube.guide/{file}.png')], check=True)
picture = lambda p, kind='png': f'data:image/{kind};base64,' + base64.b64encode(Path(p).read_bytes()).decode()
for mode, colour in STRONG.items():
    a = width('gamecube.', 92); w = 128 + 22 + a + width('guide', 92) + 6
    save(f'gamecube.guide/lockup-{mode}.svg', svg(w, 128, f'<image x="0" y="0" width="128" height="128" xlink:href="{picture(TOP / "gamecube.guide/favicon-96.png")}"/>' + words('gamecube.', 150, 94, 92, colour) + words('guide', 150 + a, 94, 92, {'light': '#4a3bb0', 'dark': '#b9b0ff'}[mode])), (f'lockup-{mode}.png', round(w)))

# ---- Cubeaway is the rendered GameCube too, without any lettering. App icons keep the site's dark ground; favicons have none ----
def picture_at(file, x, y, w): return f'<image x="{x:g}" y="{y:g}" width="{w:g}" height="{w:g}" xlink:href="{picture(HERE / file)}"/>'


CONSOLE = str(HERE / 'gamecube.png'); (TOP / 'cubeaway').mkdir(exist_ok=True); shutil.copy(CONSOLE, TOP / 'cubeaway/mark.png')
for w in (16, 32, 48, 96): jobs.append(['magick', CONSOLE, '-trim', '+repage', '-filter', 'Lanczos', '-resize', f'{w}x{w}', '-background', 'none', '-gravity', 'center', '-extent', f'{w}x{w}', '-strip', str(TOP / f'cubeaway/favicon-{w}.png')])
for file, w, part in (('icon-192', 192, .72), ('icon-512', 512, .72), ('apple-touch-icon', 180, .8)): jobs.append(['magick', CONSOLE, '-trim', '+repage', '-resize', f'{round(w * part)}x', '-background', '#0f0d1c', '-gravity', 'center', '-extent', f'{w}x{w}', '-flatten', '-strip', str(TOP / f'cubeaway/{file}.png')])
for mode, colour in STRONG.items():
    w = 128 + 26 + width('Cubeaway', 92) + 6; save(f'cubeaway/wordmark-{mode}.svg', svg(width('Cubeaway', 100) + 8, 116, words('Cubeaway', 4, 86, 100, colour)))
    save(f'cubeaway/lockup-{mode}.svg', svg(w, 128, picture_at('gamecube.png', -6, -9, 148) + words('Cubeaway', 154, 94, 92, colour)), (f'lockup-{mode}.png', round(w * 2)))

# ---- The organization ----
save('org/avatar.svg', tile('porpoise', 'small', radius=0), ('avatar.png', 512))


def family(x, y, k, water, ripple, w, h, line_y):
    """All three, in the same water."""
    p, g = porpoise(), gcdev()
    s = picture_at('gamecube.png', x + 322 * k, line_y - .7 * 252 * k, 252 * k) + at(g[0], x - 180 * k, y + 52 * k, k * .8)
    s += at(p[0], x + 40 * k, y, k)
    return s + sea(w, h, line_y, water, 64, 16) + ripples([(x - 120 * k, line_y + 34), (x + 150 * k, line_y + 44), (x + 400 * k, line_y + 32)], ripple)


for mode, ground, water, ripple, text in (('light', '#e4dfff', INDIGO, LILAC, STRONG['light']), ('dark', NIGHT, INDIGO, LILAC, '#fff')):
    body = f'<rect width="1280" height="320" fill="{ground}"/>' + family(742, 58, .88, water, ripple, 1280, 320, 252) + words('Porpoise', 64, 140, 104, text) + words('Homebrew with a porpoise.', 67, 196, 34, {'light': '#4a3bb0', 'dark': LILAC}[mode])
    save(f'org/banner-{mode}.svg', svg(1280, 320, body, 28), (f'banner-{mode}.png', 2560))


# ---- Social previews ----
def social(file, ground, scene, title, size, lines, colour, soft, foot):
    s = f'<rect width="1280" height="640" fill="{ground}"/>' + scene; y = 236
    if isinstance(title, tuple): s += words(title[0], 80, y, size, colour) + words(title[1], 80 + width(title[0], size), y, size, LILAC)
    else: s += words(title, 80, y, size, colour)
    small = 38 if max(width(t, 38, PLAIN) for t in lines) < 620 else 32
    for i, text in enumerate(lines): s += words(text, 84, y + 76 + i * small * 1.4, small, soft, PLAIN)
    save(f'social/{file}.svg', svg(1280, 640, s + words(foot, 84, 596, 24, '#fff' if ground == SPICE else colour, MONO)), (f'{file}.png', 1280))


def star(x, y, r, turn=0):
    from math import cos, sin, pi
    pts = ' '.join(f'{x + (r if i % 2 == 0 else r * .52) * sin(i * pi / 5 + turn):.1f},{y - (r if i % 2 == 0 else r * .52) * cos(i * pi / 5 + turn):.1f}' for i in range(10))
    return f'<polygon points="{pts}" fill="#ffd36b" stroke="#ffd36b" stroke-width="{r * .3:.1f}" stroke-linejoin="round"/>'


K = 2.05
def swimmer(ground, extra=''): return extra + at(porpoise()[0], 716, 78, K) + sea(1280, 640, 514, ground, 64 * K, 16 * K, 20) + ripples([(790, 578), (1090, 590), (560, 566)], LILAC, 1.7)
def bench(): return at(gcdev()[0], 716, 78, K) + f'<rect y="510" width="1280" height="130" fill="{EMBER}"/>' + line('M560 558H700M1010 566H1180M770 606H870', SPICE, 9) + at(gcdev()[2], 716, 78, K)


social('framework', INDIGO, swimmer(DEEP), 'Porpoise', 132, ['Make your own GameCube', 'game, in Rust.'], '#fff', '#e4dfff', 'gamecube.guide/porpoise')
social('porpoise-samples', NIGHT, swimmer(INDIGO, star(1160, 130, 44, .25) + star(790, 150, 30, -.3) + star(1210, 270, 20, .1)), 'Porpoise samples', 78, ['Games to play, read and change.'], '#fff', '#cfc8ff', 'gamecube.guide/porpoise')
social('gcdev', SPICE, bench(), 'gcdev', 150, ['Build it, test it, see what a change did.', 'For GameCube programs in C.'], INK, INK, 'gamecube.guide/gcdev')
social('dolphin', '#d8d5e4', at(''.join(gcdev()[::2]), 830, 190, 1.25), 'Dolphin, for gcdev', 72, ['A changed copy of the emulator, for testing.', 'This is not the official Dolphin.'], INK, '#373443', 'gamecube.guide/gcdev')
social('cubeaway', MINT, '<ellipse cx="990" cy="572" rx="215" ry="24" fill="#4fb5a0"/>' + picture_at('gamecube-apart.png', 695, 12, 580), 'Cubeaway', 124, ['Take a GameCube apart', 'without a screwdriver.'], INK, INK, 'gamecube.guide/explore')
social('gamecube.guide', '#0f0d1c', picture_at('gamecube.png', 742, 70, 480), ('gamecube.', 'guide'), 80, ['Your GameCube can still', 'learn new things.'], '#fff', '#d2cfdd', 'gamecube.guide')


def library(back, page, rows):
    """The rendered GameCube looks out from behind a page of code. Each row is where its bars start, how long they are, and their colour."""
    s = picture_at('gamecube.png', 800, 34, 400) + f'<rect x="700" y="300" width="500" height="420" rx="26" fill="{back}"/><rect x="716" y="284" width="500" height="420" rx="26" fill="{page}"/>'
    for i, bars in enumerate(rows):
        for x, w, colour in bars: s += f'<rect x="{x}" y="{332 + i * 46}" width="{w}" height="18" rx="9" fill="{colour}"/>'
    return s


CODE = [[(760, 90, INDIGO), (864, 190, LILAC)], [(760, 24, LILAC)], [(800, 150, INDIGO), (964, 120, LILAC)], [(800, 220, LILAC)], [(840, 110, INDIGO), (964, 170, LILAC)], [(800, 130, LILAC)], [(760, 24, LILAC)]]
NEW = [[(760, 90, LILAC), (864, 190, INDIGO)], [(760, 24, INDIGO)], [(800, 150, MINT), (964, 120, MINT)], [(800, 220, MINT)], [(840, 110, LILAC), (964, 170, INDIGO)], [(800, 130, MINT)], [(760, 24, INDIGO)]]
social('docs-libogc', '#e4dfff', library(LILAC, '#fff', CODE), 'libogc', 150, ['Write GameCube programs in C.', 'Guides, examples and every function.', 'These are not the official docs.'], INK, '#373443', 'gamecube.guide/libogc')
social('docs-libogc2', NIGHT, library(INDIGO, '#0f0d1c', NEW), 'libogc2', 150, ['What is different from libogc,', 'and every function.', 'These are not the official docs.'], '#fff', '#cfc8ff', 'gamecube.guide/libogc2')
social('org', NIGHT, family(700, 246, .92, INDIGO, LILAC, 1280, 640, 446), 'PorpoiseGC', 104, ['Tools for making things', 'that run on a GameCube.'], '#fff', '#cfc8ff', 'github.com/PorpoiseGC')

# ---- On the console: 96x32 for the opening.bnr of a disc or a loader, 32x32 for the memory card, 640x160 for Dolphin Depot ----
for name, title, size, colour, extra in (('porpoise', 'Porpoise', 15, '#fff', ''), ('gcdev', 'gcdev', 20, INK, '')):
    a, g, b = DRAW[name]('small')
    ground = {'porpoise': sea(96, 32, 28, DEEP, 8, 2), 'gcdev': f'<rect y="26" width="96" height="6" fill="{EMBER}"/>'}[name]
    save(f'console/{name}-banner.svg', svg(96, 32, f'<rect width="96" height="32" fill="{GROUND[name]}"/>' + at(a, 0, 0, .125) + ground + at(b, 0, 0, .125) + words(title, 33, 19, size, colour)), (f'{name}-banner.png', 96))
    save(f'console/{name}-icon.svg', tile(name, 'small', radius=0), (f'{name}-icon.png', 32))
save('console/cubeaway-banner.svg', svg(96, 32, f'<rect width="96" height="32" fill="{MINT}"/>' + picture_at('gamecube.png', -.5, -1.500, 34.500) + words('Cubeaway', 33, 20.5, 13, INK)), ('cubeaway-banner.png', 96))
save('console/cubeaway-icon.svg', svg(32, 32, f'<rect width="32" height="32" fill="{MINT}"/>' + picture_at('gamecube.png', -1, -1.500, 35)), ('cubeaway-icon.png', 32))
save('console/cubeaway-hero.svg', svg(640, 160, f'<rect width="640" height="160" fill="{MINT}"/><ellipse cx="522" cy="142" rx="66" ry="8" fill="#4fb5a0"/>' + picture_at('gamecube.png', 446, -4, 158) + words('Cubeaway', 36, 76, 52, INK) + words('Take a GameCube apart', 38, 108, 20, INK, PLAIN) + words('without a screwdriver.', 38, 133, 20, INK, PLAIN)), ('cubeaway-hero.png', 640))

with ThreadPoolExecutor(6) as pool: list(pool.map(lambda j: subprocess.run(j, check=True), jobs))
print(len(jobs), 'pictures')
