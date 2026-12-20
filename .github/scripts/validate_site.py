from pathlib import Path
from html.parser import HTMLParser
import sys
ROOT=Path(__file__).resolve().parents[2]
PAGES=sorted(ROOT.rglob("*.html"))
errors=[]
class Audit(HTMLParser):
 def __init__(self):
  super().__init__(); self.title=False; self.description=False; self.h1=0; self.links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=="title": self.title=True
  if tag=="meta" and a.get("name","").lower()=="description" and a.get("content","").strip(): self.description=True
  if tag=="h1": self.h1+=1
  if tag in ("a","link","script","img"):
   value=a.get("href") or a.get("src")
   if value: self.links.append(value)
if not PAGES: errors.append("No HTML pages found.")
for page in PAGES:
 p=Audit(); p.feed(page.read_text(encoding="utf-8")); rel=page.relative_to(ROOT).as_posix()
 if not p.title: errors.append(f"{rel}: missing title")
 if not p.description: errors.append(f"{rel}: missing meta description")
 if p.h1!=1: errors.append(f"{rel}: expected one H1, found {p.h1}")
 for link in p.links:
  if link.startswith(("http://","https://","mailto:","tel:","#","data:")): continue
  clean=link.split("#",1)[0].split("?",1)[0]
  if not clean: continue
  target=(page.parent/clean).resolve()
  if target.is_dir() or (not target.exists() and target.suffix==""): target=target/"index.html"
  try: target.relative_to(ROOT)
  except ValueError: errors.append(f"{rel}: path escapes project: {link}"); continue
  if not target.exists(): errors.append(f"{rel}: missing local path: {link}")
required=["src/tokens.css","src/core-ui.css","src/core-ui.js","docs/index.html","docs/foundations/index.html","docs/components/index.html","docs/forms/index.html","docs/navigation/index.html","docs/feedback/index.html","docs/data-display/index.html","examples/analytics-dashboard/index.html","LICENSE.txt","PRODUCT-FACTS.md","sitemap.xml","robots.txt"]
for item in required:
 if not (ROOT/item).exists(): errors.append(f"Required file missing: {item}")
if errors:
 print("CORE UI validation failed:")
 for e in errors: print(" -",e)
 sys.exit(1)
print(f"CORE UI validation passed: {len(PAGES)} HTML pages, metadata and local paths checked.")
