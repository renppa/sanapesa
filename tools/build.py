import re,json,collections
bad=set("""kanin kieliä kohinat kulje kyselly kaniini kesantoa ajos anja jaakko haki juuria kölli kiharа elikko apaatti eide loassa loso tekonen teki tehtaa taatelin piirteet oas oluet muristа kovakuoakuoriainen kalsarit näädätä sees seisaa laudat renkaat johtimet kaapelinpää lanttu sepä nakkila oskari raimo veikko kalevala sampo paaluttaa siistiä parittaa pakkasaamu reiteillä säläpeli säähavainto loruilla kotiinpaluu tehtaanjohtaja seimi kaapelikela taustapeili kahvinkeitin perhostella pussailla uima-allas raaka-aine kuorma-auto santa sasta ralli pinsetit kiesi ritsa sompa sahra lyke lyly lymy luppo lyyli vepsä koneisto oikku piripinta pötkö pöperö""".split())
words=set()
for f in ["words1.txt","words2.txt","words3.txt"]:
    for w in open(f).read().split():
        w=w.strip().lower()
        if w in bad: continue
        if not re.fullmatch(r"[a-zäö]+",w): continue
        if len(w)<4: continue
        if len(set(w))>7: continue
        words.add(w)
words=sorted(words)
print(len(words))
sets=collections.defaultdict(list)
for w in words:
    if len(set(w))==7: sets[frozenset(w)].append(w)
puz=[]
for s,pw in sets.items():
    sub=[w for w in words if set(w)<=s]
    for c in s:
        ws=[w for w in sub if c in w]
        if len(ws)>=18: puz.append((len(ws),c,"".join(sorted(s)),pw,ws))
puz.sort(reverse=True)
print(len(puz), len(sets))
for p in puz[:40]: print(p[0],p[1],p[2],p[3])
json.dump(words,open("words.json","w"),ensure_ascii=False)
import random
random.seed(3)
for p in random.sample([p for p in puz if p[0]<=60],3): print(p[0],p[1],p[2],p[4])
