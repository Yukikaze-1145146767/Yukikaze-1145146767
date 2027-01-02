"""Refresh public-repository language card, separating authored HTML <style> bodies."""
from pathlib import Path
from collections import Counter
from datetime import date
from html.parser import HTMLParser
from xml.sax.saxutils import escape
import base64, json, subprocess

OWNER = "Yukikaze-1145146767"
ROOT = Path(__file__).resolve().parents[1]
COLORS = {"Lean":"#6b46c1","C++":"#f34b7d","Python":"#3572a5","QML":"#44a51c","HTML":"#e34c26","JavaScript":"#f1e05a","CSS":"#563d7c","Shell":"#89e051","C":"#555555","PowerShell":"#012456","CMake":"#da3434"}

def api(path):
    return json.loads(subprocess.check_output(["gh","api",path]))

class StyleBodies(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.active=False
        self.parts=[]
    def handle_starttag(self,tag,attrs):
        if tag=="style":
            kind=dict(attrs).get("type","text/css")
            self.active=kind.lower()=="text/css" if kind else True
    def handle_endtag(self,tag):
        if tag=="style": self.active=False
    def handle_data(self,data):
        if self.active: self.parts.append(data)

def main():
    repos=api("users/"+OWNER+"/repos?per_page=100")
    if len(repos)==100:
        raise RuntimeError("Pagination required before publishing a complete total.")
    repos=[x for x in repos if not x["fork"] and not x["private"]]
    byrepo={r["name"]:api("repos/"+OWNER+"/"+r["name"]+"/languages") for r in repos}
    totals=Counter()
    for lang in byrepo.values(): totals.update(lang)
    before=sum(totals.values())
    viewer=next(r for r in repos if r["name"]=="web-3d-viewer")
    prefix="repos/"+OWNER+"/web-3d-viewer"
    tree=api(prefix+"/git/trees/"+viewer["default_branch"]+"?recursive=1")
    if tree["truncated"]: raise RuntimeError("Truncated viewer tree")
    source=next(x for x in tree["tree"] if x["path"]=="src/viewer.html" and x["type"]=="blob")
    # The source is exactly the HTML count from GitHub; the generated bundled index is excluded.
    if source["size"]!=byrepo["web-3d-viewer"].get("HTML"):
        raise RuntimeError("HTML accounting changed; verify Linguist source eligibility before refreshing.")
    blob=api(prefix+"/git/blobs/"+source["sha"])
    raw=base64.b64decode(blob["content"])
    if len(raw)!=source["size"]: raise RuntimeError("Source size mismatch")
    parser=StyleBodies()
    parser.feed(raw.decode("utf-8"))
    css=sum(len(x.encode("utf-8")) for x in parser.parts)
    if not 0<=css<=len(raw): raise RuntimeError("Invalid CSS byte count")
    totals["HTML"]-=css
    totals["CSS"]+=css
    assert sum(totals.values())==before
    now=date.today().isoformat()
    assets=ROOT/"assets"
    assets.mkdir(exist_ok=True)
    sorted_lang=sorted(totals.items(),key=lambda item:(-item[1],item[0]))
    data={"snapshot":now,"scope":"public non-fork repositories, GitHub Linguist bytes; only verified web-3d-viewer style block bodies reclassified, no excluded Lean repositories; other embedded languages unchanged","repos":byrepo,"reclassification":{"repo":"web-3d-viewer","path":source["path"],"blob_sha":source["sha"],"html_before":source["size"],"css_bytes":css,"html_after":source["size"]-css},"total_bytes":before,"languages":{name:{"bytes":n,"percent":round(100*n/before,4)} for name,n in sorted_lang}}
    (assets/"languages.json").write_text(json.dumps(data,indent=2,ensure_ascii=True)+"\n",encoding="utf-8")
    width=465;height=175;bar_x=19;bar_w=427;y=57;bar_h=9
    nodes=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Public repository language breakdown, CSS separately counted">','<rect width="464" height="174" x=".5" y=".5" rx="7" fill="#1b1b1b" stroke="#2c2c2c"/>','<g font-family="Segoe UI,Verdana,sans-serif"><text x="19" y="26" font-size="15" font-weight="600" fill="#e07b39">Language breakdown</text>',f'<text x="19" y="42" font-size="10" fill="#a3a3a3">Public originals \u00b7 CSS split \u00b7 {now}</text>']
    offset=bar_x
    for name,n in sorted_lang:
        w=bar_w*n/before
        nodes.append(f'<rect x="{offset:.3f}" y="{y}" width="{w:.3f}" height="{bar_h}" fill="{COLORS.get(name,"#8b949e")}"/>')
        offset+=w
    for i,(name,n) in enumerate(sorted_lang):
        col=i%3; row=i//3; x=19+col*144; yy=84+row*21
        nodes.append(f'<circle cx="{x+4}" cy="{yy-4}" r="3.5" fill="{COLORS.get(name,"#8b949e")}"/><text x="{x+13}" y="{yy}" font-size="11" fill="#d6d6d6">{escape(name)} {n/before*100:.1f}%</text>')
    nodes.append('</g></svg>')
    (assets/"languages.svg").write_text("\n".join(nodes)+"\n",encoding="utf-8")
    print(json.dumps({"inline_css_bytes":css,"total":before,"languages":data["languages"]},ensure_ascii=True))

if __name__=="__main__":
    main()
