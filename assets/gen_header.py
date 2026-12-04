import sys
out = sys.argv[1] if len(sys.argv) > 1 else 'assets/header.svg'
W, H = 1200, 400
INK="#2b2117"; RED="#9e2b25"; REDD="#7a1f1a"; GREEN="#6b8f4e"; TAN="#cbb98d"; AMBER="#ffb347"; AMBT="#f5e6c8"; TERM="#1c140c"
MONO="'JetBrains Mono', Consolas, 'Courier New', monospace"
SERIF="Spectral, Georgia, 'Times New Roman', serif"
p=[]
a=p.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Bailey Killian: just a book nerd that likes to play with code">')
a('<defs><linearGradient id="paper" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#efe6d0"/><stop offset="1" stop-color="#e9ddc4"/></linearGradient>'
  '<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5a32"/><stop offset="1" stop-color="#5e3b1f"/></linearGradient>'
  '<linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".35" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".18"/></linearGradient>'
  '<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#2b2117" flood-opacity=".25"/></filter></defs>')
a(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="url(#paper)" stroke="{TAN}" stroke-width="2"/>')
# faint ruled lines like a notebook
for y in range(70, H-20, 34):
    a(f'<line x1="40" y1="{y}" x2="{W-40}" y2="{y}" stroke="#d8c9a6" stroke-width="1" opacity=".45"/>')
a(f'<line x1="44" y1="24" x2="44" y2="{H-24}" stroke="{RED}" stroke-width="1.5" opacity=".35"/>')
# left text
a(f'<text x="72" y="92" font-family="{MONO}" font-size="14" letter-spacing="3" fill="#9a6b3f">THE STACKS · INCOMPLETEBIPED</text>')
a(f'<text x="70" y="168" font-family="{SERIF}" font-size="68" font-weight="600" fill="{INK}">Bailey Killian</text>')
a(f'<text x="72" y="212" font-family="{SERIF}" font-style="italic" font-size="24" fill="#5a4a34">Just a book nerd that likes to play with code.</text>')
# terminal
tx, ty, tw, th = 72, 252, 600, 96
a(f'<g filter="url(#sh)"><rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="10" fill="{TERM}"/></g>')
for i,c in enumerate(["#9e2b25","#ffb347","#6b8f4e"]):
    a(f'<circle cx="{tx+20+i*18}" cy="{ty+18}" r="5" fill="{c}"/>')
a(f'<text x="{tx+tw-16}" y="{ty+22}" text-anchor="end" font-family="{MONO}" font-size="12" fill="#b09b74">~/the-stacks</text>')
lines=["$ now: migrating WordPress sites to Astro",
       "$ now: building plugins for Orca",
       "$ now: annotating the web with Redline",
       "$ now: re-reading a favorite by the fire"]
CW=10.8; FS=18; lx=tx+22; ly=ty+66
n=len(lines); T=n*4
for i,s in enumerate(lines):
    w=round(len(s)*CW,1)
    s0=i/n; s1=s0+0.40/n; s2=s0+0.90/n; s3=(i+1)/n
    kt=[0,s0,s1,s2,s3,1]; vals=[0,0,w,w,0,0]
    # dedupe leading/trailing keyTimes
    pts=[]
    for k,v in zip(kt,vals):
        if pts and abs(pts[-1][0]-k)<1e-9: pts[-1]=(k,v)
        else: pts.append((k,v))
    if pts[-1][0]!=1: pts.append((1,0))
    KT=";".join(f"{k:.4f}" for k,_ in pts); V=";".join(str(v) for _,v in pts)
    VX=";".join(str(round(lx+v,1)) for _,v in pts)
    op=";".join("1" if (s0-1e-9<=k<s3-1e-9) else "0" for k,_ in pts)
    a(f'<clipPath id="c{i}"><rect x="{lx}" y="{ly-20}" width="0" height="28"><animate attributeName="width" dur="{T}s" repeatCount="indefinite" keyTimes="{KT}" values="{V}"/></rect></clipPath>')
    a(f'<text clip-path="url(#c{i})" x="{lx}" y="{ly}" font-family="{MONO}" font-size="{FS}" fill="{AMBT}" textLength="{w}" lengthAdjust="spacingAndGlyphs"><tspan fill="{AMBER}">$</tspan>{s[1:]}</text>')
    a(f'<rect x="{lx}" y="{ly-16}" width="10" height="20" fill="{AMBER}" opacity="0">'
      f'<animate attributeName="x" dur="{T}s" repeatCount="indefinite" keyTimes="{KT}" values="{VX}"/>'
      f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{KT}" values="{op}"/></rect>')
# bookshelf on right
sx0, base = 742, 336
a(f'<rect x="{sx0-18}" y="{base}" width="{W-sx0-24}" height="16" rx="3" fill="url(#wood)" filter="url(#sh)"/>')
a(f'<rect x="{sx0-8}" y="{base+16}" width="14" height="22" fill="#5e3b1f"/><rect x="{W-62}" y="{base+16}" width="14" height="22" fill="#5e3b1f"/>')
books=[("Redline","#0E3A75","#FFFFFF",52,236),("LocalDock",INK,AMBER,44,210),("Beamer",GREEN,AMBT,40,190),("Simple Todo","#c98a3b",INK,46,224),
       ("Writer","#3d3021",AMBT,36,176),("Stream Deck",REDD,AMBT,42,214),("c2switcher","#8a7359","#fbf6ea",38,198),("gitshift",GREEN,"#fbf6ea",44,226)]
x=sx0
for idx,(name,col,tc,bw,bh) in enumerate(books):
    y=base-bh
    tilt = idx==len(books)-1
    g_open = f'<g transform="rotate(-9 {x+bw} {base})">' if tilt else '<g>'
    if tilt: x+=22
    a(g_open)
    anim = ''
    if name=="Redline":
        anim=f'<animateTransform attributeName="transform" type="translate" dur="6s" repeatCount="indefinite" keyTimes="0;0.45;0.55;0.8;1" values="0 0;0 0;0 -14;0 -14;0 0"/>'
    a(f'<g>{anim}<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="3" fill="{col}"/><rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="3" fill="url(#sheen)"/>'
      f'<rect x="{x+4}" y="{y+14}" width="{bw-8}" height="3" fill="{tc}" opacity=".55"/><rect x="{x+4}" y="{y+bh-17}" width="{bw-8}" height="3" fill="{tc}" opacity=".55"/>')
    cx=x+bw/2; cy=y+bh/2
    tl=min(bh-56, len(name)*11.5)
    a(f'<text x="{cx}" y="{cy}" transform="rotate(-90 {cx} {cy})" text-anchor="middle" dominant-baseline="central" font-family="{MONO}" font-size="16" font-weight="700" fill="{tc}" textLength="{tl}" lengthAdjust="spacingAndGlyphs">{name}</text></g>')
    a('</g>')
    x+=bw+6
# small reading lamp glow / bookmark
a(f'<path d="M{W-70} 40 h22 v40 l-11 -9 l-11 9z" fill="{RED}" opacity=".85"/>')
a('</svg>')
open(out,"w",encoding="utf-8").write("\n".join(p))
print("x end", x)
