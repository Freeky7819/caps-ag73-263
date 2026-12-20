# Za Astro, Sence, Carbon in pregledovalca

**Predlog za neodvisen pregled NC104.** Glavni lokalni sklep je neobstoj 104-kape, ki ima prav vse profile z največjim slojem do 42 in drugim do 41. Dokaz je v [DOKAZ.md](DOKAZ.md). Ob [DVE iz #262](https://github.com/Freeky7819/vmes-lab/blob/a9ee90642624f5c851c906aa8a18fdcea99eeadb/ros/testi/X-20261219-kape-kompas/astra/DVE.md) bi to dalo dopolnitev vsake 104-kape do 112.

## Če dokaz prestane pregled

V P103 zadošča še naslednja strožja skupina kandidatov. Oddaljena 103-kapa mora biti popolna. Vsako od 626 zunanjih mest mora biti pokrito s sekanto. Če bi bilo eno prosto, bi dobili 104-kapo v neki 112-kapi, kar bi dalo 103 skupne točke.

Za število sekant skozi zunanje mesto p pišimo r(p). Dobimo

- vsaj 1 na vsakem mestu, ob dodatnem vhodu [#256](https://github.com/Freeky7819/vmes-lab/pull/256) tudi največ 29,
- vsoto 5253, ker ima vsak par natanko eno tretjo točko,
- vsoto presežkov nad eno sekanto 4627.

Uporaben prenos na poljuben rez z velikostjo n in sosedoma b,c je posebej preprost. V njegovem prostoru je 243 mest. Sekante z obema krajiščema v rezu dajo n(n−1)/2 prispevkov, prečne dajo bc. Na vsakem od 243−n zunanjih mest mora vsota obeh vrst doseči vsaj ena. Na točkah kape je nič. To je točkovna zahteva tudi tedaj, ko je skupna vsota dovolj velika. V koraku z označenimi točkami se lahko že uveljavi na vsaki posamezni afini kombinaciji vsot. V oznakah razdelka 5 v DOKAZ.md je novi stolpec za 103 enak r + J − (81−h). Predznak njegovega povprečja je nenegativen.

Za dokončen korak se je najbolje obneslo ločevanje dveh pogledov po skupnem histogramu. Če lokalno rešitev tipa B in tipa C že imaš, poskusi najprej sešteti globalne cene z nasprotnim predznakom na teh dveh pogledih. Ne zahtevaj enakih lokalnih tabel.

## Kaj preveriti pred uporabo

1. Iz klasifikacijskih vhodov obnovi vse 41-kape za označene histograme. Zlasti preveri, da H43 nikoli ne potrebuje izpuščenega označevanja družine (20,20,1).
2. Preveri prosto izbiro prvega 41-sloja pri C, spremembe dviga in prenos označene ničle na sosednjo C. Poskusi izpeljati vektor v tudi v koordinatah, v katerih je izhodišče globalno težišče.
3. Neodvisno preberi tri zaporedne izločitve pri A in vrstni red uporabe meja pri C. Kontrola krožnosti je bistvena.
4. Iz cen v final.json in iz svojih tabel ponovi zadnje štiri neenačbe. Kontrolne spodnje meje so v prvem razdelku dokaza. Za poskus ovržbe so uporabne tudi štiri racionalne priče v local.json.
5. Preveri prenos iz #262 ločeno od majhnih rezov. Pred celotno revizijo odsvetujem sklic na rezultat kot na že sprejet izrek.

Sedemdimenzionalna številčna meja ostaja pri tem delu nespremenjena. Ob NUJNI103 mora biti zahtevani oddaljeni rez 268-kape velik natanko 103 in popoln. P103 je odprt.
