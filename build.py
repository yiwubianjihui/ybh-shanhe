"""Build locally with XeLaTeX. Only use trusted TeX sources."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parent
src = root / 'templates/shanhe'
sys.path.insert(0, str(src))
import extras
display = [k for k, info in extras.catalog.items() if info["kind"] == "cjk"]
western = [k for k, info in extras.catalog.items() if info["kind"] == "latin"]
out = root / 'build'
out.mkdir(exist_ok=True)
papers = {'a4': (210, 297), 'a5': (148, 210), 'b5': (182, 257),
          'iso-b5': (176, 250), 'letter': (215.9, 279.4)}
themes = {'jade': '006862', 'cinnabar': 'A33428', 'indigo': '334C88',
          'plum': '823958', 'mono': '000000'}
options = {'theme': list(themes), 'titlefont': ['serif', 'xiaowei', 'mashan'] + display,
           'latin': ['auto'] + western, 'wk': ['tc', 'iansui'],
           'profile': ['auto', 'full', 'portable']}
for k in ['text', 'math', 'heading']:
    options[k] = ['serif', 'sans']
defaults = json.loads((root / 'settings.json').read_text('utf-8-sig'))
cli = argparse.ArgumentParser(description=__doc__)
for key in options:
    cli.add_argument('--'+key, choices=options[key])
for key in ['size', 'leading', 'margin', 'indent']:
    cli.add_argument('--'+key, type=float)
cli.add_argument('--columns', type=int, choices=[1, 2])
cli.add_argument('--paper', help='a4, a5, b5, iso-b5, letter, or WxH in mm')
cli.add_argument('--accent', help='RRGGBB')
cli.add_argument('--collection', action='store_true', help='Build the two-page type collection')
cli.add_argument('--families', nargs='*', choices=list(extras.catalog), default=[])
unknown = set(defaults) - {a.dest for a in cli._actions}
if unknown:
    cli.error('Unknown settings: '+str(unknown))
cli.set_defaults(**defaults)
a = cli.parse_args()
for key, allowed in options.items():
    if getattr(a, key) not in allowed:
        cli.error('Invalid '+key)
if a.paper in papers:
    width, height = papers[a.paper]
elif re.fullmatch(r'\d{2,3}(?:\.\d+)?x\d{2,3}(?:\.\d+)?', a.paper):
    width, height = map(float, a.paper.split('x'))
else:
    cli.error('Invalid paper size')
if not (100 <= width <= 450 and 140 <= height <= 600 and
        16 <= a.margin <= 55 and height-2*a.margin >= 90 and
        a.columns in (1, 2) and width-2*a.margin >= 68*a.columns and
        9 <= a.size <= 18 and a.size*1.25 <= a.leading <= a.size*2.6 and
        0 <= a.indent <= 4):
    cli.error('Check page area, columns, font size, leading and indentation')
color = a.accent or themes[a.theme]
if not re.fullmatch('[0-9A-Fa-f]{6}', color):
    cli.error('Expected six hex digits for accent')
uf = Path(os.getenv('LOCALAPPDATA', '.')) / 'Microsoft/Windows/Fonts'
wf = Path(os.getenv('WINDIR', '.')) / 'Fonts'
ready = os.name == 'nt' and all((uf / name).exists() for name in [
    'InterStatic-Regular.ttf', 'InterStatic-Light.ttf', 'InterStatic-Bold.ttf',
    'InterStatic-Italic.ttf', 'SourceHanSans.ttc', 'SourceHanSansCN-Regular.otf',
    'SourceHanSansCN-Bold.otf']) and all((wf / name).exists() for name in [
    'SourceHanSerifSC-Regular.otf', 'SourceHanSerifSC-Heavy.otf',
    'SourceHanSerifSC-Bold.otf', 'LXGWWenKai-Regular.ttf'])
if a.profile == 'auto':
    a.profile = 'full' if ready else 'portable'
print('Font profile:', a.profile, 'Page (mm):', width, height, flush=True)
config = []
if a.profile == 'full':
    if not ready:
        cli.error('Missing Windows font files. See README or select portable.')
    subprocess.run([sys.executable, 'build.py', '--config-only', '--text', a.text,
                    '--heading', a.heading, '--math', a.math], cwd=src, check=True)
    config.append(r'\usepackage{ybhproof}')
else:
    config += [r'\usepackage{geometry,fancyhdr,amsmath,xeCJK}',
               r'\usepackage[mathrm=sym,mathit=sym]{unicode-math}',
               r'\setmathfont{'+('texgyretermes-math.otf' if a.math == 'serif'
                                    else 'NewCMSansMath-Regular.otf')+'}',
               r'\setoperatorfont\symup',
               r'\setmainfont{TeX Gyre Termes}\setsansfont{TeX Gyre Heros}',
               r'\setCJKmainfont[BoldFont=FandolSong-Bold.otf]{FandolSong-Regular.otf}',
               r'\setCJKsansfont[BoldFont=FandolHei-Bold.otf]{FandolHei-Regular.otf}',
               r'\newcommand\YBHSans{\sffamily}\newcommand\YBHSerif{\rmfamily}',
               r'\let\YBHBody\YBH'+a.text.title(), r'\let\YBHHeading\YBH'+a.heading.title(),
               r'\newcommand\heavy{\YBHSerif\bfseries}']
title = r'\heavy'
selected = set(extras.catalog if a.collection else a.families)
if a.latin != 'auto':
    selected.add(a.latin)
if a.wk == 'iansui':
    selected.add('iansui')
if a.titlefont in display:
    selected.add(a.titlefont)
    title = r'\YBH' + a.titlefont
elif a.titlefont != 'serif':
    name = {'xiaowei': 'ZCOOLXiaoWei-Regular.ttf', 'mashan': 'MaShanZheng-Regular.ttf'}[a.titlefont]
    if not (src / 'fonts' / name).is_file():
        cli.error('Run python templates/shanhe/fetch_fonts.py first')
    config.append(r'\newCJKfontfamily\titleFace[Path=fonts/]{'+name+'}')
    title = r'\titleFace'
config.extend(extras.commands(selected, a.profile == 'full'))
if a.wk == 'iansui':
    config.append(r'\let\YBHTaiwan\YBHWKtw')
elif a.profile == 'full':
    config.append(r'\ifdefined\YBHWKtc\let\YBHTaiwan\YBHWKtc\else\let\YBHTaiwan\kai\fi')
else:
    config.append(r'\let\YBHTaiwan\YBHBody')
if a.latin != 'auto':
    config.append(r'\let\defaultBody\YBHBody\renewcommand\YBHBody{\defaultBody\YBH'+a.latin+'}')
config += [r'\let\bookTitle'+title,
           rf'\geometry{{paperwidth={width}mm,paperheight={height}mm,margin={a.margin}mm,headheight=16pt,headsep=5mm,footskip=10mm}}',
           rf'\definecolor{{accent}}{{HTML}}{{{color}}}',
           rf'\newcommand\bodyStyle{{\YBHBody\fontsize{{{a.size}bp}}{{{a.leading}bp}}\selectfont\setlength{{\parindent}}{{{a.indent}em}}}}',
           r'\def\columnCount{'+str(a.columns)+'}']
(out / 'options.tex').write_text('\n'.join(config)+'\n', 'utf8')
job = 'collection' if a.collection else 'article'
for _ in range(2):
    subprocess.run(['xelatex', '-halt-on-error', '-no-shell-escape', '-interaction=batchmode',
                    '-output-directory=../../build', f'../../{job}.tex'], cwd=src, check=True)
log = (out/f'{job}.log').read_text('utf8', errors='replace')
if any(x in log for x in ['Overfull', 'Missing character:', 'LaTeX Font Warning']):
    sys.exit('Review missing glyphs, fonts or overflow in build log')
print(out/f'{job}.pdf')
