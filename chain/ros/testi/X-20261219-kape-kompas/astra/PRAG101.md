# Pri 265 je prva kritična smer velika vsaj 102

**Trditev ob naštetih vhodih.** Vsaka 265-kapa v F₃⁷ ima med kritičnimi smermi iz [PREHOD](PREHOD.md) vsaj eno s prvim slojem velikosti najmanj 102. Ostane tudi naslednja uporabna samostojna različica. Če bi bila prva prisotna kritična smer s prvim slojem le 101, v njej ne bi mogel biti prvi sloj bližnji nobeni 112-kapi. Pri dveh 101 tu smemo zamenjati njuni vlogi.

Novi del je prehod od 853 modelov z eno izjemo pri 102 do vseh označenih histogramov pri 101 z eno izjemo ter preizkus na obeh končnih smereh. Za ponovitev iz te mape

    python -I -S -B -X utf8 prag101.py 3

[Overitelj](prag101.py) z [utežmi](prag101.json) uporablja standardno knjižnico in cela števila. Število procesov je nastavljivo. Pri iskanju sem uporabil NumPy, HiGHS preko SciPy in pripravo mrež s C++. [Izpis](rezultati/prag101.txt) vsebuje ločene maksimume.

## Vhodi

Uporabljam lokalne leme ter klasifikacijske in geometrijske vhode iz [ODBOJ](ODBOJ.md) in [DVOJNISPOJ](DVOJNISPOJ.md). Od Senc v [#267 pri a1de6b98](https://github.com/Freeky7819/vmes-lab/tree/a1de6b987696816e9fb1d2613b4042e86bc09a1e/ros/testi/X-20261220-kape-zunaj) potrebujem P103, omejitve za oddaljeno 102 in oddelek 3 ter drugi sklep iz STO_ENA. Slednja za oddaljeno 101 povesta, da ima v vseh smereh skupaj kvečjemu en sloj velikosti vsaj 42 ter da je drugi po velikosti v vsaki smeri največ 41, ob prvem velikosti vsaj 43 pa največ 40. Nobene omejitve preseka 41/41 pri 101 ali 102 ne uporabim. Izid o meji 265 ni vhod.

Če že predpostavimo, da ni v nobeni hiperravnini oddaljene 101-podkape, se potreba po novih geometrijskih vhodih Senc odstrani. Vsi rezi velikosti vsaj 101 so tedaj bližnji, zato smemo izpustiti veje odd. V prečnih smereh pri 102 štejejo samo vsebovane ali bližnje z izjemo, pri 103 enako, od 104 pa samo vsebovane po [PRESEK](PRESEK.md). Razširitev njihovega seznama pri 102 s poljubnimi drugimi profili v tem primeru samo oslabi preizkus.

## Dve smeri

Po momentih iz PREHOD mora obstajati kritična smer. Izberimo leksikografsko največjo prisotno kritično smer. Če njen prvi sloj ne presega 101, sta na seznamu natanko T=(101,101,63) in U=(101,100,64). Za vsako 3 × 3 mrežo so torej v vseh treh drugih razrezih izključene večje kritične smeri. Večje nekritične smeri so ves čas dovoljene. Prečne premice ustrezajo rule102 iz [prva266](prva266.py), vključno s profili pri 102 iz ODBOJ.

Prvo 101-kapo ločimo na vsebovano, bližnjo z eno izjemo in oddaljeno. Pri T lahko bližnjo, če obstaja, postavimo na prvo mesto. Za vsebovano uporabimo ceno core+ iz [NUJNI102](NUJNI102.md) z 20 dodatnimi koordinatami, ker 265 ni deljivo s tri. Pri enajstih izbrisih ima navadna smer še vedno najmanjši sloj vsaj 25, v posebni je najmanjši največ 22. Vsi izrazi za izbrise zato ostanejo veljavni. Pri T in eni izjemi uporabimo ceno near z lego središča na spodnjih histogramih. Pri U z eno izjemo zadošča krajša različica iz DVOJNISPOJ za 101, z drugim slojem velikosti 100 brez dodatnih pogojev.

## Eno brisanje v 102

Bližnja 101 z natanko eno točko y zunaj modela M izpusti 12 njegovih točk. Skozi y poteka deset disjunktnih sekant M, skozi središče bi jih bilo 56. Iz vsake moramo izpustiti eno krajišče. Izberimo po enega od izpuščenih na sekanto. Preostala dva izbrisa lahko vrnemo, posebej ali oba. Tako obstaja razširitev na 102 z isto izjemo in isto M. S tem veljajo modeli iz [BLIZU](BLIZU.md). Obratno lahko iz vsakega od 853 predstavnikov izbrišemo eno od 101 ohranjenih točk M. V tem štetju pustimo ponovitve in nato združimo enake histograme.

Za vsako normalo u preštejemo velikosti treh slojev z označenim središčem M kot v NUJNI102. V posebni smeri je najmanjši sloj največ 23, v navadni najmanj 24. Naj bodo i,j,k števila izbrisov po slojih z odšteto zunanjo točko v njenem sloju. Vsota je 11. V enem bajtu lahko hranimo 16(i+1)+(j+1). Števci so med 0 in 13 po prišteti enici. Od celotnega števila najprej odštejemo prispevek izjeme in nato dodajamo posamezne izbrise, zato ni izposoje ali prenosa med bajti. Na vsakih tisoč izbir preverimo isto količino še z neodvisnim neposrednim izračunom. En števec histograma dobi devet bitov, ker ima histogram skupno maso 364.

Iz **86.153** brisanj nastane **36.253 histogramov na 71 oznakah**. Overitelj na vseh preveri nenegativnost vsote f po rezih. Uteži imajo vrstni red iz NUJNI102, pri near so za sedmimi osnovnimi izrazi najprej vse afine kombinacije in nato šest preostalih neenačb.

## Oddaljena 101

Pri T uporabimo oba pogoja iz STO_ENA na obeh vrsticah velikosti 101. Pri U samo na prvi. Štetju velikih slojev ustreza izraz 1−364[max(x)≥42] z nenegativno utežjo. Zunanji vektor ima za sedmimi osnovnimi koordinatami 20 afinih in na koncu enega ali dva taka izraza.

Pri U je odločilna še notranja smer R=(41,41,19) v prvi vrstici. Če jo ta 101-kapa ima, sestavimo eno notranjo ceno in eno zunanjo s skupno funkcijo na dovoljenih profilih 101 kot v [SPOJ102](SPOJ102.md). V notranjih mrežah uporabimo 44 histogramov pri 41 za prvi in drugi sloj. Pri prečnih 41 in 42 preizkusimo dopustne profile iz istih tabel kot v DVOJNISPOJ. Pri 43..45 zadošča fits5. V notranji ceni razen obeh histogramov in osnovnih enačb upoštevamo afine točke iz [ZID](ZID.md). Če R ni, zadošča zunanja cena. Pri tem je profil (42,41,18) še vedno dovoljen.

Datoteka vsebuje tri veje za T, nato tri za U. Zadnja veja ima zunanji in notranji vektor za R, skupno funkcijo na profilih iz STO_ENA v padajočem vrstnem redu in zunanji zaključek brez R. Skupaj je preverjenih 55.420 notranjih in 16.213.099 zunanjih mrež ter 19.948.147 dvigov. Najvišja zunanja cena je −2.631.089. Obe smeri torej odpadeta kot prvi kritični. S tem še ni izključena velikost 265.
