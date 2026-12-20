# Kaj o kapi povedo povezave med enojnimi smermi

**Nadaljevanje.** [SEKANTE](SEKANTE.md) z drugimi vhodnimi izreki odpravi tudi vrednosti 35 do 43 pri oddaljenih 103- in 104-kapah. Spodaj je ohranjena prejšnja pot.

## Rezultat

Naj bo X kapa velikosti 103 v F₃⁶. Sekanta skozi p je premica, na kateri sta poleg p dve različni točki X. Če je p v X, je število takih sekant nič.

**Pri vsakem p je število sekant največ 43 ali vsaj 46.** Če se pojavi večja vrednost, je tako središče eno samo. To se zgodi natanko pri bližnjih kapah, torej takih, ki imajo z neko 112-kapo vsaj 84 skupnih točk.

Pri velikosti 104 ima oddaljena kapa prav tako povsod največ 43 sekant. V obeh velikostih smo za eno enoto izboljšali rezultat iz [FAZA](FAZA.md). Za morebitno velikost 269 v sedmih razsežnostih tako po [P103](P103.md) velja naslednja alternativa.

* Obstaja oddaljen 104-rez z največ 43 sekantami v vsakem središču znotraj tega reza.
* Ali pa obstaja vsaj 52 smeri z oddaljenim 103-rezom. V vsakem takem rezu pogoj velja v vseh 729 središčih.

Nobenega obstoja tukaj ne predpostavim. Globalna meja v tej mapi ostaja 270. P103 lahko zdaj izrazimo z vprašanjem, ali ima vsaka 103-kapa središče z vsaj 44 sekantami. Vprašanje ostaja odprto.

## Zakaj prav povezave

