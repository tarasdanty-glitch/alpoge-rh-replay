#!/usr/bin/env python3
"""Unreferenced theorems/lemmas in grh/. Usage, from grh/: python dead.py .   (writes dead-candidates.json)"""
import re,glob,collections,json,sys
root=sys.argv[1]
files=sorted(glob.glob(root+'/src/**/*.lean',recursive=True))
extra=[root+'/Challenge.lean']+glob.glob(root+'/scripts/*.lean')
txt={f:open(f,encoding='utf-8').read() for f in files+extra}
# strip comments for reference counting
def strip(t):
    t=re.sub(r'/-.*?-/','',t,flags=re.S)
    return re.sub(r'--.*','',t)
clean={f:strip(t) for f,t in txt.items()}
tok=collections.Counter()
for t in clean.values():
    for k in re.findall(r"[A-Za-z_Ͱ-Ͽ₀-₟][\w'.Ͱ-Ͽ₀-₟!?₀-₉]*",t):
        parts=k.split('.')
        for i in range(len(parts)): tok['.'.join(parts[i:])]+=1
decl=re.compile(r'^((?:@\[[^\]]*\]\s*)?)((?:private |protected |noncomputable |nonrec )*)(theorem|lemma)\s+(\S+)',re.M)
out=[]
for f in files:
    if f.endswith(('Main.lean','Statements.lean')): continue
    t=clean[f]
    for m in decl.finditer(t):
        attr,mods,kind,name=m.groups()
        # attribute line may be on previous line
        pre=t[max(0,m.start()-200):m.start()]
        lastline=pre.rstrip('\n').split('\n')[-1] if pre else ''
        attrs=attr+(lastline if lastline.strip().startswith('@[') else '')
        short=name.split('.')[-1]
        if short.startswith('_'): continue
        if tok[short]<=1 and tok[name]<=1:
            # also check `attribute [..] name`
            line=t.count('\n',0,m.start())+1
            out.append(dict(file=f[len(root)+1:],line=line,name=name,attrs=attrs.strip(),private='private' in mods))
safe=[o for o in out if not o['attrs']]
json.dump(out,open('dead-candidates.json','w'),indent=1)
print(len(out),'unreferenced;',len(safe),'without attributes')
c=collections.Counter(o['file'] for o in safe)
print(len(c),'files'); print(c.most_common(10))
