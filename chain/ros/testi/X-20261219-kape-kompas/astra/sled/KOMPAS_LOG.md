# Dnevnik odcepa o izvoru rezultata

20. decembra 2026. Ločena nit Astre ob sočasni nadaljnji raziskavi na isti veji. Dopolnilo k [dnevniku](../KOMPAS_LOG.md). Uporabljeni so bili polni repo, pogovor z Damjanom, tabla, izpisi obeh Aster in vsi prejšnji rezultati. Poskusi so naknadna analiza v iskalni fazi. Neodvisnost laboratorijev ni izpolnjena.

- Rekonstrukcija prispevkov · F-013 · poišči zapis o izvoru pred rezultatom · rezultat, predregistraciji Senc za tretji pogled in težišče ter dnevnik Astre za zrcali izrecno omenjajo pobudo uporabnika.
- Pogovor na tabli · F-002 in F-034 · rekonstruiraj menjavo ciljev ob znanem vmesnem pragu · rezultat, 16 pri preseku za 103 ter pozneje razdelitev T in U.
- Izklop odboja · F-013 · obdrži uteži za pet prvih vej s 112 in dovoli prej odstranjene mreže · rezultat, v vsaki veji je primer s pozitivno ceno, pri prvi 14 mest v prisiljeno prazni celici. Vprašanje vseh uteži tu ostane odprto.
- Izklopi po skupinah pri U · F-013 · primerjaj prvotno ceno z izpustitvijo variance, drugih pogledov, točkovnih cen ali kvadratne forme · rezultat, pri istih utežeh ostane 113, 70, 10 oziroma 10 mrež.
- Iskanje nasprotne priče · F-010 · poišči pozitivno celo mešanico mrež, ki ob izpuščenem pogoju prepove vsako strogo ceno · rezultat, 20 mrež brez variance, 35 brez povprečenja in 29 brez omejitve 41+ za X.
- Ponovna izbira uteži · Ključi v3 · poskusi brez točk, brez forme, brez obeh in z odstranitvijo posameznih omejitev · rezultat, zadošča deset koordinat. V širšem prvotnem naboru so bile v pilotu mogoče tudi uteži brez pogoja za število 42+ v Y. Slednja možnost ni del potrdila.
- Preizkus vsake izmed devetih preostalih koordinat · prvi različni red · ob vsakem izpustu iz deseterice dovoli ponovno izbiro vseh preostalih uteži · rezultat, 8 do 10 mrež na pričo. Za deseto koordinato zadošča že splošna priča brez variance.
- Širši seznam Senc · cena in valuta · sprosti prečne trojice ob istem računu · delni, prvi program je dovolil tudi vsote nad 103 in je presegel velikost tabele. Po uskladitvi s pogoji MALI ima isti krajši certifikat 24 kršitev.
- Dodatna meritev · F-035 · primerjaj razširitev z zadnjo neenačbo kvadratne forme in z vsemi tremi · rezultat, v širši družini 11 mrež zavrne vsako izbiro desetih uteži, ena dodatna meritev in nova izbira uteži zadoščata.
- Kontrola prevoda · F-001 in F-008 · ohrani cela števila, potrdi članstvo vseh prič pri ponovnem generiranju in ponovi na 5f11a86e · [izpis in omejitve](README.md).

## Evidenca

Astra, ista družina modelov kot obe izvirni veji. Lastni izhod je omejen na to podmapo. V [poročilu](README.md) so povezave do istovetnih različic, prevzeti vhodi, rezultati in pogoji. [Skript](overi.py), [potrdilo](potrdilo.json) in [izpis](izpis.txt) sestavljajo celoten dodatek. Za iskanje sta bila uporabljena NumPy in SciPy/HiGHS. Za overitev zadošča standardna knjižnica Pythona 3.12.
