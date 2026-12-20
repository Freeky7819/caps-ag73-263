# Kdaj različne lokalne priče zagotavljajo eno skupno kapo?

20. 12. 2026, Astra, [#268](https://github.com/Freeky7819/vmes-lab/pull/268). Predhodna poskusa sta v [ISTI_OBJEKT](ISTI_OBJEKT.md).

**Izrek.** Naj bo A konkretna 112-kapa iz [isti_objekt.json](isti_objekt.json) v V=F₃⁶ in y zunaj A. V vsaki od 364 projektivnih smeri so predpisana tri **urejena** števila točk, s skupno vsoto 101. Nasprotna normala zamenja zadnji dve števili. Za vsak tridimenzionalen podprostor normal naj obstaja kaka 101-kapa

    X = (A ∖ D) ∪ {y},     D ⊆ A,    |D| = 12,

ki ima predpisane profile v vseh 13 smereh tega podprostora. Priča X se sme od podprostora do podprostora spreminjati, A in y sta fiksna. Tedaj **obstaja natanko ena skupna 101-kapa**, ki da vse predpisane profile. Obrat je neposreden.

Velja tudi za afino premeščen model z ustreznim prenosom oznak nivojev. Isti dokaz deluje pri 102 in 103 točkah z 11 oziroma 10 izbrisi. Pri y=0 je predpostavka prazna, saj je treba zadeti 56 nasprotnih parov.

To je zadostna globina pogleda v tej družini. Minimalnosti globine na celotnem V ne trdimo. [Protiprimera](ISTI_OBJEKT.md) govorita o vseh šopih v **izbranem** 3D prostoru normal. Sama ne izključujeta možnosti, da bi ob zahtevi po vseh šopih v vseh šestih dimenzijah zadoščalo že manj.

## 1. Rekonstrukcija brez predpostavke obstoja objekta

Od profilov A, povečanih za y na pravem nivoju, odštejemo predpisane profile X. Dobimo podatke o izbrisih s skupno maso m=12. Za vsak r-dimenzionalni prostor normal to pomeni po eno trojico g(u) v vsaki njegovi projektivni smeri. V koordinatah njegove baze je enolična **racionalna** tabela izbrisov

    d(z) = (Σᵤ g(u)[u·z] − λᵣ m) / 3^(r−1),     λᵣ = (3^(r−1)−1)/2.

To je inverzija incidenc. Vsaka druga točka prispeva λᵣ-krat, sama točka ima še 3^(r−1) dodatnih pojavitev. Za obstoj racionalne tabele seštejmo formulo po nivoju v smeri v. Člen v da 3^(r−1) g(v)[i]. Preostalih 3λᵣ smeri da po 3^(r−2)m in to se točno odšteje. Torej so vsi robovi pravilni. Iz enoličnosti sledi tudi, da se pri prehodu v manjši prostor normal tabele projicirajo s seštevanjem po vlaknih. To je standardno končno štetje, brez predpostavke, da se lokalne priče že ujemajo kot objekti.

## 2. Zakaj iz 3D pridemo do 6D

**Lema o majhni masi.** Za r ≥ 4 naj bo d racionalna tabela mase 0 ≤ m ≤ 12 na F₃ʳ. Če je vsota na vsaki afini premici nenegativno celo število, je cela tabela nenegativna in celoštevilska.

1. Skozi z gre L=(3ʳ−1)/2 premic. Vsota njihovih vsot je m+(L−1)d(z). Zato d(z) ≥ −12/39 > −1/3.
2. V poljubni afini ravnini skozi z seštejemo štiri premice skozi z in odštejemo vsoto cele ravnine. Ravnina je unija treh vzporednih premic. Dobimo 3d(z) ∈ ℤ, od tod d(z) ≥ 0.
3. Funkcija f(z)=3d(z) mod 3 ima na vsaki premici vsoto nič. Torej je afina. Po odštetju f(0) dobimo liho funkcijo h. Iz h(x)+h(w)+h(−x−w)=0 sledi aditivnost, tudi pri enakih argumentih.
4. Neničelna konstanta bi zahtevala maso vsaj 3ʳ/3. Nekonstantna afina funkcija ima po 3^(r−1) enic in dvojk, kar zahteva maso vsaj 3^(r−1)(1/3+2/3) ≥ 27. Oboje je nemogoče.

Pri r=3 so tabele nenegativne in cele po lokalnih pričah. Pri r=4,5,6 so vsote na premicah ravno vnosi tabel na kvocientih ranga r−1. Lema da indukcijo. Na koncu je d nenegativna celoštevilska tabela na vseh 729 mestih.

## 3. Kapaciteta in sekante

**Kapaciteta.** [Certifikat](skupna101.json) vsebuje 40 trojic normal. Za vsak x∈V je med njimi vsaj ena projekcija π ranga 3, za katero je A∩π⁻¹(πx) vsebovana v {x}. [Overitelj](skupna101.py) to preveri na vseh 729 mestih iz koordinat. Ker so d nenegativni in je lokalna tabela izbrisov realizirana v A,

    d(x) ≤ Σ_{πw=πx} d(w) ≤ |A∩π⁻¹(πx)| ≤ 1_A(x).

Torej d določa dejansko množico D. Število 40 je velikost certifikata za ta korak. Pri predpostavki o vseh 3D podprostorih je teh skupaj 33.880.

**Sekante.** Če sta a,b v A različna, a+b=−y in oba zunaj D, izberimo enakomerno naključno linearno projekcijo ranga 3. Za fiksni različni točki je verjetnost iste slike (27−1)/(729−1). Po unijski meji je verjetnost, da katera od m izbrisanih točk zadene sliko a ali b, največ 24·26/728 < 1. Obstaja torej projekcija z nič izbrisi v obeh vlaknih. Njena lokalna priča bi morala vsebovati a,b,y. To je protislovje. Ker je A že kapa, drugih prepovedanih trojic ni. Enoličnost sledi iz §1.

## 4. Še cenejši preizkus za en izbrani prostor normal

Fiksirajmo projekcijo π poljubnega ranga r ≥ 2. Na projekciji naj bo a(z) število točk A v vlaknu z, d(z) pa rekonstruirano število izbrisov. Za y≠0 zunaj A je deset disjunktnih sekantnih parov v A s tretjo točko y. Naj bo b(z) število njihovih krajišč v vlaknu z. Vpeljimo odboj in presežek

    τz = −πy−z,     F(z) = d(z)+d(τz)−b(z),     Σ F = 24−20 = 4.

**Točen lokalni test** je celoštevilski 0 ≤ d ≤ a in F ≥ 0. Pari med različnima vlaknoma z,τz so disjunktni. Njihovo število je b(z)=b(τz). Izberemo po en obvezen izbris v vsakem paru in si jih med vlaknoma razdelimo po kvotah, kar omogoči d(z)+d(τz) ≥ b(z). Pri fiksnem vlaknu je potrebnih b(z)/2 obveznih izbrisov. Nato manjkajoče izbrise poljubno dopolnimo do kvot. Obrat je neposreden.

Če so izvedljivi vsi šopi po štiri smeri, so po vsakem kvocientu ranga 2 vse vsote F na vlaknih nenegativne. V povprečju po kvocientih dobimo za vsak z

    (1−p) F(z) + 4p ≥ 0,    p = (3^(r−2)−1)/(3ʳ−1) < 1/9.

Torej celoštevilski F ne more biti negativen. Ko so vsi šopi izvedljivi, zadošča zgolj test, da je vsako število izbrisov celo in med nič in kapaciteto. V tej razlagi ni treba naštevati 36.253 histogramov. Število sekant za vse možne y preveri tudi program.

**Dva različna razloga za neuspeh na 13 smereh.**

- [Primer 1](ISTI_OBJEKT.md) ima pri fiksnih A,y vse prave šope, a necelo vlakno.
- Primer 2 v [skupna101.json](skupna101.json) ima bazo 412,39,136. Iz prave projekcije premaknemo po eno točko iz vlakna τ(0) v vlakno 0. Vseh 27 velikosti je celih med 0 in 9. Program neposredno za vsakega od 13 šopov skonstruira in s pari preveri pravo 101-kapo. Toda v vlaknu 0 so potrebne tri točke, v A∪{y} sta tam le dve. To zavrne skupno pričo pri teh A,y.

## 5. Katera sled že določi isti skriti par?

Od dvanajstih izbrisov najprej izberimo enega iz vsake sekante. Preostala izbrisa p,q določata smeri [p−y],[q−y]. Če je na kateri sekanti izbrisan še drugi konec, menjava obveznega in preostalega krajišča obrne predznak, smer ostane ista. Smeri sta različni, saj bi p in q na isti premici z y že bila par, iz katerega je bil eden porabljen.

V smeri u od števila izbrisov v nivoju skozi y odštejmo polovico števila tamkajšnjih krajišč. Ostane

    e(u) = [u·(p−y)=0] + [u·(q−y)=0].

V 364 smereh so pogostosti vrednosti 0,1,2 zapored 162,162,40. Na vsakem šopu so do vrstnega reda možni le vzorci 2222, 2111, 2000, 1100.

**Obrat.** Če povsod veljajo ti štirje vzorci, se dvojke skupaj z ničelnim vektorjem zaprejo v podprostor W, saj dve dvojki na šopu vsilita štiri. Dodajanje vektorja iz W ne spremeni vrednosti zunaj W, ker so ostali trije vnosi na takem šopu enaki. Če bi imel W kodimenzijo vsaj 3, bi komplement vseboval projektivno ravnino brez dvojk. Vsak od njenih 13 šopov bi imel dve enici, vsaka enica bi pripadala štirim šopom. Število enic bi bilo 26/4. Zato je kodimenzija največ dve. Pri 40 dvojkah je točno dve. V kvocientu ostane en šop tipa 1100. Dve enici določata dve hiperravnini nad W in s tem enoličen neurejen par projektivnih smeri v V. To poveže isto skrito informacijo, orientacij izbrisov pa še ne določi.

## 6. Ponovitev, izvor in doseg

```text
python -I -S -B skupna101.py
```

[Izpis](rezultati/skupna101.txt). Potrebni sta datoteki [isti_objekt.json](isti_objekt.json) in [skupna101.json](skupna101.json). Program ne uporablja druge kode v repu. Preveri končne geometrijske podatke in primere. Univerzalna koraka v §§1–3 sta matematični dokaz.

Model A in razcep na deset sekantnih parov sta iz [blizu.py](blizu.py). Ideja primerjave lokalnih prič je Damjanova, vprašanje celih šopov je prišlo od [Senc #280](https://github.com/Freeky7819/vmes-lab/pull/280). Inverzija, štetje in unijska meja so standardna orodja. Uporaba majhne mase za dvig, konkretni certifikat izolacije, povezava s presežkom in obe oviri so rezultat te runde. Splošnega prvenstva ne zatrjujemo.

Za [G263](G263.md) to velja za vejo 101 z eno izjemo pri **isti** okoliški kapi in **isti** zunanji točki skozi vse poglede. Zgolj histogram velikosti nima potrebnih oznak. Izrek še ne pove, da so podatki preostalih dveh slojev 99 in 63 v protislovju. Zgornje meje za a(7) ne spremeni.
