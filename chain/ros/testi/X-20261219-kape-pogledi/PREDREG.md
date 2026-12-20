# Skupni podatki več pogledov

19. december 2026. Pred novimi izračuni. Izhajamo iz DVE.md na a9ee9064. V F₃⁶ je kapa 104 različnih točk brez treh različnih na isti premici. Predpostavimo največji sloj največ 42 in drugega največ 41 v vseh 364 smereh. Za NC104 to prevzamemo iz #262. Načrt spodaj je dokazno iskanje in ne statistični test.

## Vprašanja in merila

1. Ponovi gosta104.py na vhodu a9ee9064, pričakovani izid je 32 in 35. Za kontrolo zahtevam enak izpis. Morebitne druge geometrijske vhode iz #262 navajam kot premise.
2. Ali je mogoče prisiliti vsaj 33 kritičnih smeri ali vsaj 36 smeri z maksimumom ≥41 ali izločiti kakšno od dozdajšnjih petih preživelih vej prvega kritičnega tipa? Poskus z močnejšo informacijo o posameznem pogledu, nato o hkratnih pojavih več tipov. Za vsako trditev zahtevam dokaz in natančen pregled vseh uporabljenih celoštevilskih neenačb. Nov univerzalen celoštevilski prag za vsaj 1 nad izhodiščem ali izločitev veje je PASS. Izboljšanje samo v podveji navedi posebej. Vsak dosežen prag nad začetnim zapiši vključno s predpostavkami. Brez dokaza ostaja UNRESOLVED. Preživela sprostitev ne potrjuje obstoja kape.
3. Ali je kakšen seznam nosilcev mogoč z ločenimi pogledi in dokazano nemogoč po združitvi? Za trditev o strogi ločitvi zahtevam preverljivo izvedljivo pričo šibkejšega modela in točno izključitev v močnejšem. Če zadoščajo že šibkejši pogoji, ne pripiši rezultata združevanju. Vprašanje o 104 ostaja odprto, razen če se izločijo vse veje s preverljivim dokazom. Brez pogojnih sklepov o znižanju sedemdimenzionalne meje brez celotne verige.

## Izvedba

Izbrani profil t je en od A=(42,41,21), B=(42,40,22), C=(41,41,22), D=(41,40,23). Razcep po prvem nastopajočem tipu kakor v DVE, po potrebi po poljubnem podnaboru. Za vsak dejansko prisotni tip zadošča en izbrani predstavnik za nujne pogoje. Prvotni pogled prispeva en t, njegovih 121 matrik pa vse preostale profile po enkrat. Zahtevaj isti histogram za več prisotnih tipov. Če štejemo skupne premice, seštej incidente po vseh predstavnikih. Nikoli enega predstavnika ne uporabimo v vlogi povprečja brez utemeljitve.

Za vsako matriko preveri dopustnost vseh štirih projekcij s pravili DVE. Primarne omejitve so momenti in mešani člen ter urejeni histogrami slojev 41 in 42. Za 41 uporabimo isti končni izračun kot pri Astri, za 42 v P lahko izračunamo dejanske histograme vseh treh izbrisov. Preveri še težišče, razpored vrednosti kvadratne forme in po potrebi drugo projekcijo iz istega seznama. Dovoljene so dodatne analitično izpeljane nujne neenačbe in iskanje najmočnejšega dokazanega praga. Dodatke in neuspehe označi v dnevniku.

Pilot je numerično iskanje uteži po dosegljivih sprostitvah. Ni končni dokaz. Potrditev je na sveže zgrajenem celotnem končnem seznamu matrik in razredov s točnimi celimi števili. Dopuščena je le stroga ločitev. Meja nič brez ustreznega dokaza ne šteje. Časovna meja 30 minut za posamezen proces. Na voljo Python, po potrebi C++, SciPy/HiGHS za iskanje. Neuspešen solver ni dokaz.

Kontroli. Obnovi število in podpise po vseh 121 smereh na klasificiranih slojih. Na dejanskem primeru množice v F₃⁶ preveri obnovo globalnega histograma iz izbrane smeri brez predpostavke o mejah velikosti. Namerno izpusti prispevek prvotne smeri. Napaka mora biti natanko en vnos. Pri certifikatu izniči uteži vsaj enega strogo ločilnega koraka. To mora overitelj zavrniti. Napačen izračun je NEVELJAVEN in potrebuje dokumentirano ponovitev.
