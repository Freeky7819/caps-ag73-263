# Dva pogleda na isto 104-kapo

**Kandidat za računsko podprt izrek.** Naj bo $K\subset\mathbf F_3^6$ množica 104 točk brez treh različnih s seštevkom nič. Za vsako smer normale naj bo $(a,b,c)$ padajoče urejen seznam treh velikosti slojev. Ob spodaj navedenih klasifikacijskih vhodih v vsaj eni smeri velja

$$a\ge 43\quad\text{ali}\quad b\ge42.$$

Dokaz te trditve ne potrebuje izločitve velikih rezov iz PR #262. V povezavi z [DVE](https://github.com/Freeky7819/vmes-lab/blob/a9ee90642624f5c851c906aa8a18fdcea99eeadb/ros/testi/X-20261219-kape-kompas/astra/DVE.md) dobimo močnejšo posledico. Vsaka taka kapa je vsebovana v 112-kapi. DVE za hipotetično nedopolnljivo 104-kapo da $a\le42,\ b\le41$ povsod. Izključitev te možnosti imenujemo zaprtje NC104. Odvisnost od DVE vključuje tam navedene premise. Ni uporabe dopolnitve 104 kot vhoda.

## 1. Kje dobimo protislovje

Za hip predpostavimo $a\le42,\ b\le41$ povsod. Skupni histogram $G$ vsebuje 51 celih števil, po eno število smeri za vsak možen profil. Skupaj je 364 smeri. Štiri profile pišemo krajše.

| Oznaka | Profil | Rezultat v dokazu s protislovjem |
|---|---|---|
| A | (42,41,21) | odpade |
| B | (42,40,22) | obvezen |
| C | (41,41,22) | obvezen |
| D | (41,40,23) | sam kot edini kritični profil ne zadošča |

Iz ene izbrane smeri B lahko rekonstruiramo $G$ z dodatnimi 121 tabelami. Enako iz ene izbrane smeri C. Kjerkoli bi bili izbrani smeri, bi morala izračuna vrniti do zadnje enote isti $G$.

Za B ostaneta dve vrsti 42-kape. Za C ostaneta dva para označenih histogramov. Za vsako kombinacijo je v [final.json](rezultati/final.json) vektor 51 celih cen $p$ in sta dve lokalni potrdili. Naj bosta $b_*$ in $c_*$ dokazani spodnji meji za $p\cdot G_B$ in $-p\cdot G_C$. Za isti $G$ bi veljalo $b_*+c_*\le0$.

| B | C | $b_*$ | $c_*$ | Vsota |
|---|---|---:|---:|---:|
| iz P | H2, H2, $v\ne0$ | −72 731 | 39 999 818 167 | 39 999 745 436 |
| iz P | H15, H15, $v=0$ | −167 337 | 39 999 894 842 | 39 999 727 505 |
| Δ | H2, H2, $v\ne0$ | −246 821 | 39 999 865 699 | 39 999 618 878 |
| Δ | H15, H15, $v=0$ | −61 332 | 39 999 744 076 | 39 999 682 744 |

Vsaka vrstica je ločen dokaz. Velikost vrzeli je odvisna od merila cen. Uporabljamo le predznak. V [local.json](rezultati/local.json) so štiri racionalne priče za ločene sisteme v tej fazi. Overitelj preveri vse pogoje z množenjem z imenovalcem. Tako je dokazana stroga razlika med konkretnima sprostitvama. Nobena priča ni primer dejanske kape. Ne trdimo, da druge močnejše lokalne metode ne morejo uspeti.

## 2. Vhodi

