"""Makes index.html, the page that shows the whole set: python3 source/page.py"""
from pathlib import Path

TOP = Path(__file__).parent.parent
img = lambda src, w, alt='', cls='': f'<img src="{src}" width="{w}" alt="{alt}" {f"class={cls}" if cls else ""}>'


def project(name, title, text):
    lock = f'<div class="ground light">{img(f"{name}/lockup-light.png", 300, title)}</div><div class="ground dark">{img(f"{name}/lockup-dark.png", 300, title)}</div>'
    if name == 'gamecube.guide': return f'<article class="project"><h3>{title}</h3><p>{text}</p>{lock}</article>'
    sizes = ''.join(img(f'{name}/{f}', w) for f, w in (('icon-192.png', 96), ('favicon-48.png', 48), ('favicon-32.png', 32), ('favicon-16.png', 16)))
    icon = '' if name == 'cubeaway' else (TOP / name / 'line-icon.svg').read_text().replace('width="24" height="24"', 'width="{0}" height="{0}"')
    return f'<article class="project"><h3>{title}</h3><p>{text}</p>{lock}<div class="ground light">{sizes}<span class="gap"></span>{icon.format(48)}{icon.format(18)}</div><div class="ground dark">{sizes}<span class="gap"></span>{icon.format(48)}{icon.format(18)}</div></article>'


