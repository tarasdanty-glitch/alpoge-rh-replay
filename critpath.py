#!/usr/bin/env python3
"""Critical path of the grh/ module graph.

Usage (run from grh/):
  python critpath.py                 # estimate: weight = lines of code per module
  python critpath.py build.log       # exact: weight = seconds from a `lake build` log
To get build.log on Windows (PowerShell, from grh/):
  Remove-Item -Recurse -Force .lake\\build   # only the project's own build, not Mathlib
  lake build 2>&1 | Tee-Object build.log
Lake prints lines like "✔ [123/802] Built New.Foo.Bar (12s)"; those times are used.
"""
import re, sys, glob, os, collections
src = 'src'
mods = {}
for f in glob.glob(os.path.join(src, '**', '*.lean'), recursive=True):
    m = os.path.relpath(f, src)[:-5].replace(os.sep, '.')
    mods[m] = f
imports = {}
for m, f in mods.items():
    t = open(f, encoding='utf-8').read()
    imports[m] = [i for i in re.findall(r'^(?:public\s+)?(?:meta\s+)?import\s+(\S+)', t, re.M) if i in mods]
weight = {}
exact = len(sys.argv) > 1
if exact:
    log = open(sys.argv[1], encoding='utf-8', errors='replace').read()
    for name, num, unit in re.findall(r'Built\s+(\S+)\s+\(([\d.]+)(ms|s)\)', log):
        if name in mods:
            weight[name] = float(num) / (1000 if unit == 'ms' else 1)
    missing = [m for m in mods if m not in weight]
    print(f'{len(weight)} modules timed, {len(missing)} without a time (counted as 0)')
for m, f in mods.items():
    if m not in weight:
        weight[m] = 0.0 if exact else sum(1 for l in open(f, encoding='utf-8') if l.strip())
memo = {}
sys.setrecursionlimit(10000)
def finish(m):
    if m not in memo:
        best = max(imports[m], key=finish, default=None)
        memo[m] = (weight[m] + (finish(best) if best else 0), best)
    return memo[m][0]
end = max(mods, key=finish)
path = []
m = end
while m:
    path.append(m); m = memo[m][1]
path.reverse()
unit = 's' if exact else 'lines'
print(f'critical path: {len(path)} modules, total {finish(end):.0f} {unit}')
for m in path:
    print(f'{weight[m]:8.0f} {unit}  {mods[m]}')
