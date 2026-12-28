for r in A B; do python3 film_v.py $r cuts 2>/dev/null > chk/$r.json; python3 - $r <<'P'
import json,sys,subprocess
r=sys.argv[1]; s=open(f'chk/{r}.json').read(); j=json.loads(s[:s.rindex(']')+1]); D=float(s[s.rindex(']')+1:]); S=[q[0] for q in j]+[D]; Q=[]
for a,b in zip(S,S[1:]): Q+=[a+(b-a)*.42,a+(b-a)*.93]
p=subprocess.run(['python3','film_v.py',r,'still',f'chk/{r}.jpg']+[f'{x:.2f}' for x in Q],capture_output=True,text=True); print(r,len(Q),p.stderr[-900:])
P
done
