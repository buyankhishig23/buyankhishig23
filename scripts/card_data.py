_D='#e6edf3'
_C='Flutter'
_B='Next.js'
_A='TypeScript'
import json,os,re,sys,urllib.request
from datetime import datetime,timezone
from html import escape
USER=os.environ.get('GH_USER','buyankhishig23')
TOKEN=os.environ.get('GITHUB_TOKEN','')
OUT=sys.argv[1]if len(sys.argv)>1 else'assets/card.svg'
STACK=['Java',_A,_B,'React','Dart',_C,'Git']
BG,CARD,LINE='#0d1117','#11161d','#232a33'
TXT,MUTED,GOLD=_D,'#7d8590','#d6a82c'
GREENS=['#161b22','#0e4429','#006d32','#26a641','#39d353']
COLORS={'Java':'#b07219',_A:'#3178c6',_B:_D,'React':'#61dafb','Dart':'#00b4ab',_C:'#02569b','Git':'#f05032'}
def get(url,body=None):
	A=body;B={'User-Agent':'profile-card'}
	if A:B['Authorization']=f"bearer {TOKEN}"
	C=urllib.request.Request(url,data=json.dumps(A).encode()if A else None,headers=B)
	with urllib.request.urlopen(C,timeout=30)as D:return D.read().decode()
def fetch():
	H='totalCount';G='followers';I='query($u:String!){user(login:$u){createdAt followers{totalCount} repositories(ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false){totalCount}}}';B=json.loads(get('https://api.github.com/graphql',{'query':I,'variables':{'u':USER}}))['data']['user'];D=get(f"https://github.com/users/{USER}/contributions");A={}
	for C in re.finditer('<tool-tip[^>]*for="contribution-day-component-(\\d+)-(\\d+)"[^>]*>([^<]*)<',D):E=re.match('\\s*(\\d+) contribution',C.group(3));A[int(C.group(1)),int(C.group(2))]=int(E.group(1))if E else 0
	J=max(A for(B,A)in A)+1 if A else 0;K=[[A.get((C,B),-1)for C in range(7)]for B in range(J)];F=re.search('([\\d,]+)\\s+contributions?\\s+in the last year',D);L=datetime.fromisoformat(B['createdAt'].replace('Z','+00:00'));return{'repos':B['repositories'][H],'contrib':int(F.group(1).replace(',',''))if F else sum(max(0,A)for A in A.values()),G:B[G][H],'years':max(1,(datetime.now(timezone.utc)-L).days//365),'weeks':K}
