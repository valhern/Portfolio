# Find darker variants of accent that meet WCAG contrast >= 4.5 against white
from math import isclose

def hex_to_rgb(h):
    h = h.lstrip('#')
    return [int(h[i:i+2],16)/255.0 for i in (0,2,4)]

def rgb_to_hex(rgb):
    return '#' + ''.join(f"{int(max(0,min(1,c))*255):02x}" for c in rgb)

def lum(rgb):
    def channel(c):
        if c <= 0.03928:
            return c/12.92
        return ((c+0.055)/1.055)**2.4
    r,g,b = rgb
    return 0.2126*channel(r)+0.7152*channel(g)+0.0722*channel(b)

def contrast_hex(h1,h2):
    def to_l(h):
        return lum(hex_to_rgb(h))
    l1 = to_l(h1)
    l2 = to_l(h2)
    lighter = max(l1,l2)
    darker = min(l1,l2)
    return (lighter+0.05)/(darker+0.05)

accent = '#c75a14'
white = '#ffffff'

rgb = hex_to_rgb(accent)
print('Original accent', accent, 'contrast on white:', f"{contrast_hex(accent,white):.2f}")
# progressively darken by multiplying rgb by factor until contrast>=4.5
for i in range(1,100):
    factor = 1 - i*0.02
    new_rgb = [c*factor for c in rgb]
    hexc = rgb_to_hex(new_rgb)
    c = contrast_hex(hexc, white)
    if c >= 4.5:
        print('Suggested accent:', hexc, 'contrast:', f"{c:.2f}", 'factor:', factor)
        # also report contrast against brand
        brand = '#0b3d91'
        print('contrast of suggested accent on brand', f"{contrast_hex(hexc, brand):.2f}")
        break
else:
    print('No suggestion found with simple scaling')
