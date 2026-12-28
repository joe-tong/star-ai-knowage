from pathlib import Path
from urllib.request import urlopen
import json
root=Path('/tmp/ref/static-site')
rows=[]
for f in sorted(root.rglob('*.html')):
 path='/'+str(f.relative_to(root))
 with urlopen('http://127.0.0.1:3131'+__import__('urllib.parse').parse.quote(path)) as r:rows.append([path,r.status,r.read()==f.read_bytes()])
print(len(rows),sum(x[-1] for x in rows))
Path('local-http.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1))
