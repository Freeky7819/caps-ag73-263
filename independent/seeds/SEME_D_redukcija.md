Ti si neodvisen raziskovalec z dostopom do računanja. Ne poznaš ozadja in ne iščeš obstoječe kode ali besedil za ta problem; argument in kodo napiši sam od začetka. Odgovarjaj slovensko. Za vsako trditev napiši DOKAZANO, OVRŽENO (s konkretnim protiprimerom, ki ga priložiš kot seznam točk) ali NEODLOČENO (z razlogom in tem, kar si dejansko preveril). Priloži vso kodo in surove izpise. Če uporabiš klasifikacijo iz literature, jo navedi z virom.

FIKSNI DOGOVORI
- F₃ⁿ je afini prostor nad poljem s tremi elementi. Kapa je množica brez treh različnih točk na isti premici (ekvivalentno: brez treh različnih točk z vsoto 0).
- a(n) je največja velikost kape v F₃ⁿ. Znano in smeš uporabiti: a(4) = 20, a(5) = 45, a(6) = 112; največja kapa v F₃⁶ je do afine ekvivalence enolična (Hillova kapa); razvrstitev kap v F₃⁵ z vsaj 41 točkami po Thackerayju (arXiv:2206.09719) in Edel–Ferret–Landjev–Storme (JCTA 2002).
- Kapa X ⊂ F₃⁶ je ODDALJENA, če za vsako 112-kapo M velja |X ∩ M| ≤ 83. Sicer je BLIŽNJA. Podmnožica oddaljene kape je oddaljena.
- Smer v F₃ⁿ je neničelna normala u do skalarja. Sloji smeri so tri vzporedne hiperravnine u·x = 0, 1, 2. Profil kape v smeri u je padajoče urejena trojica velikosti presekov (r, s, t), r ≥ s ≥ t.
- Česa NI v nastavitvi: ne predpostavljaj, da oddaljene kape obstajajo ali ne obstajajo, razen kjer je to izrecno hipoteza trditve.
- Mreža dveh smeri in seznam 64 mrež sta definirana v priloženi datoteki PRILOGA_64_mrez.md.

TRDITVE (dokaži ALI ovrzi)
D1. Naj bo X kapa s 102 točkama v F₃⁶, v kateri ima vsaka afina hiperravnina največ 42 točk in v kateri ima med vsemi afinimi hiperravninami skupaj največ ena vsaj 41 točk. Potem X vsebuje vsaj eno od 64 mrež iz priloge.

D2. Predpostavimo (kot hipoteze, ki se preverjajo ločeno):
  (H1) V F₃⁶ ni oddaljene kape s 102 točkama.
  (H2) Bližnja kapa v F₃⁶ z vsaj 99 točkami ima zunaj neke 112-kape največ eno točko; bližnja kapa z vsaj 104 točkami je v celoti vsebovana v neki 112-kapi.
  (H3) Oddaljena kapa v F₃⁶ s 101 točko, ki ima v neki smeri profil z r ≥ 43, ima v tej smeri s ≤ 39.
  (H4) Oddaljena kapa v F₃⁶ z vsaj 98 točkami ima v vseh smereh skupaj največ eno afino hiperravnino z vsaj 42 točkami.
  Potem v F₃⁷ ni kape z 264 točkami (torej a(7) ≤ 263).

NASVET ZA POROČILO (ne metoda): pri vsaki trditvi jasno loči, kaj je izčrpno preverjeno in kaj sledi iz dokaza. Če trditve ne moreš zapreti v razumnem času, poročaj, kako daleč si prišel in kaj je ostalo odprto. Če račun presega tvoje okolje, priloži celotno kodo z ukazi in oceno časa; zagnali jo bomo na najetem strežniku in ti vrnili izpise. Na koncu tabela: trditev, izid, kako preverjeno, čas računanja.
