# Eno lice namesto seznama 41-kap

To je prvi korak nadaljevanja. Oznake in izreki so iz [POROCILO.md](POROCILO.md) in [MEJA.md](MEJA.md). Vse v tem koraku se ponovi z `python -I -S -B -X utf8 spomin.py 6`. Certifikat [lice.json](lice.json) vsebuje predstavnike v šestnajstiškem zapisu in pet kontrolnih števil za vsakega. Overitelj ponovno izvede razvrstitev in celotno iskanje.

## Trditev o vsotah

V F₃⁵ naj bo P polna 45-kapa in A dobljena z izbrisom d ≤ 2 njenih točk. V B naj bo 18-kapa Y v neki štirirazsežni afini ravnini. Nobena točka B naj ne bo tretja točka premice skozi dve različni točki Y. Naj velja še

    (A+B) ∩ (−C) = ∅,       |C| ≥ 18+d,       |B|+|C| ≥ 59+d.

Tedaj je **B ⊆ v−P** za neki v. Poleg tega je zunaj A+Y največ 42 mest. C je lahko poljubna množica. Za B je zahtevana le navedena omejitev glede na Y. Ekvivalentno, če B ni v takem premiku, prvi dve zahtevi v prikazu dasta |A|+|B|+|C| ≤ 103.

Za kape v F₃⁶ dobimo naslednjo posledico. Če A,B,C tvorijo tri vzporedne sloje, jih lahko v skupnih koordinatah zapišemo po zgornji konvenciji. Množica S manjkajočih razlik P je simetrična 22-kapa, kar preveri stars.standard. Trojica P, v−P, −v+S tvori 112-kapo M. Vseh 22 mest v+S je zunaj A+Y. Ker je −C zunaj A+Y, je največ 42−22=20 točk zunaj M. Pri skupni velikosti vsaj 104 to pomeni presek vsaj 84. Po [PRESEK](PRESEK.md) so vse točke v M. V posebnem primeru |B|=41 je že |A|+|B| ≥ 84. Takrat je celo vsak naslov zunaj v+S pokrit z A+B, saj se od devetih disjunktnih predstavitev izgubi največ šest.

## Zakaj to zapre H3

V šestih razsežnostih vzemimo 104-kapo brez dopolnitve. V poljubni smeri uredimo velikosti a ≥ b ≥ c. Po delu C v [MEJA](MEJA.md) velja b ≤ 41. Če je a ≥ 43, je A po [F, izrek 6.3] podmnožica polne P, torej je c ≥ 18+d pri d=45−a. Enako velja za b. Iz trditve o vsotah, uporabljene enkrat za B in enkrat za C, sledi, da **v nobenem od preostalih dveh slojev ni štirirazsežnega reza velikosti 18 ali več**.

