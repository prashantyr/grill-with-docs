import json,sys
from pathlib import Path

def generate(data):
 required=['title','context','decision','alternatives','consequences']
 missing=[k for k in required if not data.get(k)]
 if missing: raise ValueError('Missing: '+', '.join(missing))
 alternatives=data['alternatives'] if isinstance(data['alternatives'],list) else [data['alternatives']]
 return '# ADR: '+data['title']+'\n\n## Context\n'+data['context']+'\n\n## Decision\n'+data['decision']+'\n\n## Alternatives\n'+'\n'.join('- '+x for x in alternatives)+'\n\n## Consequences\n'+data['consequences']+'\n'

if __name__=='__main__':
 if len(sys.argv)!=3: sys.exit('Usage: python3 decision_docs.py input.json output.md')
 Path(sys.argv[2]).write_text(generate(json.loads(Path(sys.argv[1]).read_text())))
