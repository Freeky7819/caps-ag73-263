from pathlib import Path
src=Path('opt.cpp').read_text()
src=src.replace('bool have,stop;', '''bool have,stop,cached;
 Mask au,av;
 int missed;
 bool within(Four p,Four c,int* need){
  int extra=missed;
  for(int j=0;j<4;j++)extra+=(c[j]-witness[j]).n()+min(need[j],(p[j]-witness[j]).n());
  return extra<=18;
 }''')
src=src.replace('if(outside<=18)return false;', 'if(outside+missed<=18)return false;')
src=src.replace('have=true;witness=c;', 'have=cached=true;missed=0;au=U1;av=V1;witness=c;')
src=src.replace('for(int y:e){int j=y/81;', 'for(int y:e){int j=y/81;if(j==1)au.set(y%81);if(j==2)av.set(y%81);')
src=src.replace('if(left==0)return inspect(c);', 'if(have&&within(p,c,need))return false;if(left==0)return inspect(c);')
src=src.replace('if(rec(q,c,need,left-1))return true;', 'if(rec(q,c,need,left-1))return true;')
src=src.replace('cut++;u.make(U1);v.make(V1);','cut++;')
src=src.replace('nodes=0;have=false;stop=false;pool=p;', '''nodes=0;have=cached;stop=false;pool=p;
   if(cached){
    missed=(U1-au).n()+(V1-av).n();if(missed>18)have=false;
    else if(within(p,{},k))continue;
   }
   u.make(U1);v.make(V1);''')
src=src.replace('num_threads(11)','num_threads(9)')
Path('cache.cpp').write_text(src)