Če bi bil b=41, upoštevajmo [Thackerayjev izrek 6.3 in tabelo 2](https://arxiv.org/pdf/2206.09719#page=18). Pri Δ brez točke je ostal vsaj 19-rez. Primer (20,20,1), vseh devet imenovanih kap in zadnja možnost s skupno kocko vsebujejo vsaj 18-rez. Preostane le 45-kapa brez štirih točk, kar z A da dve podmnožici polnih 45-kap s skupaj največ šest izbrisi. Po delu A v MEJA.md je pri c=18+d dovolj mest le pri zrcalnem paru. Tudi ta daje dopolnitev. To dokazuje H3. Za uporabo samega H3 torej ne potrebujemo niti PRESEK niti naštevanja priloge o 41-kapah.

Za NC105 z a ≥ 43 prenesemo prepoved 18-reza z izbrisom ene točke v nasprotnem manjšem sloju. Vsaka taka 104-podkapa je še NC po desetih disjunktnih sekantah skozi zunanjo točko. Pri prenosu ni potrebno, da se ohrani urejenost obeh manjših slojev.

## Popolnost pregleda

1. **Vse 18-kape.** V lice18.py z dodajanjem točk po naraščajoči številki in prepovedjo tretje točke po vsaki izbiri dobimo vse 7-, 8- in 9-kape skozi nič v F₃³ in preverimo, da desete točke ni mogoče doseči. Odpravimo premike. Iz kriterija dveh momentov v MEJA.md za 18 v F₃⁴ dobimo eno od vzporednih razdelitev (9,9,0), (9,8,1), (9,7,2), (8,8,2), (8,7,3). Prvi sloj smemo še normirati z obrnljivimi linearnimi generatorji. Drugi sloj pregledamo v vseh orientacijah do premika. Premika prvih dveh slojev sta neodvisna, saj sta vrednosti afine funkcije na dveh različnih višinah poljubni. Za tretji sloj preverimo vse podmnožice negativa komplementa vsote in izločimo premice.
2. **Od 1.666 postavitev do 20 tipov.** Enak histogram števil sekant skozi točke je le filter. Pri vsakem zlitju funkcija transforms poišče dejansko afino preslikavo. Izbere izvor in štiri neodvisne razlike, slike petih točk uskladi po številih sekant in razlik ter preveri vseh 18 slik. Vsaka 18-kapa razpenja ves prostor, ker v treh razsežnostih ni niti desetke. Za pokritje zadostuje, da vsako zlitje velja. Povsem enak argument deluje v primeru, da bi se kakšna orbita razdelila na več seznamov.
3. **Vse skupne lege.** Fiksiramo model P iz stars.py po enoličnosti 45-kape. Pri Y smemo pozabiti premik, saj se B premakne skupaj z Y in −C v isto smer. Za 720 linearnih delov G preverimo, da preslikajo P v premik P in da so zaprti za kompozicijo. Slike štirih baznih vektorjev izbiramo po orbitah stabilizatorja dotlej izbranih vektorjev, vselej izven razpona. Tako za vsak tip dobimo 4.077.216 linearnih injekcij do G. Na izvorni strani izberemo par baznih vektorjev z veliko orbito pod simetrijami Y. Preverimo le injekcije, kjer je številka G-orbite njunih slik najmanjša med dobljenimi s temi simetrijami. Minimum v vsaki dvojni orbiti je dosežen in se pri delovanju G ne spremeni. Izenačenja obdržimo.
4. **Prvi filter za izbrise.** Vsaka vsota p+y s tremi ali več predstavitvami ostane. Naj bo h prvotno število prostih mest, sₚ število enkratnih vsot na p in kₚᵩ število dvakratnih z obema krajiščema p,q na strani P. Z dvema izbrisoma sprostimo natanko sₚ+sᵩ+kₚᵩ mest. Velja kₚᵩ ≤ največja večkratnost neničelne urejene razlike Y. Funkcija screen uporablja najprej to zgornjo mejo in največji s, nato sprotno štetje k. Izpusti krajišče le, če niti z najboljšim partnerjem in največjim k ne more doseči 20. Posebej upošteva praga 18 brez izbrisa in 19 z enim izbrisom. Funkcija cases pri ohranjenih legah neposredno izračuna vse dopustne maske H komplementa A+Y za nič, en ali dva izbrisa.
5. **Povratni vpliv.** V dani veji vodimo nadmnožici L za B in H za −C. Začnemo z L brez tretjih točk sekant Y. Naj bo t=18+d in e=|H|−t. Potrebujemo vsaj 41−e točk B. Vsak b izbriše množico Rᵦ=H∩(A+b), zato ga ob |Rᵦ|>e zavržemo. Če ne ostane dovolj kandidatov, veja odpade. Sicer izberemo b z največjo izgubo. Pri vključitvi takoj odstranimo Rᵦ iz H in ponovno filtriramo. Izbrani b nato ne stane nič. Pri izključitvi odstranimo b iz L. Ko so vse izgube nič, mora biti ves preostali L v nekem v−P. To neposredno preverimo za vseh 45 možnih v iz ene točke Y. V vsakem takem listu je torej pokrita vsaka morebitna izbira B. Mejo 42 preverimo ob vstopu v rekurzijo, kjer še imamo prvotni H.

[Končni izpis](rezultati/spomin.txt) šteje 15.625.311 leg po obeh simetrijah, 269.942 po prvem filtru, 18.724 začetkov povratnega pregleda, 23.013.307 vozlišč in 57.985 zrcalnih listov. Listi se lahko ponavljajo. To ni štetje kap.

## Izvor

Trije profili H3 so v [R] že obravnavani v nc104_seeds, ONE_OUTSIDE_REVIEW in TWO_OUTSIDE_REVIEW. Iz [I] sem v prvi fazi prevzel idejo skupnega 19-reza. Tukaj je drugačen korak hkratna obravnava vseh 18-kap in spreminjajočega se proračuna na drugi strani istega grafa vsot. Ta korak velja za širši razred množic od parov klasificiranih kap. Ne zatrjujem prednosti pred vsemi morebitnimi različicami teh projektov.
