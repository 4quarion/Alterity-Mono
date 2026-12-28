#!/usr/bin/env python3
# Copyright (c) 2026, /]quarion, with Reserved Font Name "Alterity Mono".
# Font software: SIL Open Font License 1.1; see ../OFL.txt.
"""Build Alterity Mono from its editable, integer-grid outline source."""
import argparse
import datetime
import json
import os
from pathlib import Path
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'sources/glyph-outlines.json'

def build(destination: Path):
    data = json.loads(SOURCE.read_text(encoding='utf-8'))
    metrics = data['font_metrics']
    scale = data['design_cell']['scale']
    baseline = data['design_cell']['baseline']
    family = data['family']
    style = data['style']
    version = data['version']
    ps = family.replace(' ', '') + '-' + style
    glyphs = {}
    for name in data['glyph_order']:
        pen = TTGlyphPen(None)
        for contour in data['contours'][name]:
            pts = [(round(x * scale), round((baseline-y) * scale)) for x,y in contour]
            pen.moveTo(pts[0])
            for pt in pts[1:]:
                pen.lineTo(pt)
            pen.closePath()
        glyphs[name] = pen.glyph()
    fb = FontBuilder(metrics['units_per_em'], isTTF=True)
    fb.setupGlyphOrder(data['glyph_order'])
    fb.setupCharacterMap({int(k):v for k,v in data['cmap'].items()})
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics({k:tuple(v) for k,v in data['metrics'].items()})
    fb.setupHorizontalHeader(ascent=metrics['ascent'], descent=metrics['descent'], lineGap=metrics['line_gap'])
    license_text = (ROOT/'OFL.txt').read_text(encoding='utf-8')
    fb.setupNameTable({
        'copyright':data['copyright'],
        'familyName':family,
        'styleName':style,
        'uniqueFontIdentifier':f'{ps}-{version}',
        'fullName':family+' '+style,
        'version':f'Version {float(version):.3f}',
        'psName':ps,
        'designer':'/]quarion',
        'description':'Original angular, segmented, uppercase monospaced display typeface.',
        'licenseDescription':license_text.strip(),
        'licenseInfoURL':data['license_url'],
        'typographicFamily':family,
        'typographicSubfamily':style,
    })
    fb.setupOS2(version=3, sTypoAscender=metrics['ascent'], sTypoDescender=metrics['descent'],
        sTypoLineGap=metrics['line_gap'], usWinAscent=metrics['ascent'], usWinDescent=-metrics['descent'],
        usWeightClass=400, usWidthClass=5, fsSelection=64, fsType=0,
        sFamilyClass=0, sxHeight=0, sCapHeight=metrics['cap_height'], usBreakChar=32)
    fb.setupPost(isFixedPitch=1)
    fb.setupMaxp()
    # Deterministic timestamps, honoring SOURCE_DATE_EPOCH for release automation.
    epoch = int(os.environ.get('SOURCE_DATE_EPOCH','1798416000'))
    fb.font['head'].created = metrics['created']
    fb.font['head'].modified = epoch+2082844800
    fb.font['head'].fontRevision = float(version)
    fb.font.recalcTimestamp = False
    destination.mkdir(parents=True, exist_ok=True)
    ttf = destination/(ps+'.ttf')
    fb.save(ttf)
    woff = destination/(ps+'.woff')
    fb.font.flavor = 'woff'
    fb.save(woff)
    # Verify compiled data against editable source, including the winding and point order.
    for file in [ttf,woff]:
        f=TTFont(file)
        assert f.getBestCmap()=={int(k):v for k,v in data['cmap'].items()}
        assert f.getGlyphOrder()==data['glyph_order']
        assert f['hmtx'].metrics=={k:tuple(v) for k,v in data['metrics'].items()}
        assert f['OS/2'].fsType==0
        for name in data['glyph_order']:
            glyph=f['glyf'][name]
            c,e,_=glyph.getCoordinates(f['glyf'])
            polys=[];start=0
            for end in e:
                polys.append([(x/scale,baseline-y/scale) for x,y in c[start:end+1]])
                start=end+1
            assert polys==[[tuple(pt) for pt in contour] for contour in data['contours'][name]],name
        print(f'Validated {file.name}: {len(f.getGlyphOrder())} glyphs, {len(f.getBestCmap())} mapped characters.')
    return ttf,woff

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=ROOT/'fonts')
    build(parser.parse_args().output)
