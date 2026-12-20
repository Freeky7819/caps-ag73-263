"""Vsi koraki od znanih izrekov v dimenzijah 4–6. Samo standardna knjižnica."""
import sys
from pathlib import Path
from time import monotonic

def main():
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('procesi',type=int,nargs='?',default=1)
    parser.add_argument('--razsiritev',action='store_true',
                        help='tudi pregledi do 22 izbrisov, P102, P103 in štetje izjem')
    parser.add_argument('--odboji',action='store_true',
                        help='tudi 17-rez, fazni test in dvojno zasedene premice')
    args=parser.parse_args()
    w=args.procesi
    def run(title,f,*a):
        print('\n'+title,flush=True)
        start=monotonic()
        result=f(*a)
        print('Trajanje v sekundah',round(monotonic()-start,1),flush=True)
        return result

    import overi,stars,face,devet,meja
    run('Dva velika reza in konstrukcija',overi.verify,w)
    run('Dve 45-kapi',stars.verify,w)
    run('Skupni 20-rez',face.verify)
    run('Krajša pot do 273',meja.verify,w,True,False)
    run('Skupni 19-rez',devet.verify)
    run('Ponovitev 272',meja.verify,w,False,True)
    import spomin,prag43
    h3=run('Skupni 18-rez in tri implikacije H3',spomin.verify,w)
    upper=run('Izključitev 272',meja.verify,w)
    meja.check(h3 and upper==271)
    print('Ob izrekih v dimenzijah 4–6 je a(7) <=',upper,flush=True)
    import blizu,kontrole,histogrami,presek,burnside,tocke
    run('Velik presek in afini razredi',blizu.verify)
    run('Prag preseka 84',presek.verify,w)
    run('Rezi pri 104 in 105',prag43.verify)
    import dopolni,zid
    minimum=run('Histogrami in dopolnitev od 105',dopolni.verify)
    meja.check(minimum==105)
    upper=run('Izključitev 271',zid.verify,w)
    meja.check(upper==270)
    print('Ob izrekih in prilogi iz DOPOLNITEV.md je a(7) <=',upper,flush=True)
    run('Štetje afinih razredov',burnside.verify)
    run('Koordinate predstavnikov',tocke.verify)
    run('Podpisi razredov',histogrami.verify)
    run('Negativne in neposredne kontrole',kontrole.negative)
    run('Večkratnosti',kontrole.fourier)
    run('Mali grafi',kontrole.small_graphs)
    run('Pokritja',kontrole.coverings)
    if args.razsiritev:
        import dalje,razmik,sto_dve,prisila,sto_tri,naboj,vzporedna
        run('Kontrole nadaljevanja',kontrole.continuation)
        run('Izbrisi od 11 do 22',dalje.verify,w)
        run('Osnovni pogoj za 267',razmik.verify)
        run('Močnejši pogoj P102',sto_dve.verify)
        run('Štetje oddaljenih podkap',prisila.verify)
        run('Nujnost oddaljenega 103-reza pri 269',sto_tri.verify)
        k=run('Štetje smeri pri 269',naboj.verify,w)
        run('Razcep pri 270',vzporedna.verify,k)
    if args.odboji:
        import odboji,kontrole_odboji
        run('Zrcala in povratki',odboji.verify,w)
        run('Dodatne kontrole odbojev',kontrole_odboji.verify)
    print('Vsi izbrani pregledi so uspeli.',flush=True)

if __name__=='__main__':main()
