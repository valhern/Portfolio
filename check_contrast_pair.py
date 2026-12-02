def h2rgb(h):
    h=h.lstrip('#')
    return tuple(int(h[i:i+2],16)/255.0 for i in (0,2,4))

def lum(rgb):
    def c(v):
        if v<=0.03928:
            return v/12.92
        return ((v+0.055)/1.055)**2.4
    r,g,b=rgb
    return 0.2126*c(r)+0.7152*c(g)+0.0722*c(b)

def contrast(h1,h2):
    l1=lum(h2rgb(h1)); l2=lum(h2rgb(h2))
    return (max(l1,l2)+0.05)/(min(l1,l2)+0.05)

print('contrast #bf5613 on brand #0b3d91:', f"{contrast('#bf5613','#0b3d91'):.2f}")
