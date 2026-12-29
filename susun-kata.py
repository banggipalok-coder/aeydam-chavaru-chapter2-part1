# susun-kata.py — menyelaraskan naskah.txt ke jeda di suara.wav (tanpa pengenal suara). Keluaran work/words.json
import numpy as np, subprocess, json, re
raw=subprocess.run(['ffmpeg','-v','error','-i','suara.wav','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.int16)/32768.; h=160; n=len(x)//h; DUR=len(x)/16000
e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-6)
on=e>-41
S=[];i=0
while i<n:
    if on[i]:
        j=i
        while j<n and on[j]: j+=1
        S.append([i,j]); i=j
    else: i+=1
M=[S[0]]
for a in S[1:]:
    if a[0]-M[-1][1]<13: M[-1][1]=a[1]
    else: M.append(a)
M=[[a/100,b/100] for a,b in M if b-a>=7]
W=[]; 
for p in open('naskah.txt').read().split('\n'):
    ws=p.split()
    for k,w in enumerate(ws): W.append(dict(w=w,par=k==len(ws)-1))
def suku(w):
    w=re.sub(r'[^a-z]','',w.lower()); v=re.sub(r'(ai|au|oi)(?=$)','a',w); return max(1,len(re.findall('[aiueo]',v)))+.12*len(w)
for w in W: w['s']=suku(w['w']); w['t']=0 if not re.search(r'[.,!?]$',w['w']) else (1 if w['w'][-1]==',' else 2)
N=len(W); K=len(M); cs=np.concatenate([[0],np.cumsum([w['s'] for w in W])]); tot=sum(b-a for a,b in M); rate=tot/cs[-1]
INF=1e9; C=np.full((K+1,N+1),INF); B=np.zeros((K+1,N+1),int); C[0,0]=0
for k in range(K):
    a,b=M[k]; d=b-a; gap=(M[k+1][0]-b) if k+1<K else 2
    for i in range(k,N):
        if C[k,i]>=INF: continue
        for j in range(i+1,min(N,i+26)+1):
            q=(cs[j]-cs[i])*rate; c=((d-q)/(.10+.16*np.sqrt(max(q,.1))))**2*.5
            t=W[j-1]['t']
            c+= {0:3+6*min(gap,1),1:(abs(gap-.38)*2.0),2:max(0,.5-gap)*5}[t]
            if W[j-1]['par']: c+=max(0,.7-gap)*4
            c+=sum({0:0,1:1.0,2:4.5}[W[m]['t']] for m in range(i,j-1))
            if C[k,i]+c<C[k+1,j]: C[k+1,j]=C[k,i]+c; B[k+1,j]=i
j=N; out=[]
for k in range(K,0,-1):
    i=B[k,j]; out.append((k-1,i,j)); j=i
out.reverse(); R=[]
for k,i,j in out:
    a,b=M[k]; q=cs[j]-cs[i]
    for m in range(i,j): R.append(dict(w=W[m]['w'],s=round(a+(cs[m]-cs[i])/q*(b-a),3),e=round(a+(cs[m+1]-cs[i])/q*(b-a),3)))
    g=(M[k+1][0]-b) if k+1<K else DUR-b
    print(f"{a:7.2f}-{b:7.2f} gap {g:4.2f} x{(b-a)/(q*rate):4.2f}  "+' '.join(W[m]['w'] for m in range(i,j)))
# batas kalimat yang dipastikan dari jeda (awal segmen, akhir segmen, kata pertama, jumlah kata)
def paksa(a,b,i,n):
    q=sum(W[m]['s'] for m in range(i,i+n)); c=0
    for m in range(i,i+n): R[m]['s']=round(a+c/q*(b-a),3); c+=W[m]['s']; R[m]['e']=round(a+c/q*(b-a),3)
def cari(fr):
    F=fr.split(); L=[w['w'] for w in W]
    for i in range(N):
        if L[i:i+len(F)]==F: return i,len(F)
    raise SystemExit('tidak ada: '+fr)
for a_,b_,fr in [(9.56,10.33,'makan dulu."'),(11.45,12.39,'Mada menjawab dari kamar.'),(13.28,13.81,'"Iya, Bu,'),(14.12,14.62,'sebentar."'),(36.64,36.83,'"Bu,'),(42.07,43.76,'"Ibu di pasar sampai sore."'),(44.91,47.70,'Tapi di meja dapur ada sepiring nasi dan ikan goreng,'),(52.33,53.23,'"Siapa yang memasak ini?"'),(54.43,54.94,'Besoknya,'),(76.03,78.96,'Padahal tidak ada orang di dapur.'),(101.73,103.41,'Mada memutar rekamannya dengan tangan gemetar.'),(124.11,124.77,'Pesan dari ibu:'),(125.75,126.00,'"Nak,'),(126.81,128.31,'ibu menginap di rumah tante malam ini.'),(138.49,139.27,'Lebih dekat.')]: paksa(a_,b_,*cari(fr))
assert all(R[i]['e']<=R[i+1]['s']+1e-3 for i in range(N-1))
json.dump(R,open('work/words.json','w'),ensure_ascii=False); print(N,K,DUR,C[K,N])
