# SoneSana

Päivittäinen suomenkielinen sanapeli: tee sanoja seitsemän kirjaimen kennosta. Jokaisessa sanassa on oltava keskikirjain, ja päivän sanassa on kaikki seitsemän kirjainta. Mukana tulostaulu (tänään / kaikki ajat).

- `index.html` – koko peli yhtenä tiedostona (sanalista ja kennot upotettuina)
- `tools/nykysuomensanalista2024.txt` – Kotuksen nykysuomen sanalista (CC BY 4.0, Kotimaisten kielten keskus)
- `tools/words*.txt` – omat lisäsanat (slangi ym.)
- `tools/build_kotus.py` – lisää sanat data.json:iin
- `tools/build.py`, `tools/mkpuz.py` – laskevat kennot sanalistasta
- `tools/template.html` – sivupohja, johon data upotetaan

## Pisteet
4 kirjaimen sana = 1 piste, pidemmästä pisteen per kirjain, päivän sanasta +7.

## Tulostaulu
- GitHub Pagesissa (https://renppa.github.io/sanapesa/) tulostaulu tallentuu Supabaseen (taulu `public.scores`). Pelaaja antaa nimimerkin, ja pelaajatunnus säilyy selaimessa.
- claude.ai-artifaktina tulostaulu käyttää artifaktin omaa `db`-tallennusta.
- Löydetyt sanat tallentuvat vain pelaajan omaan selaimeen.

## Kennojen uudelleenrakennus
```
cd tools && python3 mkpuz.py
python3 -c "t=open('template.html').read();d=open('data.json').read().replace('<','\\\\u003c');open('../index.html','w').write(t.replace('__DATA__',d))"
```
