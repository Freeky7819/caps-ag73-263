from t100f import *
for r,s in [(100,100),(101,99)]:
 for k in (['DD','TD','TT'] if r==s else ['DD','TD','DT','TT']):
  run7(r,s,k,112, r+s-112)



