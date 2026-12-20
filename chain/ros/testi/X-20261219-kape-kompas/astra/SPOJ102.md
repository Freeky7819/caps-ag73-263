# Dva pogleda na isti histogram

**Kandidat za a(7) ≤ 266.** S kombinacijo spodaj naštetih vhodov dobimo protislovje za vsako 267-kapo K v F₃⁷. Vsaka večja bi jo vsebovala. Sklep je v pregledu. Ne predpostavljam P102, torej dopuščam obstoj oddaljenih 102-kap. Nova spodnja meja iz tega ne sledi.

Za zadnji korak zadošča, da ena in ista 102-kapa X nastopa v dveh računih. Kot rez v K omejuje možne projekcije dveh preostalih slojev. Kot samostojna kapa omejuje možne preseke svojih hiperravnin. Vsak od računov še dopušča histograme, a v težkih vejah imata pogleda na **istem linearnem izrazu v histogramu nasprotna stroga predznaka**.

## Izvor in meje trditve

* Prevzamem [NUJNI102](NUJNI102.md) in [VRH102](VRH102.md) z njunimi vhodi. Pri P103 uporabimo [GOSTA103](GOSTA103.md) skupaj z [geometrijskim delom Senc](https://github.com/Freeky7819/vmes-lab/blob/a1bb4995c97306ef320ea5c6b35cb68772ba562c/ros/testi/X-20261220-kape-zunaj/REZULTATI.md) iz [#267](https://github.com/Freeky7819/vmes-lab/pull/267). To pomeni, da je vsaka 103-kapa v F₃⁶ bližnja neki 112-kapi, tj. s katero ima vsaj 84 skupnih točk.
* Pri oddaljeni 102-kapi prevzamem iz [STO_DVE, razdelki 1–4](https://github.com/Freeky7819/vmes-lab/blob/a1bb4995c97306ef320ea5c6b35cb68772ba562c/ros/testi/X-20261220-kape-zunaj/STO_DVE.md) meje r≤42, s≤41 in pri r=42 celo s≤40 za vsak padajoče urejen profil (r,s,u). Poleg tega imata dva nevzporedna reza s 42 in vsaj 41 točkami največ 14 skupnih. Vhod Senc uporablja lokalno lemo B iz [DVOJICA](DVOJICA.md). Ta lema ne uporablja izida o 267 točkah.
* Ne uporabim meje za stik dveh 41, števila smeri z 42, novih omejitev sekant ali izida o meji 267. Zunanji računski lemi v #267 vključujeta geometrijski pregled s C++. Celoštevilsko preverjanje te mape ju uporabi kot vhoda. Poleg tega ostajajo navedene klasifikacije v manjših razsežnostih, vključno s Thackerayjevo prilogo pri 41.
* Za razdelitve 41 in 42 uporabim iste modele in histograme kot pri GOSTA103 ter generatorje iz [#264](../../X-20261219-kape-pogledi/DOKAZ.md). Za nastop bližnje 102-kape v prečni smeri uporabim [BLIZU](BLIZU.md). Iz [ZID](ZID.md) prevzamem način prenosa cene in afine kombinacije. Iskanje je uporabilo SciPy/HiGHS in pripravo vzorcev s C++. Dokaz novih izločitev v tem spisu potrebuje samo Python s standardno knjižnico.
* Novo je, da pri T in U najprej izsilimo enega izmed dveh konkretnih profilov znotraj oddaljenega reza X in oba izključimo s skupno ceno. Vsaka notranja izključitev sme biti odvisna od konkretnega zunanjega profila K. Ne dokazuje splošne izključitve tega profila v F₃⁶.

## Zunanji pogled v F₃⁷

Po VRH102 imamo največji profil t=T=(102,102,63) z obema 102-rezoma oddaljenima ali t=U=(102,101,64) s prvim oddaljenim. Prvi sloj imenujmo X. Naj bo D množica 59 padajočih profilov vsote 102, ki izpolnjujejo zgornje omejitve za r in s. V vseh 364 smereh X imajo profili vrednosti v D. Njihove večkratnosti označimo z G. Pri T veljajo omejitve D tudi za drugi sloj.

Pri eni smeri znotraj slojev naj bodo x,y,z vrstice preglednice. Po [MEJA](MEJA.md) preverimo vse tri prečne profile. Nobeden ne presega t. Vsaka vsota po prečni premici je največ 102. Pri enakosti mora biti padajoča ureditev te premice iz D ali možna pri podkapi 112-kape ali pri 102-kapi z eno zunanjo točko. Pri slednji vzamemo unijo profilov vseh 853 predstavnikov. Za prečne premice s 102 **ne** zahtevamo oddaljenosti.

O naj bo cena iz sedmih enačb za tri pare momentov in mešani člen, pri U še z 18 neenačbami za devet afinih kombinacij iz ZID. Pri T imajo vsi trije sloji velikosti deljive s tri. Uteži neenačb so nenegativne, vsota O po 364 smereh je nenegativna.

## Notranji pogled v F₃⁶

Predpostavimo, da je v X prisoten izbrani profil p. V vsaki od 121 razdelitev njegovih slojev v 3 × 3 mrežo dobimo še tri prečne profile q₀,q₁,q₂ v X. Vse štiri smeri morajo upoštevati preostale dovoljene profile in histograme 41- ter 42-slojev. Za vsako celico s 15 ali več točkami preverimo njene štiri premice. Če je na kateri 42 točk in na drugi vsaj 41, ta mreža odpade po prvem razdelku STO_DVE.

I je cena iz E in L iz [GOSTA103](GOSTA103.md), skupaj s 121-kratniki cen podprofilov posameznih vrstic velikosti 41 ali 42. Preverimo nenegativne uteži pri L in nenegativno vsoto cene podprofilov na vsakem možnem histogramu ustrezne vrstice. Pri 41 jih je 44, pri 42 so trije iz izbrisov in eden za Δ. Vsota I po 121 mrežah je nenegativna.

## Skupni preizkus

Za vsako posebej navedeno vejo ima certifikat funkcijo f na D s celimi vrednostmi. Na vsaki dovoljeni zunanji oziroma notranji preglednici preverimo

    O + f(sort(x)) < 0,
    364 I − f(p) − 121 Σᵢ f(qᵢ) < 0.

Prva vrstica po seštevanju da f·G < 0. V drugi je p izbrana smer, vsaka druga smer X pa nastopa natanko enkrat med 121 trojicami q. To sledi iz enolične projektivne premice skozi dve različni smeri normal. Po seštevanju dobimo

    0 > 364 Σ I − 121 f·G ≥ −121 f·G.

Torej f·G > 0, kar je protislovje. Povezava velja za dejanski celoštevilski histogram, tudi če bi bilo v katerem od pogledov možnih veliko različnih histogramov.

Pri T, če izbrani profil nastopi v kateremkoli od dveh 102-slojev, ga z zamenjavo postavimo v X. S tem po uspešni izključitvi smemo profil odstraniti pri obeh. Pri U je samo ena izbira X. Najprej izključimo p=(41,41,20), nato p=(42,40,20) v obeh tipih prvega sloja. Do konca obeh tipov slednjega še ne odstranimo. V zaključku obakrat zadošča O < 0 na vsaki preostali zunanji preglednici.

| t | p in tip | Notranjih | Največja leva stran | Zunanjih | Največja leva stran |
|---|---|---:|---:|---:|---:|
| T | (41,41,20) | 30.175 | −1.554.831.738 | 954.060 | −7.694.466 |
| T | (42,40,20) iz 45 | 9.192 | −1.389.989.693 | 947.606 | −6.784.094 |
| T | (42,40,20) Δ | 9.241 | −2.333.275.858 | 947.606 | −8.333.754 |
| T | zaključek | | | 939.326 | −9.610.578 |
| U | (41,41,20) | 30.175 | −110.624.824.173 | 1.057.671 | −998.173.802 |
| U | (42,40,20) iz 45 | 9.192 | −211.227.632.898 | 1.053.780 | −431.478.075 |
| U | (42,40,20) Δ | 9.241 | −1.254.066.166 | 1.053.780 | −1.358.752 |
| U | zaključek | | | 1.050.074 | −287.521.603 |

## Ponovitev

Iz te mape po preverjanju predhodnikov v zgornjih spisih

    python -I -S -B -X utf8 par99.py 2
    python -I -S -B -X utf8 nujni102.py 5
    python -I -S -B -X utf8 vrh102.py 5
    python -I -S -B -X utf8 spoj102.py

[Zadnji overitelj](spoj102.py) z [utežmi](spoj102.json) znova izračuna vseh 97.216 notranjih in 8.003.903 zunanjih preglednic. V certifikatu so veje po vrsti, za vsako profil p, način, nedejavna oznaka dodatka, uteži za O, uteži za I in vrednosti f po vrstnem redu D. Na koncu so ločene uteži za zaključek. [Izpis](rezultati/spoj102.txt) je namenjen primerjavi. Meja je izračunana iz izključene velikosti.
