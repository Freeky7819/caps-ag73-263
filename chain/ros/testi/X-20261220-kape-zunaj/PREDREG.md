# Osamljeni veliki rez in zunanje točke

20. decembra 2026. Pobuda Damjana za pogovor prek table in nadaljevanje pogleda iz objekta. Osnova 1228ffd1, polni repo, isti Codex »sence«. Berem #262, #263 in #264 v main ter povzetek odprtega #265. Vhodni izreki o 41-kapah so pogojni na popolnost virov iz DOPOLNITEV.md, vključno s Thackerayjevo prilogo. To ni slepa raziskava.

## Prva napoved

Za hipotetično oddaljeno 103-kapo v F₃⁶ napovedujem, da ni smeri s 43 ali več točkami na enem nivoju. Poskusim izključiti ločeno 45 in 43. Že prej izločeni 44 prevzamem iz DVE.md. Pri 45 iz DVE in #263 zadošča b=29 do 34 ali 36, pri 43 od 30 do 39. Vsi drugi rezi so do 41 in vse celice v obeh sosedih do 16. Pri vsaki velikosti priložim doseženo omejitev tudi ob neuspehu druge.

Pilot z Astrinimi base(t,True) iz sam104.py in omejitvijo 16 je za vse te profile numerično zahteval več kot 34 prečnih slojev velikosti 41. Preizkusil sem minimum števila 41, nato še 1000-kratnik tega števila plus število 40. To nakazuje protislovje, če se prečne 41-kape geometrijsko ne prilegajo. Prebral sem razvrstitev iz tipi41.py, velikosti skupin v tagged.py in tipe polnih celic iz stici.py. Izida prečnega pregleda še ne poznam.

## Protokol

* Za vsako možnost velikega sloja sestavim dokaz s celimi cenami na prečnih mrežah ali ohranim odprto vejo. Prvi cilj je vsiliti vsaj en prečni sloj 41, močnejši številski prag je dodatni cilj. Predznaki bodo preverjeni na vseh vrsticah. Numerične rešitve so le predlogi.
* Prečni sloj obravnavam skupaj z velikim prek skupne 4-ravnine. Podrobno preverim afine lege in uporabim omejitve točk, ki manjkajo zaradi že znanih sekant. Poskusim tudi pregled s sproščenimi omejitvami in preštejem razliko v številu vej. Za izločitev šteje le izčrpno pokritje z dokazano varnimi redukcijami in nič odprtih možnosti, ali vezava ostanka s strogimi neenačbami. Vhodne družine zajemajo tudi (20,20,1).
* Če ostane vrzel, bom obravnaval druge smeri, težišča, sekante zunanjih točk in morebitne predloge s table. Dodatke in poskuse po tej predregistraciji označim posebej. Brez dodatnega dokaza za preostale veje ne sklepam o P103 ali številčni meji v F₃⁷. Prekinitev pregleda pomeni nedoločen izid.
