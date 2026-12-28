#!/usr/bin/env python3
# Copyright (c) 2026, /]quarion, with Reserved Font Name "Alterity Mono".
# Font software: SIL Open Font License 1.1 (https://openfontlicense.org/).
"""Generate the README specimen from Alterity Mono and Noto fonts, no web screenshot required."""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

parser=argparse.ArgumentParser()
parser.add_argument('--font',type=Path,required=True)
parser.add_argument('--output',type=Path,default=Path('specimens/AlterityMono-v1.0.png'))
parser.add_argument('--noto-dir',type=Path,default=Path('/usr/share/fonts/truetype/noto'))
args=parser.parse_args()
W,H=1440,1440
im=Image.new('RGB',(W,H),'#101316')
d=ImageDraw.Draw(im)
bg='#101316'; panel='#171c20'; tile='#101519'; border='#353b40'; muted='#9ea5ad'; ink='#e1e5e9'; accent='#cf596f'; faint='#747c84'
def _find_font(candidates, fc_pattern=None):
    for p in candidates:
        if p.is_file():
            return str(p)
    if fc_pattern:
        import shutil, subprocess
        if shutil.which('fc-match'):
            try:
                out = subprocess.check_output(['fc-match', '-f', '%{file}', fc_pattern], text=True).strip()
                if out and Path(out).is_file():
                    return out
            except Exception:
                pass
    return None

def _load_fallback(names, fc_pattern, n):
    roots = [
        args.noto_dir,
        Path('/usr/share/fonts/noto'),
        Path('/usr/share/fonts/truetype/noto'),
        Path('C:/Windows/Fonts'),
        Path('/System/Library/Fonts'),
        Path('/System/Library/Fonts/Supplemental'),
    ]
    candidates = [r / name for r in roots for name in names]
    path = _find_font(candidates, fc_pattern)
    if path:
        return ImageFont.truetype(path, n)
    try:
        return ImageFont.load_default(size=n)
    except TypeError:
        return ImageFont.load_default()

def af(n):return ImageFont.truetype(str(args.font),n)
def noto(n,bold=False):
    names = (
        ('NotoSans-Bold.ttf', 'DejaVuSans-Bold.ttf', 'segoeuib.ttf', 'arialbd.ttf', 'Arial Bold.ttf')
        if bold
        else ('NotoSans-Regular.ttf', 'DejaVuSans.ttf', 'segoeui.ttf', 'arial.ttf', 'Arial.ttf')
    )
    pat = 'sans-serif:bold' if bold else 'sans-serif'
    return _load_fallback(names, pat, n)
def mono(n):
    return _load_fallback(
        ('NotoSansMono-Regular.ttf', 'DejaVuSansMono.ttf', 'consola.ttf', 'Menlo.ttc', 'Courier New.ttf'),
        'monospace',
        n,
    )
def txt(x,y,s,f,col=ink,anchor='lt'):
    d.text((x,y),s,font=f,fill=col,anchor=anchor)
def panelbox(x0,y0,x1,y1):
    d.rounded_rectangle((x0,y0,x1,y1),radius=3,fill=panel,outline=border,width=1)
def line(x0,y,x1):d.line((x0,y,x1,y),fill=border,width=1)
def tracked(s,f,tracking):
    return sum(f.getlength(c) for c in s)+max(0,len(s)-1)*tracking
def write_track(x,y,s,f,tracking,col=ink,center=False):
    if center:x-=tracked(s,f,tracking)/2
    for c in s:
        d.text((round(x),y),c,font=f,fill=col,anchor='ls')
        x+=f.getlength(c)+tracking

# Header: compact tester-style title and useful release information.
m=22;right=W-m
write_track(m,66,'ALTERITY MONO',af(52),4.7)
txt(right,39,'v1.0',mono(20),muted,'rt')
txt(m,87,'1000 UPM  ·  800-unit fixed advance  ·  95/95 printable ASCII (U+0020–U+007E)  ·  Unhinted',noto(22),muted)
line(m,132,right)

# Main specimen, like the interactive specimen pane but without simulated controls.
panelbox(m,152,right,532)
txt(m+20,168,'Specimen',noto(21),muted)
txt(right-20,168,'Pangram',mono(18),muted,'rt')
line(m,205,right)
pf=af(84)
for y,s in zip([301,402,502],['THE QUICK BROWN','FOX JUMPS OVER','THE LAZY DOG']):
    write_track(W/2,y,s,pf,84*.12,center=True)

# Side-by-side typographic comparison. Both comparison fonts are explicit.
mid=W//2;gap=14
panelbox(m,550,mid-gap//2,738)
panelbox(mid+gap//2,550,right,738)
for x,name,f in [(m+20,'Alterity Mono',af(34)),(mid+gap//2+20,'Noto Sans Mono',mono(34))]:
    txt(x,570,name,noto(20),muted)
    for y,s in zip([631,674,717],['THE QUICK BROWN FOX','JUMPS OVER THE LAZY','DOG']):
        write_track(x,y,s,f,34*.035)

# Full 95-character ASCII sheet (including the explicit space slot).
panelbox(m,756,right,1375)
txt(m+20,775,'Printable ASCII Sheet (U+0020–U+007E)',noto(24,True))
txt(right-20,778,'95 / 95',mono(20),muted,'rt')
cols=16
inner_l=m+20;inner_r=right-20
spacing=8
cell_w=(inner_r-inner_l-(cols-1)*spacing)/cols
cell_h=82
row_gap=8
top=826
glyphfont=af(40);charlabel=mono(17)
for i,cp in enumerate(range(32,127)):
    c=chr(cp)
    x=round(inner_l+(i%cols)*(cell_w+spacing));y=top+(i//cols)*(cell_h+row_gap)
    x2=round(inner_l+(i%cols)*(cell_w+spacing)+cell_w)
    d.rounded_rectangle((x,y,x2,y+cell_h),radius=3,fill=tile,outline=border,width=1)
    cx=(x+x2)/2
    if cp!=32:
        write_track(cx,y+41,c,glyphfont,0,center=True)
        txt(cx,y+58,c,charlabel,muted,'mt')
    else:
        txt(cx,y+58,'SP',charlabel,muted,'mt')

line(m,1394,right)
txt(m,1410,'Copyright (c) 2026 /]quarion  ·  Reserved Font Name “Alterity Mono”  ·  SIL Open Font License 1.1',noto(17),muted)
args.output.parent.mkdir(parents=True,exist_ok=True)
im.save(args.output)
print(args.output.resolve())
