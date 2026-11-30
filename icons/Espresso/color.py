#!/usr/bin/env python3
# full color places mimetypes and app tiles from espresso tokens with lucide glyphs on top
# usage: color.py <lucide-static/icons dir>
import json
import math
import pathlib
import re
import sys

here = pathlib.Path(__file__).resolve().parent
tokens = json.loads((here / '../../themes/Espresso/tokens/tokens.json').read_text())['colors']['lightMode']


def hexof(v):
    L, C, H = (float(x) for x in v[6:-1].split()[:3])
    h = math.radians(H)
    a, b = C * math.cos(h), C * math.sin(h)
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.291485548 * b) ** 3
    rgb = (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
           -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
           -0.0041960863 * l - 0.7034186147 * m + 1.707614701 * s)
    enc = (12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055 for x in rgb)
    return '#' + ''.join('%02x' % round(255 * min(1, max(0, x))) for x in enc)


def c(family, step):
    return hexof(tokens[family][str(step)])


src = pathlib.Path(sys.argv[1])


def glyph(lu, cx, cy, scale, color):
    inner = re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', (src / f'{lu}.svg').read_text(), flags=re.S)
    inner = re.sub(r'<!--.*?-->', '', inner, flags=re.S)
    return (f'<g transform="translate({cx - 12 * scale:g} {cy - 12 * scale:g}) scale({scale:g})" fill="none" '
            f'stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{inner}</g>')


