# Izključitev velikosti 270 ob dopolnitvi pri 104

**Kandidat za a(7) ≤ 269.** To je korak pod prejšnjo lokalno mejo 270. Odvisen je od klasifikacijskih vhodov v manjših razsežnostih, vključno s Thackerayjevo prilogo, ter od novega dokaza dopolnitve pri 104. Gre za računski dokaz za pregled. Svetovne prednosti ne uveljavljam. P103 ni predpostavka.

## Kaj je prevzeto

1. Iz [DVE](DVE.md) in [ZNAK103](ZNAK103.md) v [#262](https://github.com/Freeky7819/vmes-lab/pull/262) uporabim, da ima oddaljena 104-kapa v F₃⁶ vse petrazsežne profile (r,s,u) v padajočem redu z r≤42 in s≤41. Oddaljena pomeni presek do 83 z vsako 112-kapo v njenem prostoru. Za oddaljeno 103-kapo uporabim samo s≤41 in ob r≥43 še s≤40. Dodatka s #263 ne uporabim.
2. [Skupna sled, #264](../../X-20261219-kape-pogledi/DOKAZ.md) izključi vsako 104-kapo s prvima dvema omejitvama za 104. Skupaj s [PRESEK](PRESEK.md) to pomeni, da je vsaka 104-kapa v F₃⁶ v 112-kapi. Pri večjih velikostih izberemo 104 točke. Že njihov presek s tako 112-kapo je vsaj 84. Po PRESEK je v isti 112-kapi celotna kapa.
3. Za bližnje 103-kape uporabim [PRESEK](PRESEK.md) in [PRISILA](PRISILA.md). Pri dveh bližnjih slojih uporabim meje za luknje iz [RAZMIK](RAZMIK.md) in [PARI](PARI.md). Maksimalnost in enoličnost 112-kape ter druge uporabljene klasifikacije so opisane pri teh rezultatih, v [MEJA](MEJA.md) in [DOPOLNITEV](DOPOLNITEV.md).
4. V tej rundi sem iz main ponovno zagnal close.py in audit.py iz #264 s parametri -I -S -B -X utf8. Kontrolna izpisa [close](rezultati/ponovitev264.txt) in [audit](rezultati/audit264.txt) sta enaka shranjenima. Pregledal sem zlasti formule za sekante in oznake ter prenos štetja pri B in C. To je ponovitev z vpogledom v izvirni dokaz. Ostaja potreba po neodvisni recenziji celotne verige.

## Novi korak in overitev

V mapi astra zadošča za novi del

    python -I -S -B -X utf8 prehod.py 5

Pet je izbirno število procesov. [Overitelj](prehod.py) iz [certifikata](prehod.json) obnovi vse veje in izračuna mejo. Uporablja samo standardno knjižnico in cela števila. Iskanje je uporabilo vzorce matrik, dodajanje kršenih omejitev, SciPy/HiGHS in za pohitritev C++. Overitelj ne bere vzorcev, kode iskanja ali shranjenega izpisa.

Predpostavimo 270 točk v F₃⁷. Po 1.093 smereh je za profil p=(a,b,c) in N=270

    V(p) = a²+b²+c²−ab−bc−ca,     ∑V = N(2187−N)/2,
    H(p) = (3a−N)(3b−N)(3c−N),    ∑H = N(2187−N²).

To sta enačbi iz MEJA. Uravnotežen profil (90,90,90) prispeva dvakrat nič. Ker je ∑V pozitiven, vsaj en profil z V>0 izpolni H·∑V ≤ V·∑H. To imenujemo kritični profil. Med 397 padajočimi profili do 112 jih je 79. Obravnavamo prvega prisotnega po padajočem leksikografskem vrstnem redu **med kritičnimi**. Nekritičnih večjih profilov s tem nismo prepovedali.

Če je b≥103 in sta oba velika sloja bližnja, ima vsak vse točke z izjemo kvečjemu ene pri 103 v neki 112-kapi. Skupno število izbrisov iz teh dveh 112-kap je d=224−a−b+[a=103]+[b=103]≤20. V komplementu vsote ostane po zgornjih virih največ 27 mest pri d≤16 oziroma 40,45,50,56 pri d=17,18,19,20. Funkcija init preveri, da je za vsak ustrezni profil to manj od c. A v tem komplementu mora biti negativ tretjega sloja. Zato b≥104 ni mogoče. Pri b=103 mora biti vsaj eden od velikih slojev oddaljen in je velik 103. Pri izenačenju prvih dveh ga postavimo na drugo mesto.

Po odstranitvi 45 kritičnih profilov z b≥104 ostane 34 možnosti. Le pri (103,103,64) in (103,102,65) ločimo še tri tipe prvega sloja, skupaj torej 38 vej. V [meja.py](meja.py) in prehod.py veljajo naslednji pogoji za vrstice z velikostjo n.

* **hill** pri vsebovanosti v 112-kapi. Uporabimo vse podprofile (45,45,22) ali (40,36,36). Profil ima u≤22 ali pa r≤40 in s≤36. Majhni nivo prve vrste se pri n≥103 ne more zamenjati z drugim, saj je na obeh večjih najmanj 36 točk. Natanko 56 smeri je prve vrste. Vsaka izbrisana točka prispeva v 11 malih nivojih, zato je vsota 22−u po njih enaka 11(112−n).
* **one** pri 103 z eno zunanjo točko. Po PRISILA je s≤41. Dovolimo 12≤u≤23 ali u≥26 z r≤41 in s≤37. V prvi družini je 56 smeri in vsota 22−u je 90. Deset izbrisov prispeva 110, zunanji dodatek odšteje 20. Ne uporabljamo posebnih histogramov vseh 18 razredov.
* **odd** pri oddaljeni 103-kapi. Iz profila zahtevamo s≤41 in ob r≥43 še s≤40. Tu ni dodatnih enačb.
* **any** za druge sloje. Zadošča r≤45.

V vsaki veji za vsako od 364 smeri v slojih dobimo tri vrstice x,y,z s takimi profili. Preverimo vse matrike do skupne spremembe predznaka in neodvisnih premikov prvih dveh vrstic, kakor v MEJA. Za vsako od devetih prečnih premic

    (xᵢ, yᵢ₊ᵣ, zᵢ₋ᵣ)     z i,r iz F₃

mora biti vsota največ 112. Pri vsoti vsaj 104 mora urejena trojica prestati pogoj hill zaradi točke 2. Ta preizkus izvede pravilo rule iz naboj.py. Tri vsote pri istem r tvorijo še en profil celotne kape. Ne sme biti iz že izključene množice. Za ožanje prečnih trojic pri vsoti 103 ne potrebujemo nobenega pogoja.

Za vsako vrstico q velikosti n vzamemo koordinati 364V(q)−n(729−n)/2 in 364H(q)−n(729−n²). Pri hill ali one sledita še opisani enačbi, zapisani kot 364-kratnik lokalne vrednosti minus predpisana vsota. Na koncu dodamo

    1092 ∑ᵢ,ⱼ xᵢyⱼz₋ᵢ₋ⱼ − 363abc.

Vsaka trojica točk iz različnih vrstic ima neničelno vsoto vektorskih koordinat. To izniči 121 normal, zato se tudi zadnji izraz po 364 smereh sešteje v nič. Potrdilo da linearno kombinacijo s celimi utežmi, ki je za vsako dovoljeno matriko strogo negativna. Pri dejanski kapi bi njena vsota morala biti nič.

[Izpis](rezultati/prehod.txt) obsega 26.562.894 preizkusov. Največja leva stran je −439.152. Ne ostane noben kritični profil, torej taka 270-kapa ne obstaja. Vsaka večja bi vsebovala 270-kapo.

V prvem poskusu sem uporabil tudi močnejše pogoje za 103, vključno z dodatkom s #263, in dobil 24.884.213 preizkusov. Končni izračun je ponovljen z zgornjimi šibkejšimi pogoji. Pri zgolj s≤41 brez dopolnila ob r≥43 se ista numerična metoda v štirih vejah ni izšla. To ne dokazuje nujnosti dopolnila.
