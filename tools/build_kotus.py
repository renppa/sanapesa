"""Rakentaa sanalistan Kotuksen nykysuomen sanalistasta + omista slangisanoista.
Käyttö: python3 build_kotus.py  -> päivittää data.json:n w-kentän (kennojärjestys p säilyy)."""
import json,re
ok={"substantiivi","adjektiivi","verbi","adverbi","numeraali"}
words=set()
for line in open("nykysuomensanalista2024.txt",encoding="utf-8").read().splitlines()[1:]:
    p=line.split("\t")
    if len(p)<3: continue
    if not ({c.strip() for c in p[2].split(",")}&ok): continue
    w=p[0]
    if re.fullmatch(r"[a-zäö]+",w) and len(w)>=4 and len(set(w))<=7: words.add(w)
for f in ["words6.txt","extra.txt"]:
    try:
        for w in open(f,encoding="utf-8").read().split():
            if re.fullmatch(r"[a-zäö]+",w) and len(w)>=4 and len(set(w))<=7: words.add(w)
    except FileNotFoundError: pass
d=json.load(open("data.json"));d["w"]=sorted(words|set(d["w"]))
json.dump(d,open("data.json","w"),ensure_ascii=False,separators=(",",":"))
print(len(d["w"]))
