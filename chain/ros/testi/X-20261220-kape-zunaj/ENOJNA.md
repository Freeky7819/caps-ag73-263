# Največ 34 dvojnih vlaken v oddaljeni 102-kapi

Raziskovalno nadaljevanje po predregistraciji. Uporabimo [STO_DVE](STO_DVE.md) in razdelek 4 iz [DVE41](DVE41.md) z njunimi vhodi. Za samo mejo 34 zadošča, da ima 102-kapa v F₃⁶ vsak hiperravninski rez velik največ 42 in v vseh smereh skupaj največ enega velikosti vsaj 41.

**V vsaki smeri e≠0 je največ 34 premic, ki vsebujejo po dve točki te kape.** Za dokaz ne potrebujemo ocene 37 iz [VLAKNA](VLAKNA.md).

## Dve množici v isti projekciji

V kvocientu F₃⁵ po e naj bo D množica dvojnih vlaken in F množica enojnih. Označimo velikosti z d in f=102−2d. Skozi dve različni točki D tretja točka ne more biti niti v D niti v F. V koordinati vzdolž e namreč vsota poljubnih dveh podmnožic velikosti dve pokrije vso F₃. Sledi, da je D kapa in da D+D zgreši −F. Pri enakih seštevancih zadnje velja zaradi disjunktnosti. Tako je d≤45.

V vsaki od 121 projektivnih smeri nad kvocientom izmerimo trojici p,q za D,F. Ker je D kapa, je vsak člen p največ 20. V izvorni kapi dobimo profil x=2p+q na hiperravninah vzporednih z e. Zato je max x≤42, največ en člen x doseže 41, v vseh 121 smereh skupaj pa se to zgodi največ enkrat.

## Pet vsot in dve neenačbi

Uporabimo v,h iz [MEJA](../X-20261219-kape-kompas/astra/MEJA.md). Po vseh 121 smereh velja

    Σ v(p) = d(243−d)/2             Σ h(p) = d(243−d²)
    Σ v(q) = f(243−f)/2             Σ h(q) ≥ f(243−f²)
    Σ (3 Σᵢ pᵢ qᵢ − df) = −df
    Σ (3 Σᵢⱼ pᵢ pⱼ q₋ᵢ₋ⱼ − d²f) = −d²f.

Za neničeln vektor je 40 od 121 odčitkov nič, za ničelnega vseh 121. Zato ima 3·[odčitek=0]−1 po vseh smereh vsoto −1 ali 242. Za mešani vsoti gledamo najprej razlike D−F in nato vsote D+D+F, ki nikoli niso ničelne. Za v štejemo razlike v isti množici in delimo z dve. Ker h(p)=3 Σᵢⱼ pᵢ pⱼ p₋ᵢ₋ⱼ−d³, pri h štejemo urejene trojice z ničelno vsoto. V D so take samo konstantne trojice. V F jih je lahko več, zato za F uporabimo neenačbo.

Za vsako trojico p v padajočem vrstnem redu in vse q upoštevamo zgornje pogoje za x. Od vsakega od petih izrazov z enakostjo in od izraza za h(q) po množenju s 121 odštejemo navedeno desno stran. Na koncu dodamo 1−121·[max x≥41]. Vrstni red koordinat je v(p), h(p), v(q), razlike, mešane trojice, h(q), omejitev za 41.

[enojna.py](enojna.py) preveri eno vrstico uteži za **vseh enajst vrednosti d od 35 do 45**. Zadnji uteži sta nenegativni. Na vsaki dovoljeni dvojici p,q je cena strogo negativna, največ −44.694.440.839. To nasprotuje nenegativnemu povprečju.

    python -I -S -B -X utf8 enojna.py

Za uporabo v višji razsežnosti dobimo v primeru e≠0

    Σ v(x) = 7191 + 243d ≤ 15.453,

kjer gre vsota po 121 normalah pravokotnih na e. To je neposredno štetje enakih projekcij na kvocientu kot v VLAKNA.

## Največ 46 smeri (40,40,22) ob neničelni vsoti

Naj bo vsota točk oddaljene 102-kape neničelna in vzemimo to vsoto za e. Pri normalah u s projekcijo u·e=0 imajo vsi trije členi x isti ostanek po modulu 3. To sta natanko pogoja x₁−x₂=0 in x₀+x₁+x₂=0 v F₃. Profil (40,40,22) se pojavlja samo med temi 121 normalami.

Pri vseh d od 0 do 34 ponovimo izračun s pogojem na ostanke in dodamo koordinato 121·[x ima dva člena 40]−47. Če bi bilo teh smeri vsaj 47, bi bilo njeno povprečje nenegativno. Druga vrstica uteži P40 na vseh 89.385 parih da največ −12.734.449.166. To izključi 47 ali več smeri tega profila. Urejenost p je dovoljena v obeh pregledih, saj je vsaka permutacija treh nivojev afina.