colours = [('Indigo', '#5243bd', 'Porpoise, and buttons on the site'), ('Deep', '#32278a', 'Water'), ('Night', '#1d1650', 'Dark ground'), ('Lilac', '#b3a9ff', 'The porpoise'), ('Mist', '#f3f1ff', 'Its belly'), ('Ink', '#17122f', 'Eyes and words'), ('Coral', '#ff9a86', 'Cheeks only'), ('Spice', '#f59342', 'gcdev'), ('Ember', '#b9521a', 'The bench'), ('Cream', '#fff4e4', 'The screen'), ('Mint', '#6fd3bd', 'Cubeaway'), ('Midnight', '#0f0d1c', 'App icons, the site')]
social = [('framework', 'framework'), ('porpoise-samples', 'porpoise-samples'), ('gcdev', 'gcdev'), ('cubeaway', 'cubeaway'), ('gamecube.guide', 'gamecube.guide'), ('docs-libogc', 'docs-libogc'), ('docs-libogc2', 'docs-libogc2'), ('dolphin', 'dolphin'), ('org', '.github')]
html = f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Porpoise: the brand set</title><link rel="icon" href="porpoise/favicon-32.png">
<style>
@font-face{{font-family:Fredoka;src:url(fonts/fredoka.woff2);font-weight:300 700}}@font-face{{font-family:Geist;src:url(fonts/geist.woff2);font-weight:100 900}}@font-face{{font-family:"Geist Mono";src:url(fonts/geist-mono.woff2);font-weight:100 900}}
*{{box-sizing:border-box}}body{{margin:0;background:#f5f4f9;color:#373443;font:400 16px/1.6 Geist,system-ui,sans-serif}}main{{width:min(1240px,100% - 40px);margin:auto;padding:28px 0 90px}}img{{display:block;height:auto;max-width:100%}}
h1,h2,h3{{font-family:Fredoka;font-weight:600;color:#1a1824;line-height:1.15;margin:0}}h1{{font-size:44px;margin:34px 0 10px}}h2{{font-size:32px;margin:76px 0 8px}}h3{{font-size:22px}}p{{margin:10px 0;max-width:76ch}}b{{color:#1a1824}}code{{font:14px "Geist Mono",monospace}}.small,figcaption{{font-size:13.5px;color:#5b5769}}figure{{margin:0}}figcaption{{margin-top:7px}}a{{color:#4a3bb0}}
.three{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:22px}}.two{{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:22px}}article{{background:#fff;border:1px solid #1a182418;border-radius:20px;padding:22px}}
.px{{image-rendering:pixelated}}.ground{{display:flex;align-items:center;gap:12px;padding:15px;border-radius:13px;margin-top:9px;flex-wrap:wrap}}.light{{background:#f5f4f9;color:#4a3bb0;box-shadow:inset 0 0 0 1px #1a182412}}.dark{{background:#0d1117;color:#b9b0ff}}.gap{{flex:1}}.project .ground>img:only-child{{margin:8px 0}}.ground img,.ground svg{{flex:none}}
.colours{{display:grid;grid-template-columns:repeat(6,1fr);gap:14px;margin-top:20px}}.colours i{{display:block;height:66px;border-radius:13px;box-shadow:inset 0 0 0 1px #1a182418;margin-bottom:7px}}.colours span{{display:block;font-size:13px;line-height:1.4}}.stack{{display:grid;gap:18px;margin-top:20px}}
.gh{{border:1px solid #d1d9e0;border-radius:12px;background:#fff;padding:18px;color:#1f2328;font:14px/1.5 system-ui}}.gh.night{{background:#0d1117;color:#f0f6fc;border-color:#3d444d}}.gh div{{display:flex;align-items:center;gap:9px}}.gh div+div{{margin-top:14px}}.gh img{{border-radius:6px}}.gh .twenty{{border-radius:4px}}.gh b{{color:inherit}}.gh .top{{font-size:21px;gap:16px}}
@media(max-width:900px){{.three,.two{{grid-template-columns:1fr}}.colours{{grid-template-columns:repeat(3,1fr)}}}}
</style><main>
{img('org/banner-light.png', 1240, 'Porpoise. Homebrew with a porpoise. A screen, a porpoise and a GameCube look out of the water.')}
<h1>Everybody peeks</h1><p>A porpoise is smaller than a dolphin, and a bit shy. So it looks out of the water, and gcdev looks over its workbench. Cubeaway and the site are the rendered GameCube, the thing they are about.</p>
<h2>One face each</h2><div class="two">
{project('porpoise', 'Porpoise', 'The family, and the framework in Rust. Lives in indigo water.')}
{project('gcdev', 'gcdev', 'A screen on a workbench. Its winking eye is a command prompt.')}
{project('cubeaway', 'Cubeaway', 'The rendered GameCube, without any lettering. App icons have a dark ground. Bigger pictures and the console’s own get mint, where the indigo stands out.')}
{project('gamecube.guide', 'gamecube.guide', 'The same rendered cube, and the two-coloured name of the site.')}
</div>
<h2>On GitHub</h2><p>The avatar has no rounded corners of its own, because GitHub cuts them. The smallest one here is 20 pixels.</p><div class="two">{''.join(f'<div class="gh {m}"><div class="top">{img("org/avatar.png", 100)}<b>PorpoiseGC</b></div><div>{img("org/avatar.png", 32)}<b>PorpoiseGC</b> / framework</div><div>{img("org/avatar.png", 20, "", "twenty")}<b>PorpoiseGC</b> opened an issue</div></div>' for m in ('', 'night'))}</div>
<div class="stack"><figure>{img('org/banner-light.png', 1240)}<figcaption><code>org/banner-light.png</code></figcaption></figure><figure>{img('org/banner-dark.png', 1240)}<figcaption><code>org/banner-dark.png</code></figcaption></figure></div>
<h2>Social previews</h2><p>1280 × 640, one for each repo. The changed copy of Dolphin gets gcdev’s face on a plain ground and says that it is not the official one. It has no porpoise, so that nobody reads it as a rival logo.</p>
<div class="two">{''.join(f'<figure>{img(f"social/{f}.png", 610)}<figcaption><code>{repo}</code></figcaption></figure>' for f, repo in social)}</div>
<h2>On the console</h2><p>The 96 × 32 picture that a loader shows, at real size and enlarged. Under it, the 32 × 32 memory card icon, enlarged. Last, the 640 × 160 picture for Dolphin Depot.</p>
<div class="three">{''.join(f'<article>{img(f"console/{n}-banner.png", 96)}<br>{img(f"console/{n}-banner.png", 384, "", "px")}<br>{img(f"console/{n}-icon.png", 128, "", "px")}</article>' for n in ('porpoise', 'gcdev', 'cubeaway'))}</div><div class="stack">{img('console/cubeaway-hero.png', 640)}</div>
<h2>Colours</h2><div class="colours">{''.join(f'<span><i style="background:{c}"></i><b>{n}</b><br><code>{c}</code><br>{use}</span>' for n, c, use in colours)}</div>
<p>How to use each file is in <a href="README.md">README.md</a>.</p>
</main></html>
'''
(TOP / 'index.html').write_text(html)
