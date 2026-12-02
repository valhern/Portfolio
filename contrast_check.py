# WCAG contrast checker
# computes contrast ratios between two hex colors

def hex_to_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2],16)/255.0 for i in (0,2,4))

def lum(rgb):
    def channel(c):
        if c <= 0.03928:
            return c/12.92
        return ((c+0.055)/1.055)**2.4
    r,g,b = rgb
    return 0.2126*channel(r)+0.7152*channel(g)+0.0722*channel(b)

def contrast(h1,h2):
    l1 = lum(hex_to_rgb(h1))
    l2 = lum(hex_to_rgb(h2))
    lighter = max(l1,l2)
    darker = min(l1,l2)
    return (lighter+0.05)/(darker+0.05)

pairs = [
    ('brand','#0b3d91'),
    ('secondary','#0f1724'),
    ('accent','#c75a14'),
    ('bg','#f6f7f9'),
    ('text','#16263a'),
    ('white','#ffffff')
]

checks = [
    ('brand','white'),
    ('brand','bg'),
    ('secondary','white'),
    ('secondary','bg'),
    ('accent','white'),
    ('accent','brand'),
    ('text','bg')
]

values = {name:hex for (name,hex) in pairs}

print('WCAG contrast report')
print('Thresholds: normal text >= 4.5, large text >= 3.0')
print()
for a,b in checks:
    r = contrast(values[a], values[b])
    print(f"{a} ({values[a]}) on {b} ({values[b]}): {r:.2f}")
    if r < 4.5:
        print('  -> FAIL for normal text (4.5)')
    elif r < 7:
        print('  -> PASS for normal text, consider stronger for AAA (7.0)')
    else:
        print('  -> PASS (AAA)')

# If any failures, suggest alternate accent darker/lighter adjustments


