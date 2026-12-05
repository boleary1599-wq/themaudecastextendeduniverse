import re, json, hashlib, html, sys, pathlib
p=pathlib.Path(sys.argv[1]); raw=p.read_bytes(); blocks=re.split(r'\n\s*\n',raw.decode('utf-8-sig').strip()); cues=[]; segments=[]; prev=[]
for b in blocks:
 lines=b.splitlines(); ix=next((i for i,l in enumerate(lines) if '-->' in l),None)
 if ix is None: continue
 start,end=re.match(r'(\S+) --> (\S+)',lines[ix]).groups(); current=[]; mapping=[]
 for line in lines[ix+1:]:
  clean=html.unescape(re.sub(r'<[^>]+>','',line)).strip()
  if not clean: continue
  timed=bool(re.search(r'<\d\d:',line)); match=next((j for t,j in prev if t==clean),None)
  if timed or match is None:
   match=len(segments); segments.append({'start':start,'text':clean,'cue':len(cues)+1})
  current.append((clean,match)); mapping.append(match)
 cues.append({'start':start,'end':end,'segments':mapping}); prev=current
assert all(0<=j<len(segments) for c in cues for j in c['segments'])
assert len(cues)==sum('-->' in l for l in raw.decode().splitlines())
assert set(j for c in cues for j in c['segments'])==set(range(len(segments)))
out={'sha256':hashlib.sha256(raw).hexdigest(),'cues':cues,'segments':segments}; dest=p.with_suffix('.normalized.json');dest.write_text(json.dumps(out,ensure_ascii=False)); p.with_suffix('.normalized.txt').write_text('\n'.join(s['start']+' '+s['text'] for s in segments));print(len(cues),len(segments),out['sha256'],cues[-1],segments[-1]);print('empty cues',sum(not c['segments'] for c in cues))
