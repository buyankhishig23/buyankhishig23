_E='#d6a82c'
_D='#e6edf3'
_C='Flutter'
_B='Next.js'
_A='TypeScript'
import json,math,os,sys,urllib.request
from datetime import datetime,timezone
from html import escape
USER=os.environ.get('GH_USER','buyankhishig23')
TOKEN=os.environ.get('GITHUB_TOKEN','')
OUT=sys.argv[1]if len(sys.argv)>1 else'assets/hub.svg'
STACK=['Java',_A,_B,'React','Dart',_C,'Git']
BG,CARD,LINE='#0d1117','#11161d','#232a33'
TXT,MUTED,GOLD=_D,'#7d8590',_E
GREENS=['#161b22','#0e4429','#006d32','#26a641','#39d353']
LANG_COLORS={'Java':'#b07219',_A:'#3178c6','JavaScript':'#f1e05a','Dart':'#00b4ab','CSS':'#663399','HTML':'#e34c26','Python':'#3572A5','Kotlin':'#A97BFF',_B:_D,'React':'#61dafb',_C:'#02569b','Git':'#f05032','Shell':'#89e051','SCSS':'#c6538c'}
FALLBACK=[_E,'#8b949e','#58a6ff','#bc8cff','#3fb950']
def gh(url,body=None):
	A=urllib.request.Request(url,data=json.dumps(body).encode()if body else None,headers={'Authorization':f"bearer {TOKEN}",'User-Agent':'hub-card'})
	with urllib.request.urlopen(A,timeout=30)as B:return json.load(B)
def fetch():
	K='totalCount';J='weeks';I='followers';H='name';G='node';F='nodes';D='repositories';L='query($u:String!){user(login:$u){createdAt followers{totalCount}\n      repositories(ownerAffiliations:OWNER,privacy:PUBLIC,first:100,isFork:false){totalCount\n        nodes{stargazerCount languages(first:10){edges{size node{name}}}}}\n      contributionsCollection{contributionCalendar{totalContributions\n        weeks{contributionDays{contributionCount}}}}}}';A=gh('https://api.github.com/graphql',{'query':L,'variables':{'u':USER}})['data']['user'];B={}
	for M in A[D][F]:
		for C in M['languages']['edges']:B[C[G][H]]=B.get(C[G][H],0)+C['size']
	E=A['contributionsCollection']['contributionCalendar'];N=datetime.fromisoformat(A['createdAt'].replace('Z','+00:00'));return{'repos':A[D][K],'stars':sum(A['stargazerCount']for A in A[D][F]),I:A[I][K],'years':max(1,(datetime.now(timezone.utc)-N).days//365),'total':E['totalContributions'],J:[[A['contributionCount']for A in A['contributionDays']]for A in E[J]],'langs':B}
def fmt(n):return f"{n/1000:.1f}k"if n>=1000 else str(n)
