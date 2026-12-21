from pathlib import Path
p=Path("Porocilo.md")
s=p.read_text(encoding="utf-8-sig")
r=Path("final3.log").read_text(encoding="utf-8-sig").splitlines()[-1].split()
assert r[1]==r[3]=="2125668" and r[5]=="0" and not Path("final3").stat().st_size
def num(x):return format(int(x),",").replace(",",".")
w=num(r[7]);sec=float(r[-1])
s=s.replace("IZID3","DOKAZANO").replace("REZULTAT3","Vzporedni in nevzporedni primer sta izčrpana ločeno. Pri nobenem ni ostala odprta veja.")
s=s.replace("KONCNI3",f"Polni zagon je obravnaval vseh 2.125.668 vrstic. Med njimi je pri {w} uporabil preverjeno 112-kapo. Pri preostalih {num(2125668-int(r[7]))} je izključil iskano dopolnitev po upoštevanju vzporednega dela. Zabeleženih je {num(r[9])} obiskov v neposredni rekurziji. Izpis final3.log se konča z open 0. Ker pri nobeni legi ni ostala neobdelana veja, je E3 dokazana tudi za sekajoči se hiperravnini.")
s=s.replace("Za vsako 5-kapo v smislu dimenzije prostora", "Za vsako kapo v petih dimenzijah").replace("mogoče ujemajoči se nivoji vedno tako označiti","mogoče ujemajoče se nivoje vedno tako označiti").replace("afinnim","afinim")
s+="""
## 9. Povzetek in časi

Časi so iz dnevnikov na istem računalniku. Gre za pretečene čase programov, ki so uporabljali več niti in so deloma tekli sočasno. Seštevki niso procesorske ure. Izključeni so prevajanje, diagnostični poskusi in ponovitve. Skupni koraki so navedeni posebej. Razvrstitev napenjajočih kap v štirih dimenzijah je trajala 1,60 s. Za izdelavo predstavnika 45-kape je bilo potrebnih 0,22 s.

| Trditev | Izid | Kako preverjeno | Čas računanja |
|---|---|---|---|
| E1 | DOKAZANO | Katalog 40-kap, označeni razrezi in vseh 64 mrež | 710,61 s + 19,33 s + 1.239,84 s |
| E2 | NEODLOČENO | Vzporedni del E3, razvrstitev 43-kap, dve razširitvi na 45 in prvi odsek splošnega izračuna | Poleg skupnih rezultatov 0,77 s + 42,83 s + 9,04 s |
| E3 | DOKAZANO | Vzporedne plasti in vsi pari sekajočih se velikih hiperravnin | 14,79 s + 43,62 s + 121,47 s + ZADNJI s in kratki kontrolni izračuni |
"""
p.write_text(s.replace("ZADNJI",f"{sec:.2f}".replace(".",",")),encoding="utf-8")