def svg(body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">{body}</svg>\n'


def folder(lu=None):
    body = (f'<path d="M6 13a5 5 0 0 1 5-5h12.5a4 4 0 0 1 3 1.4l3 3.6H53a5 5 0 0 1 5 5v31H6z" fill="{c("blue", 700)}"/>'
            f'<rect x="6" y="19" width="52" height="37" rx="5" fill="{c("blue", 500)}"/>'
            f'<path d="M11 19.75h42" stroke="#fff" stroke-opacity="0.25" stroke-width="1.5" stroke-linecap="round"/>')
    if lu:
        body += glyph(lu, 32, 38, 0.92, '#fff')
    return svg(body)


def page(lu, color):
    return svg(f'<path d="M14 4h26l12 12v41a3 3 0 0 1-3 3H14a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3z" fill="#fff" stroke="{c("gray", 300)}" stroke-width="1.5"/>'
               f'<path d="M40 4v9a3 3 0 0 0 3 3h9" fill="{c("gray", 100)}" stroke="{c("gray", 300)}" stroke-width="1.5" stroke-linejoin="round"/>'
               + glyph(lu, 31.5, 37, 1.3, color))


def tile(lu, fill):
    return svg(f'<rect x="4" y="4" width="56" height="56" rx="14" fill="{fill}"/>'
               f'<rect x="4.75" y="4.75" width="54.5" height="54.5" rx="13.25" fill="none" stroke="#fff" stroke-opacity="0.12" stroke-width="1.5"/>'
               + glyph(lu, 32, 32, 1.4, '#fff'))


def drive(led, stacked=False):
    def slab(y):
        return (f'<rect x="6" y="{y}" width="52" height="24" rx="7" fill="{c("gray", 300)}"/>'
                f'<rect x="6.75" y="{y + 0.75}" width="50.5" height="22.5" rx="6.25" fill="none" stroke="{c("gray", 400)}" stroke-width="1.5"/>'
                f'<path d="M15 {y + 12}h20" stroke="{c("gray", 500)}" stroke-width="3" stroke-linecap="round"/>'
                f'<circle cx="47" cy="{y + 12}" r="3" fill="{led}"/>')
    return svg(slab(8) + slab(34) if stacked else slab(20))


def disc():
    return svg(f'<circle cx="32" cy="32" r="25" fill="{c("gray", 200)}" stroke="{c("gray", 400)}" stroke-width="1.5"/>'
               f'<path d="M32 14a18 18 0 0 1 18 18" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
               f'<circle cx="32" cy="32" r="8" fill="{c("gray", 400)}"/><circle cx="32" cy="32" r="3.5" fill="{c("gray", 600)}"/>')


def laptop():
    return svg(f'<rect x="10" y="12" width="44" height="31" rx="4" fill="{c("gray", 800)}"/>'
               f'<rect x="13" y="15" width="38" height="25" rx="2" fill="{c("blue", 500)}"/>'
               f'<path d="M4 47h56l-3 5a3 3 0 0 1-2.6 1.5H9.6A3 3 0 0 1 7 52z" fill="{c("gray", 300)}"/>'
               f'<path d="M27 47h10" stroke="{c("gray", 500)}" stroke-width="2" stroke-linecap="round"/>')


def trash(full):
    body = (f'<rect x="12" y="13" width="40" height="6" rx="3" fill="{c("gray", 500)}"/>'
            f'<path d="M26 13v-3a3 3 0 0 1 3-3h6a3 3 0 0 1 3 3v3" fill="none" stroke="{c("gray", 500)}" stroke-width="3"/>'
            f'<path d="M15 22h34l-3 32a4 4 0 0 1-4 4H22a4 4 0 0 1-4-4z" fill="{c("gray", 300)}"/>'
            f'<path d="M26 29v21M32 29v21M38 29v21" stroke="{c("gray", 500)}" stroke-width="2.5" stroke-linecap="round"/>')
    if full:
        body += f'<path d="M20 22l6-7 7 5 5-6 7 8z" fill="#fff" stroke="{c("gray", 400)}" stroke-width="1.5" stroke-linejoin="round"/>'
    return svg(body)


PLACES = {
    'folder': None, 'folder-open': None, 'inode-directory': None,
    'folder-documents': 'file-text', 'folder-download': 'arrow-down-to-line', 'folder-music': 'music',
    'folder-pictures': 'image', 'folder-videos': 'clapperboard', 'folder-templates': 'layout-template',
    'folder-publicshare': 'users', 'folder-remote': 'globe', 'user-desktop': 'monitor',
    'user-home': 'house', 'go-home': 'house', 'document-open-recent': 'clock', 'network-workgroup': 'network',
}
DEVICES = {
    'drive-harddisk': c('green', 500), 'drive-harddisk-system': c('green', 500),
    'drive-harddisk-usb': c('blue', 500), 'drive-removable-media': c('blue', 500),
    'drive-removable-media-usb': c('blue', 500), 'media-removable': c('blue', 500),
}
MIMES = {
    'text-x-generic': ('file-text', c('gray', 600)), 'unknown': ('file', c('gray', 500)),
    'text-x-script': ('code', c('teal', 600)), 'text-html': ('globe', c('blue', 600)),
    'application-x-executable': ('cog', c('gray', 600)), 'image-x-generic': ('image', c('violet', 600)),
    'audio-x-generic': ('music', c('orange', 600)), 'video-x-generic': ('clapperboard', c('red', 600)),
    'package-x-generic': ('package', c('amber', 600)), 'application-pdf': ('file-text', c('red', 600)),
    'x-office-document': ('file-text', c('blue', 600)), 'x-office-spreadsheet': ('sheet', c('green', 600)),
    'x-office-presentation': ('presentation', c('orange', 600)), 'font-x-generic': ('type', c('gray', 700)),
}
APPS = {
    'org.obwl.Settings': ('settings', c('gray', 800)), 'preferences-system': ('settings', c('gray', 800)),
    'utilities-terminal': ('square-terminal', c('gray', 900)), 'system-file-manager': ('folder', c('blue', 500)),
    'accessories-text-editor': ('notebook-pen', c('amber', 500)), 'accessories-calculator': ('calculator', c('orange', 500)),
}

for d in ('places', 'mimetypes', 'apps'):
    (here / 'scalable' / d).mkdir(parents=True, exist_ok=True)
for name, lu in PLACES.items():
    (here / 'scalable/places' / f'{name}.svg').write_text(folder(lu))
for d in ('devices',):
    (here / 'scalable' / d).mkdir(parents=True, exist_ok=True)
for name, led in DEVICES.items():
    (here / 'scalable/devices' / f'{name}.svg').write_text(drive(led))
(here / 'scalable/devices/network-server.svg').write_text(drive(c('green', 500), stacked=True))
for name in ('drive-optical', 'media-optical'):
    (here / 'scalable/devices' / f'{name}.svg').write_text(disc())
(here / 'scalable/devices/computer.svg').write_text(laptop())
for full in (False, True):
    (here / 'scalable/places' / f'user-trash{"-full" if full else ""}.svg').write_text(trash(full))
for name, (lu, color) in MIMES.items():
    (here / 'scalable/mimetypes' / f'{name}.svg').write_text(page(lu, color))
for name, (lu, fill) in APPS.items():
    (here / 'scalable/apps' / f'{name}.svg').write_text(tile(lu, fill))
print(f'{len(PLACES) + 2 + len(DEVICES) + 4 + len(MIMES) + len(APPS)} color icons')