Uporabljamo zgornjo mejo 20 v štirih razsežnostih, enoličnost polne 45-kape P v petih, razvrstitev petrazsežnih 42-kap v P s tremi izbrisi ali Δ in klasifikacijo 41-kap. Natančno so to vhodi iz [MEJA](../X-20261219-kape-kompas/astra/MEJA.md) in razdelka o 44 histogramih v [DOPOLNITEV](../X-20261219-kape-kompas/astra/DOPOLNITEV.md). Ključna sta [Thackeray, izrek 6.3 in tabela 2](https://arxiv.org/pdf/2206.09719#page=18) in izčrpnost njegove računske priloge za zadnjo družino. Sprejmemo identifikacijo modelov A–I in prepis vhodov v tipi41.py ter podatki41.txt iz predhodnika. Prejšnje črke za modele v klasifikaciji so ločene od štirih šestdimenzionalnih profilov.

Obnovimo vse histograme $H$ podrezov v 121 smereh. Za 41 prevzamemo generator allhist, za 42 v P naštejemo vseh $\binom{45}3=14190$ izbrisov. Za Δ preverimo točke in vseh 121 profilov. Rezultat je 44 histogramov pri 41 in 3 + 1 pri 42. H2 pomeni indeks 2 od nič v [hist.json](rezultati/hist.json) pri 41. Indeksi niso oznake afinih razredov.

Pri označenih histogramih potrebujemo položaje. [tagged.py](tagged.py) ponovno obdela pet modelov, vse zapise iz podatki41.txt, vse enojne izbrise iz Δ in predstavnike štirih izbrisov iz P. Družina z (20,20,1) se v allhist res našteje. Samo H43 ima tak člen. V vseh vejah, v katerih potrebujemo označeno 41-kapo, je H43 že izločen na neoznačeni ravni. Pri označevanju ne izbiramo le enega primerka na histogram.

[orbits.py](orbits.py) pospeši pregled izbrisov iz P. Za vsako od petih navedenih afinih preslikav preveri obrnljivost in ohranitev P. Iz vsake še nepokrite izbire požene iskanje po njenih slikah. Preveri prazno preostalo množico in število vseh trojic oziroma četveric. Ni potrebna trditev o velikosti celotne grupe. Pri prenosu po afini preslikavi preizkusimo vse možne vektorje oziroma vse položaje točke.

## 3. Lokalne tabele in skupna sled

Smer je razred neničelne linearne forme do predznaka. Število smeri v dimenziji $d$ je $L_d=(3^d-1)/2$. Za izbrano smer postavimo sloje v ravnine s prvo koordinato $0,1,2$ in jih identificiramo s podmnožicami $X,Y,Z$ istega petrazsežnega prostora. Velikosti so $t=(a,b,c)$. Vsa preurejanja treh nivojev so afina. Pri izenačenih velikostih lahko izberemo vrstni red.

Ena od 121 normal $u$ v sloju da tabelo $M=(x,y,z)$ s tremi vrsticami velikosti nivojev. Vsaka celica je med 0 in 20. Tri druge smeri na isti projektivni premici dajo po tri nove sloje z velikostmi

$$x_i+y_{i+r}+z_{i-r},\quad i=0,1,2,\qquad r=0,1,2.$$

Vsi indeksi so modulo tri. Za vsak $r$ je padajoča trojica vsot profil $q_r$. Za vsak sloj velikosti 41 ali 42 zahtevamo tudi dopustnost neurejene trojice njegovih celic. To velja za vse štiri smeri na premici. Na vhodu je vseh 51 trojic z danima mejama. Prepovedi profilov se dodajajo le v vejah, v katerih so upravičene.

Sprememba prečne koordinate je $j\mapsto\pm j+h+ri$ za vrstico $i$. Zato lahko prvo vrstico uredimo padajoče in drugo do ciklične permutacije, tretjo pa pustimo v vseh razporeditvah. Ko ima druga vrstica dve enaki vrednosti, zadošča en vrstni red. [audit.py](audit.py) generira tabele tudi iz intervalov velikosti brez sklicevanja na layouts in za vsako preveri generatorje sprememb dviga.

Za vektor cen $p$ prispeva tabela

$$F_p(M)=p_t+121\sum_{r=0}^2 p_{q_r}.$$

Povprečje 121 dejanskih tabel je $p\cdot G$. Vsaka druga smer ima enolično premico skozi izbrano smer. Člen $p_t$ prispeva izbrano smer natančno enkrat. Izbrane smeri ni treba pomnožiti s številom pojavitev njenega profila. Dve uporabljeni smeri imata lahko povsem različni družini tabel.

## 4. Enačbe in neenačbe po vrsticah

Pišimo $\langle\ \rangle$ za povprečje po 121 normalah. Za profil $q=(q_0,q_1,q_2)$ vsote $n$ uporabimo

$$V(q)=\sum q_i^2-\sum_{i<j}q_iq_j,\qquad H(q)=\prod_i(3q_i-n).$$

Tu $H(q)$ označuje kubični izraz. Histograme ločimo po indeksih H0, H1 in tako naprej. Za kapo v dimenziji $d$ velja

$$\sum V=\frac{n(3^d-n)}2,\qquad \sum H=n(3^d-n^2).$$

Res, naj bo $\omega$ primitivni tretji koren enote in $w=\sum q_i\omega^i$. Potem $V=w\bar w$ in $H=w^3+\bar w^3$. Po ortogonalnosti karakterjev je prva polna vsota po vseh formah $3^dn$, pri kubih pa $3^d$ krat število urejenih trojic z vsoto nič. Takih je natanko $n$, saj so vse tri točke enake. Odštejemo ničelno formo in združimo nasprotni. V dimenziji šest ob odštetju osnovnega profila (35,35,34) dobimo pozitiven presežek V. Naklon skupnega presežka H glede na V zahteva vsaj en profil z največ tem naklonom. Neposredni izračun na 51 trojicah v funkciji critical vrne A, B, C, D. To je edini razlog za popolnost začetnega razcepa.

V dimenziji pet dobimo za vsako vrstico dve enačbi s povprečjem nič. Mešani člen je

$$363\sum_{i+j+k=0}x_i y_j z_k-120abc.$$

Njegovo povprečje je nič. Za vsako trojico iz različnih slojev je vsota vektorskih koordinat neničelna in jo izniči 40 normal.

Za X v P je 55 posebnih smeri $\Sigma$ s polnim profilom (18,18,9), ostale imajo (15,15,15). Po treh izbrisih posebne prepoznamo po minimumu do 9. Vsota znižanj malega nivoja je 33, kar overimo tudi iz vseh treh histogramov. Za 22 manjkajočih neničelnih razlik $S_P$ velja

$$\#\{u\in\Sigma:u(w)=0\}=19+36[w=0]-9[w\in S_P].$$

Preverimo vseh 243 vektorjev. Od tod za sloj velikosti $n$ velja $\sum_{\Sigma} V\le n^2+54n$. Vsaka točka prispeva 55 in vsak neurejen par največ $3\cdot19-55=2$. Za Δ uporabimo znane frekvence vseh njegovih profilov.

## 5. Afine kombinacije in sekante

Naj bodo $s_j$ vsote vektorskih koordinat točk v sloju $j$. Njihove projekcije so razlike med velikostma nivojev 1 in 2. Za vsak $\lambda\in\mathbf F_3^3$ z $\sum\lambda_j t_j=1$ dobimo afino točko s prvo koordinato $i=\sum j\lambda_j t_j$ in vektorsko koordinato $P_\lambda=\sum\lambda_j s_j$. Na izbrani normali označimo s $p$ velikost nivoja v vrstici $i$, ki gre skozi to točko. Če je $n=t_i$ in $o$ indikator pripadnosti točke sloju, potem

$$h=121p-40n,\qquad\langle h\rangle=81o.$$

Vsaka druga točka se projicira na isti nivo v 40 smereh. Zato uporabimo $h,81-h$ kot izraza z nenegativnim povprečjem. Dodatni pogoji so

$$r=3\left(121\binom p2-13\binom n2\right)-(n-1)h,\qquad
0\le\langle r\rangle\le\lfloor n/2\rfloor\langle81-h\rangle.$$

Za par dobimo 13 normal, če s točko razpenja ravnino, in 40 v kolinearnem primeru. Po odštetju parov skozi samo točko je povprečje 81-krat število sekant skozi zunanjo točko, pri notranji pa nič. Sekante porabijo disjunktne pare.

Naj bosta $y',z'$ drugi dve vrstici velikosti $b',c'$ in $k=u(P_\lambda)$. Za

$$J=121\sum_j y'_j z'_{-k-j}-40 b'c'$$

je povprečje med 0 in $\min(b',c')\langle81-h\rangle$. To je isti argument za pare iz različnih slojev, kjer ima vsaka točka največ enega partnerja. Če je X v P, iz formule za $\Sigma$ sledi še

$$19n+36o-9\cdot22\ \le\ \sum_{u\in\Sigma}p\ \le\ 19n+36o.$$

V A so vse te afine točke v vrstici Y. Za vektorje $w=s_2,s_0+s_2,s_0-s_2$ pišemo $K=121[u(w)=0]-40$ in $D'=121[u(w)=0][u\in\Sigma]$. Povprečje K je 0 ali 81, glede na to, ali je vektor neničeln ali ničeln. V veji P zato zahtevamo še

$$90+5\langle K\rangle\le9\langle D'\rangle\le171+4\langle K\rangle.$$

Pri Δ ostane le $\langle K\rangle\ge0$. Vse te neenačbe so potrebni pogoji. Kadar jih določen korak izpusti, s tem poveča množico možnosti.


## 6. Kaj je označen pogled

V sloju s številom točk $n\not\equiv0\pmod3$ je težišče $c=n^{-1}s$. Če izberemo vektor $w$ v petrazsežnem prostoru, v vsaki smeri zapišemo podrez na nivoju $u(c)$ in nato podreza na nivojih $u(c+w),u(c-w)$ v tem vrstnem redu. Če je $u(w)=0$, zapišemo centralni podrez, druga dva po velikosti in zastavico 1. Sicer je zastavica 0. Zamenjava $u$ z $-u$ ne spremeni zapisa. [tagged.py](tagged.py) za vsak dopusten model Y in vsak neničelni vektor w izračuna histogram teh 121 zapisov. Možnost $w=0$ dodamo samo, kadar je dovoljena.

**Pri A** imata X in Z velikosti 42 in 21. Njuni vsoti $s_0,s_2$ sta prosta vektorja, vsak neodvisen od izhodišča v svojem sloju. Vsota $s_0$ ni nič, saj ima v vseh štirih histogramih pri 42 natanko 40 ničelnih projekcij. Y označimo po vrsti z $s_0,s_2,s_0+s_2,s_0-s_2$. Vsakega lahko v sprostitvi obravnavamo posebej. Resnična kapa mora prestati vse štiri pogoje.

Obratno v X poleg urejenega profila hranimo $u(s_2)u(s_0)$ v polju in zastavico $[u(s_2)\ne0]$. Za vsak model X vzamemo vse možne izbire za $s_2$. To je seznam A v [marks42.py](marks42.py).

**Pri B** sta težišči Y in Z dobro definirani. Točka $-c_Y-c_Z$ je točka na prvem sloju. Na X označimo to točko in vektor $s_0$ po istem pravilu za tri nivoje. Ker so v X dovoljene vse izbire točke, je seznam izčrpen. Ni predpostavke, da točka pripada kapi.

**Pri C** so vsa tri težišča definirana. Njihova vsota

$$v=c_X+c_Y+c_Z=-s_0-s_1+s_2$$

je vektor, saj so koeficienti treh točk po seštevku nič v polju, prva koordinata vsote pa je $0+1+2=0$. Če je $v=0$, mora biti $u(v)=0$ na vsaki tabeli. Sicer uporabimo seznam histogramov neničelnih oznak na obeh 41-slojih. V tabeli dobimo oznako neposredno iz treh razlik velikosti, brez izbrane rekonstrukcije točk.

Pri spremembi dviga prečne normale $u\mapsto\pm u+h+ri$ se težišča preoblikujejo kot točke, vsote pri velikostih, deljivih s tri, pa kot vektorji. Pri v se oba dodatka izničita. Enako velja za projekcijo $v$ v sosednji smeri C ob ponovnem branju tabele po stolpcih ali diagonalah. Pogoj je simetričen v enako velikih slojih.

## 7. Kako se preverja potrdilo

Za ustvarjanje uteži smo uporabili linearno optimizacijo. Za dokaz potrebujemo samo naslednjo končno neenačbo. Naj imajo stolpci $E$ povprečje nič in stolpci $L$ nenegativno povprečje. Tabela ima za vsako vrsto oznake $j$ oznako $\ell_j$. Dopustni histogrami $\mathcal H_j$ imajo vsak po 121 pojavitev. Za cele uteži $\alpha,\beta,w_j$ s $\beta\ge0$ preverimo na vsaki dopustni tabeli

$$
d(M)=F_p(M)-\alpha E(M)-\beta L(M)
-\sum_j\left(121w_j(\ell_j)-\min_{h\in\mathcal H_j}\sum_\ell h(\ell)w_j(\ell)\right).
$$

Vsak odšteti oklepaj ima nenegativno povprečje. Zato $p\cdot G\ge\min_M d(M)$. Pri ničelni ceni p zadošča $\min d>0$ za izločitev. Pri ceni $10^8$ na izbranih profilih in nič drugje spodnjo mejo delimo z $10^8$ in zaokrožimo navzgor. Pri končnem skupnem potrdilu je p že v celih enotah. Gornja tabela iz razdelka 1 je izračunana brez zaokroževanja.

Kadar izločimo obliko sloja, se njena prepoved lahko uporabi v vsaki projekciji. Če za vrsto smeri ostane množica parov profilov, mora tudi vsaka sosednja smer te vrste prestati vsaj en par. Za posamezno sosednjo smer izberemo kar najugodnejšo od dovoljenih možnosti. Vrstnega reda ne obrnemo. Noben sklep v tej fazi ne uporablja frekvenc še nedokazanih izločitev.

## 8. Vrstni red izločanja

V [close.py](close.py) so zbrani klici vseh dokaznih korakov. Celoten izpis je v [close.txt](rezultati/close.txt). Vsaka vrstica z izločitvijo vsebuje strogo pozitivno spodnjo mejo pri ničelni ceni. Med vmesnimi primeri z nižjimi mejami je lahko oznaka »bound None« pri izločitvi. To pomeni, da je bil preverjen neposredni certifikat protislovja.

1. [verify.py](verify.py) gre po prvem prisotnem profilu v vrstnem redu A, B, C, D. Pri A izbere vsak par histogramov 42 in 41. Pri B, C, D uporablja vse dopustne histograme velikih slojev. D kot edina vrsta odpade. Pri A v P od 132 ostane 120 parov. Pri A z Δ od 44 ostanejo le H2, H11, H12, H13, H15.
2. [check_flags.py](check_flags.py) izloči teh pet. Za H2 in H13 zadošča oznaka $s_0$ v Y. Za H11 in H12 zadoščajo dodatne neenačbe iz razdelka 5. Pri H15 uporabimo oboje. Od tod sme imeti tudi vsaka sosednja A samo X v P. Vse preostale A pregledamo po histogramu Y s štirimi oznakami iz razdelka 6. Ostanejo indeksi 3, 4, 5, 7, 8, 14.
3. [finish.py](finish.py) najprej uporabi teh šest možnosti za vsako sosednjo A ter dodatno oznako v X. Odpade H7. Nato pregledamo tri histograme za X pri vsakem od petih možnih Y. Ostaneta le para indeksov (1,14) in (2,8). Če v sosednjih A dovolimo samo njiju, dobimo dve protislovji. **A je izločen.**
4. Če manjka tudi B, je pri C vsaka od 44 možnosti za prvi sloj 41 izločena s poljubnim drugim slojem 41. D sam je odpadel že v prvem koraku. Zato je B obvezen.
5. Ob dovoljeni B in izločeni A ima pri C vsak sloj 41 le še možnosti $I=\{1,2,3,4,5,6,7,8,10,13,14,15\}$. Katerikoli od obeh je lahko prvi. Uporaba tega pogoja pri vseh sosednjih C v pogledu B da tabelo spodaj. Tako postane tudi C obvezen.
6. V C pregledamo vseh 78 neurejenih parov iz I z dovoljenimi ponovitvami. Dodamo pet že dokazanih spodnjih mej iz zadnje vrstice tabele. Če za cilj G poznamo spodnjo mejo k, je novi stolpec $F_p-k$ za indikatorsko ceno p. Dvanajst parov preživi. Ločimo $v=0$ od $v\ne0$. Od teh 24 možnosti preživita samo (2,2) z neničelno vsoto in (15,15) z ničelno vsoto. Tudi pri sosednjih C zato zahtevamo, da ustrezata oba podprofila istemu paru, pri (15,15) pa še ničelna projekcija vsote težišč.
7. Pri B je X v P ali vrste Δ. Pri C imamo ravno opisani dve možnosti. Dokaz sklenemo z vsemi štirimi ločitvami iz razdelka 1.

| Izhodišče v 5. koraku | B+C+D | vse z $a\ge41$ | B | C | B+C |
|---|---:|---:|---:|---:|---:|
| B z X v P | 63 | 64 | 15 | 14 | 47 |
| B z X vrste Δ | 66 | 67 | 26 | 21 | 52 |
| veljavno v obeh primerih | 63 | 64 | 15 | 14 | 47 |

Vsi ti pragovi nastopajo pod začasno predpostavko obstoja kape z majhnimi rezi. Po protislovju niso izmerjene frekvence kakšne najdene kape.

## 9. Obseg sklepa in posledici

Klasifikacija 41-kap in enoličnost P sta zunanja vhoda. Primerjave uteži in pregled vseh tabel so končni izračuni. Dokaz pravilnosti preslikave iz kape v ta izračun je matematični del tega zapisa. Preizkus s programom v Pythonu ni formalizacija tega dela.

Ob DVE sledi še kratka posledica za iskanje P103. **Vsaka oddaljena 103-kapa bi bila popolna**, torej ji ni mogoče dodati niti ene točke. Če bi jo lahko razširili na 104, bi ležala v 112-kapi. To nasprotuje največ 83 skupnim točkam. Ekvivalentno mora skozi vsako zunanjo točko take 103-kape potekati vsaj ena sekanta.

Ob [NUJNI103](https://github.com/Freeky7819/vmes-lab/blob/a9ee90642624f5c851c906aa8a18fdcea99eeadb/ros/testi/X-20261219-kape-kompas/astra/NUJNI103.md) bi imela vsaka 268-kapa sedemdimenzionalnega prostora oddaljen šestdimenzionalni rez z natanko 103 točkami. Rez velikosti vsaj 104 bi vseboval 104-točkovno podkapo v 112-kapi in bi zato imel vsaj 104 skupne točke s to 112-kapo. S tem je alternativa 104 odstranjena. Obstoja oddaljene 103-kape s tem nismo odločili.
