from pathlib import Path
from html.parser import HTMLParser
import json,sys
ROOT=Path(__file__).resolve().parents[2]
PAGES=sorted(p for p in ROOT.rglob("*.html") if "snippets" not in p.parts)
errors=[]
class Audit(HTMLParser):
 def __init__(self):
  super().__init__();self.title=False;self.description=False;self.h1=0;self.links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=="title":self.title=True
  if tag=="meta" and a.get("name","").lower()=="description" and a.get("content","").strip():self.description=True
  if tag=="h1":self.h1+=1
  if tag in ("a","link","script","img"):
   v=a.get("href") or a.get("src")
   if v:self.links.append(v)
for page in PAGES:
 p=Audit();p.feed(page.read_text(encoding="utf-8"));rel=page.relative_to(ROOT).as_posix()
 if not p.title:errors.append(f"{rel}: missing title")
 if not p.description:errors.append(f"{rel}: missing meta description")
 if p.h1!=1:errors.append(f"{rel}: expected one H1, found {p.h1}")
 for link in p.links:
  if link.startswith(("http://","https://","mailto:","tel:","#","data:","javascript:")):continue
  clean=link.split("#",1)[0].split("?",1)[0]
  if not clean:continue
  target=(page.parent/clean).resolve()
  if target.is_dir() or (not target.exists() and target.suffix==""):target=target/"index.html"
  try:target.relative_to(ROOT)
  except ValueError:errors.append(f"{rel}: path escapes project: {link}");continue
  if not target.exists():errors.append(f"{rel}: missing local path: {link}")
try:
 items=json.loads((ROOT/"assets/data/sections.json").read_text(encoding="utf-8"))
 if len(items)!=33:errors.append(f"Expected 33 sections, found {len(items)}")
 for item in items:
  if not (ROOT/item["path"]).is_file():errors.append(f"Missing snippet: {item['path']}")
except Exception as e:errors.append(f"Invalid snippet manifest: {e}")
for path in ["index.html","library/index.html","examples/startup-landing/index.html","docs/index.html","docs/quick-start.html","docs/customization.html","assets/css/launchkit-sections.css","assets/js/library.js","assets/images/social-preview.svg","LICENSE.txt","PRODUCT-FACTS.md","README.md","sitemap.xml","robots.txt"]:
 if not (ROOT/path).exists():errors.append(f"Required file missing: {path}")
if errors:
 print("LAUNCHKIT validation failed:")
 for e in errors:print(" -",e)
 sys.exit(1)
print(f"LAUNCHKIT validation passed: {len(PAGES)} pages, {len(items)} snippets, metadata and local paths checked.")
