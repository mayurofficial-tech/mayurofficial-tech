from html import escape
info=[("Role","AI / ML Data Scientist"),("Location","Surat, Gujarat, India"),
("Education","BCA, VNSGU (2022-2025)"),("Languages","Python, SQL"),
("ML / DL","Scikit-learn, XGBoost, TensorFlow, Keras"),("Data","Pandas, NumPy, Statistics, EDA"),
("BI","Power BI, DAX, Excel, BigQuery"),("Deploy","Streamlit, Joblib, Git, Jupyter"),
("Open to","Entry-level roles & internships")]
for name,(bg,fg,key,accent,border) in {"dark":("#0d1117","#c9d1d9","#ffa657","#7ee787","#30363d"),
 "light":("#ffffff","#24292f","#953800","#116329","#d0d7de")}.items():
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 500" width="1000" height="500" font-family="Consolas,Menlo,monospace" font-size="14">',
       '<style>text{white-space:pre}.l{opacity:0;animation:f .4s forwards}@keyframes f{to{opacity:1}}</style>',
       f'<rect x="1" y="1" width="998" height="498" rx="12" fill="{bg}" stroke="{border}"/>']
    for i,c in enumerate(("#ff5f56","#ffbd2e","#27c93f")):
        o.append(f'<circle cx="{24+i*20}" cy="22" r="6" fill="{c}"/>')
    rows=open(f"ascii_{name}.txt").read().split("\n")
    step=420/len(rows)
    for r,line in enumerate(rows):
        pts=[(c,ch) for c,ch in enumerate(line) if ch!=" "]
        if pts:
            xs=" ".join(f"{24+c*5.9:.1f}" for c,_ in pts)
            o.append(f'<text x="{xs}" y="{52+r*step:.1f}" font-size="{step*1.2:.1f}" font-weight="bold" fill="{fg}">{escape("".join(ch for _,ch in pts))}</text>')
    o.append(f'<text x="470" y="100" fill="{accent}">mayur@github:~$ <tspan fill="{fg}">neofetch</tspan></text>')
    for i,(k,v) in enumerate(info):
        dots="."*(11-len(k))
        o.append(f'<text class="l" style="animation-delay:{.3+i*.25}s" x="470" y="{140+i*30}" xml:space="preserve" fill="{fg}"><tspan fill="{key}">{k}</tspan> {dots} {escape(v)}</text>')
    o.append(f'<text x="470" y="430" fill="{accent}">mayur@github:~$ <tspan>█<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></tspan></text></svg>')
    open(f"{name}.svg","w",encoding="utf-8").write("\n".join(o))
