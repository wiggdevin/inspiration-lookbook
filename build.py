# Builds index.html from template.html + sites.json (data inlined so the page also works from file://)
import json
d=json.load(open('sites.json'))
open('index.html','w').write(open('template.html').read().replace('__DATA__',json.dumps(d,ensure_ascii=False)))
