# Sanapesä

Päivittäinen suomenkielinen sanapeli: tee sanoja seitsemän kirjaimen kennosta. Jokaisessa sanassa on oltava keskikirjain, ja päivän sanassa on kaikki seitsemän kirjainta. Mukana tulostaulu (tänään / kaikki ajat).

- `index.html` – koko peli yhtenä tiedostona (sanalista ja kennot upotettuina)
- `tools/words*.txt` – sanalista
- `tools/build.py`, `tools/mkpuz.py` – laskevat kennot sanalistasta
- `tools/template.html` – sivupohja, johon data upotetaan

## Pisteet
4 kirjaimen sana = 1 piste, pidemmästä pisteen per kirjain, päivän sanasta +7.

## Tulostaulu
Tulostaulu käyttää claude.ai-artifaktin `db`-tallennusta. Muualla avattuna peli toimii, ja edistys tallentuu selaimeen.

## Kennojen uudelleenrakennus
```
cd tools && python3 mkpuz.py
python3 -c "t=open('template.html').read();d=open('data.json').read().replace('<','\\\\u003c');open('../index.html','w').write(t.replace('__DATA__',d))"
```
