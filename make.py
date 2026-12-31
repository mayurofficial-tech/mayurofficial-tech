from html import escape
F={'M':["█   █","██ ██","█ █ █","█   █","█   █"],'A':[" ███ ","█   █","█████","█   █","█   █"],
'Y':["█   █"," █ █ ","  █  ","  █  ","  █  "],'U':["█   █","█   █","█   █","█   █"," ███ "],
'R':["████ ","█   █","████ ","█  █ ","█   █"]}
art=["  ".join(F[c][i] for c in "MAYUR") for i in range(5)]
info=[("Role","Data Science & Machine Learning"),("Location","Surat, India"),
("Learning","Advanced ML, Statistics, Analytics"),("Languages","Python, SQL"),
("Libraries","Pandas, NumPy, Scikit-Learn, PyTorch"),("BI","Power BI, Data Visualization"),
("Tools","Jupyter, PyCharm, Anaconda"),("Free time","Building AI/ML projects"),
("LinkedIn","in/mayurofficial-tech")]
for name,(bg,fg,key,accent,border) in {"dark":("#0d1117","#c9d1d9","#ffa657","#7ee787","#30363d"),
 "light":("#ffffff","#24292f","#953800","#116329","#d0d7de")}.items():
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 460" width="800" height="460" font-family="Consolas,Menlo,monospace" font-size="16">',
       '<style>text{white-space:pre}.l{opacity:0;animation:f .4s forwards}@keyframes f{to{opacity:1}}</style>',
       f'<rect x="1" y="1" width="798" height="458" rx="12" fill="{bg}" stroke="{border}"/>']
    for i,c in enumerate(("#ff5f56","#ffbd2e","#27c93f")):
        o.append(f'<circle cx="{24+i*20}" cy="22" r="6" fill="{c}"/>')
    # blocks drawn as rects so they look the same in every font
    for r,line in enumerate(art):
        for c,ch in enumerate(line):
            if ch!=" ": o.append(f'<rect x="{202+c*12}" y="{48+r*16}" width="11" height="15" fill="{accent}"/>')
    o.append(f'<text x="40" y="160" fill="{accent}">mayur@github:~$ <tspan fill="{fg}">neofetch</tspan></text>')
    for i,(k,v) in enumerate(info):
        dots="."*(14-len(k))
        o.append(f'<text class="l" style="animation-delay:{.3+i*.25}s" x="40" y="{196+i*27}" xml:space="preserve" fill="{fg}"><tspan fill="{key}">{k}</tspan> {dots} {escape(v)}</text>')
    o.append(f'<text x="40" y="444" fill="{accent}">mayur@github:~$ <tspan>█<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></tspan></text></svg>')
    open(f"{name}.svg","w",encoding="utf-8").write("\n".join(o))