Pobudo sem vzel iz pogovora »Podaj mnenje o ideji«, na katerega je opozoril Damjan. Pri valovanju je lahko v nekem trenutku odčitek na mestih nič, vzorec pa ostane na povezavah. V sorodnem [poskusu z razlikami](https://github.com/Freeky7819/vmes-lab/blob/4e9faf8555e8139abfde4a4daff6a72ae3ceda2e/ros/testi/X-20261219-val-iz-razlik/VAL.md) so pomembne navzkrižne meritve. Na kapah je preverljiva trditev te vrste naslednja. Dve točki sta lahko vsaka zase dovoljeni za razširitev iste množice, pri skupni izbiri pa se lahko pojavijo ovire. Tudi pri paru brez neposredne ovire je pomembno, ali ima skupnega soseda. V spodnjem dokazu ni predpostavke o fizikalnem gibanju.

## Od dveh korakov do peterice

Prestavimo p v izhodišče. Pri r pozitivnih sekantah je v X natanko r nasprotnih parov in m=|X|−2r enojnih točk. Naj bo D množica r projektivnih smeri parov, U pa množica enojnih vektorjev. U uporabljamo tudi kot imena njihovih smeri. Nobeni dve od teh točk nimata iste projektivne smeri.

Iz [FAZA](FAZA.md) povzamem geometrijske lastnosti. D je projektivna kapa. Vsako smer iz U lahko posamično dodamo. Na projektivni premici skozi dve smeri x,y iz U sta še smeri x+y in x−y. Prva ne more biti v D, ker sta tam potem na voljo oba predznaka. Druga pomeni oviro in takrat povežemo x ter y s povezavo E. S T označimo vse trojice projektivno kolinearnih smeri iz U.

1. E je brez trikotnikov. Tri ciklične razlike vzdolž trikotnika bi dale tri smeri D z linearno relacijo. Smeri razlik so različne, ker tri različne točke X ne ležijo na isti afini premici.
2. V trojici T ni povezav E. Po spremembi skupnega predznaka in preimenovanju je njena enačba x+y=z, saj x+y+z=0 odpade. Če bi bila smer x−y v D, je to tudi smer x+z, kar je nemogoče. Enako za druga dva para. Na projektivni premici so največ tri enojne smeri, kot je dokazano v FAZA. Dve različni trojici T si torej delita največ eno oglišče.
3. Označimo par s P, če ima v E skupnega soseda. Če imata u,v skupnega soseda w, je u−v razlika dveh predstavnikov D, namreč u−w in v−w. Njuni smeri sta različni. Zato smer u−v ni enojna, saj bi ležala na premici skozi dve točki D. V trojici x+y=z to izključi P pri parih x,z in y,z. **Največ en par trojice T ima oznako P.**

Dovolj je, da izberemo pet oglišč brez povezave E in brez trojice T. Tako dobljenih pet smeri lahko hkrati dodamo v D. S tem so preverjene vse možnosti za premico glede na število točk iz D na njej.

**Končna lema.** Na poljubnih 15 ogliščih s pogoji 1–3 je taka peterica vedno mogoča. Če ima neko oglišče pet sosedov, jih že lahko vzamemo. Med njimi ni povezav, vsak njihov par ima oznako P. Za stopnje od 0 do 4 je priložen izčrpen resolucijski dokaz. Pogoji se ohranijo tudi pri omejitvi na poljubnih 15 izmed več oglišč.

## Uporaba pri 44 in 43 sekantah

Pri r=44 in |X|=103 dobimo 15 enojnih točk. Lema da projektivno kapo velikosti 49. Zdaj uporabimo [izrek Baráta, Edela, Hilla in Stormeja](https://combinatorialpress.com/jcmcc-articles/volume-049/on-complete-caps-in-the-projective-geometries-over-mathbbf_3-ii-new-improvements/), da se vsaka taka kapa v PG(5,3) razširi do 56. Izvirnega računalniškega dokaza nisem ponovil. Dvig z obema predznakoma je afina 112-kapa s središčem prav v p in z vsaj 2·44+5=93 skupnimi točkami z X. Po [PRESEK](PRESEK.md) leži v njej vsaj 102 točk X. Med 56 pari mora biti torej zasedenih vsaj 46 celih parov. To je protislovje za isto središče p.

Pri r=45 velja prejšnji dokaz iz FAZA. Ob bližini obstaja središče s 46 ali več sekantami. Enoličnost da tamkajšnja ocena za dve središči. Pri oddaljeni 104-kapi bi vsaka njena 103-podkapa ostala oddaljena. Če bi bilo pri nekem p vsaj 44 sekant, ohranimo poljubnih 44 parov in še 15 točk. To bi dalo oddaljeno 103-kapo z vsaj 44 sekantami skozi p.

Za fazno vsoto iz FAZA dobimo pri oddaljenih kapah strožjo spodnjo mejo. Pri 103 je to 243·(103−86)=4.131, pri 104 pa 243·(104−86)=4.374. Pri bližnjih 103-kapah je prejšnja zgornja meja za minimum 2.673.

**Naslednja ovira.** Če ima oddaljena kapa pri 103 ali 104 točkah središče s 43 sekantami, ostane m=17 ali 18 enojnih smeri. Po izločitvi poljubnih m−15 izmed njih še vedno najdemo pet smeri, ki skupaj z D tvorijo projektivno 48-kapo. Ta mora biti popolna, torej je ne moremo povečati niti za eno točko. Vsaka taka razširitev bi namreč dala 49-kapo, iz nje pa 112-kapo s presekom vsaj 2·43+5=91. To nasprotuje oddaljenosti.

Različnih takih popolnih 48-kap skozi istih 43 smeri mora biti vsaj m−14, torej vsaj tri oziroma štiri. Če bi jih bilo kvečjemu m−15, iz vsake dodane peterice odstranimo po eno točko. Po potrebi odstranimo še poljubne točke do m−15. Preostalih 15 smeri vseeno da novo peterico. Poleg tega za vsako enojno točko x velja

    stopnja_E(x) + število trojic T skozi x ≥ m−15.

Sicer po odstranitvi x, vseh njegovih sosedov ter še ene druge točke iz vsake trojice skozi x ostane vsaj 15 točk. Iz njih izbrana peterica bi skupaj z x dodala šest smeri.

## Kaj se zgodi pri 14 ogliščih

[Kontrola](kontrole_pet.py) vsebuje ekspliciten abstrakten primer, ki zadošča vsem trem pogojem in blokira vseh 2.002 peteric. Prav toliko enojnih točk ostane pri 102 točkah in 44 sekantah. Zato iz iste leme tam ne sledi izboljšava.

Ta primer ne prihaja iz kape. Zapišimo Xᵢ za vektor na oglišču i. Zaradi skupnega soseda je v štirih njegovih trojicah točno določeno, katera od treh točk je vsota drugih dveh.

    X₀ + X₆ = X₁₃      X₆ + X₇ = X₁₂
    X₇ + X₁₁ = X₁₃     X₁₁ + X₂ = X₁₂

Odštevanje prisili X₀−X₇ = X₇−X₂ = X₁₃−X₁₂. Prve tri različne točke X₀,X₇,X₂ bi ležale na afini premici. Poleg tega je 13 povezana z 12, med 0 in 7 pa ni povezave, čeprav sta razliki enaki. To sta dve neposredni protislovji.

Numerično sem poskusil še dodajanje pogojev za enake razlike. Pri največji stopnji 4 je iskalnik po 17 zaporednih dopolnitvah modela vrnil protislovje, pri največji stopnji 3 je po treh milijonih konfliktov ostal brez sklepa. Iz tega poskusa ne uveljavljam dodatne meje pri 102.

## Kaj preverja računalnik

[pet.py](pet.py) sam sestavi začetno formulo v konjunktivni normalni obliki za vsako največjo stopnjo d od 0 do 4. E in T sta spremenljivki za vsak par oziroma trojico. P je pomožna spremenljivka za par, ki mora biti resnična ob skupnem sosedu. Dejanska relacija skupnih sosedov izpolni vse te zahteve. Prepovemo trikotnike, dva skupna elementa različnih trojic T, povezavo v T in dva para P v T. Za vsako peterico zahtevamo vsaj eno od njenih desetih povezav E ali eno od desetih trojic T.

Za simetrijo izberemo med vsemi preimenovanji leksikografsko največji zapis zgornjega trikotnika matrike E po vrsticah. V prvi vrstici je d enic in nato same ničle. Za i<j je vrstica i brez stolpcev i,j vsaj tolikšna kot vrstica j brez istih stolpcev. Sicer bi zamenjava i,j izboljšala zapis. Najprej se primerjajo vrstice pred i, v katerih se zamenjata stolpca i in j, nato vrstica i. V formuli pomožni bit m sledi enakosti dosedanjih predpon. Pri enaki predponi mora biti u≥v za naslednja bita. Ob u=v mora biti novi m resničen. Če je doslej prišlo do razlike, smemo izbrati m neresničen. To zagotovi veljavno prireditev za kanonično oštevilčenje vsakega morebitnega protiprimera.

### Samostojna overitev

Iz imenika astra zadošča standardna knjižnica Pythona.

    python -I -S -B -X utf8 pet.py
    python -I -S -B -X utf8 kontrole_pet.py

Za iskanje sem uporabil CaDiCaL prek PySAT. Iz zapisa sem odstranil odvečne člene in ohranil posledice v osmih datotekah sled*.xz. Te datoteke skupaj merijo 19.997.452 bajtov. Za vsako stopnjo se razpakirani odseki spojijo po imenu. Nenegativna cela števila so zapisana v skupinah po sedem bitov, od najmanj pomembnih naprej. Visoki bit označuje nadaljevanje. Vsak člen ima trajanje, pozitivne prirastke naraščajočih oznak literalov in zaključni 0. Oznaka 2i pomeni spremenljivko i, oznaka 2i+1 njeno negacijo.

Overitelj za vsak dodani člen privzame negacijo vseh njegovih literalov in z enotsko propagacijo izpelje protislovje. Zato je člen posledica dotedanjih. Dva spremljana literala skrajšata pregled. Trajanje pove, po koliko naslednjih členih lahko pozabimo neenotski člen. Pozabljanje lahko le oslabi nabor razpoložljivih premis. Začetnih členov in enotskih posledic ne pozabimo. Vsaka od petih vej se mora končati s praznim členom.

### Neobvezna hitrejša pot

Pri velikih vejah iskanje ustreznih enotskih posledic v Pythonu traja dolgo. [namig.cpp](namig.cpp) je neobvezna priprava namigov za iste datoteke. Po prevajanju s C++17 lahko na Windows uporabimo

    python -I -S -B -X utf8 hitro_pet.py ./namig.exe

Pri tej različici Python za vsak člen prejme samo zaporedje indeksov že dovoljenih členov. Za vsak par pri združevanju zahteva natanko eno spremenljivko z obema predznakoma. Izbriše jo ter ohrani vse druge literale. Na koncu mora biti izpeljani člen podmnožica trditve v certifikatu. To pomeni, da sledi tudi ta trditev. Zunanja priprava namigov nima pravice potrditi nobenega sklepa. [Izpisi in obseg preizkusov](REZULTATI.md) ločijo oba načina preverjanja.
