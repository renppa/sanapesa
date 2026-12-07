import json,random
exec(open("build.py").read().split("import random")[0])
sel=[p for p in puz if 20<=p[0]<=90]
random.seed(20261207); random.shuffle(sel)
# put the screenshot-like puzzle aside; avoid same letter set twice in a row
out=[f"{p[2]}{p[1]}" for p in sel]
json.dump({"w":words,"p":out},open("data.json","w"),ensure_ascii=False,separators=(",",":"))
print(len(out), out[:5])
