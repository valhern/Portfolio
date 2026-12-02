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
    l1=lum(hex_to_rgb(h1)); l2=lum(hex_to_rgb(h2))
    return (max(l1,l2)+0.05)/(min(l1,l2)+0.05)

red = '#c1121f'
brand = '#0b3d91'
white = '#ffffff'
bg = '#f6f7f9'

print('contrast red on white:', f"{contrast(red,white):.2f}")
print('contrast red on brand:', f"{contrast(red,brand):.2f}")
print('contrast red on bg:', f"{contrast(red,bg):.2f}")
