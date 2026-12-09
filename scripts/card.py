from card_data import*
from card_data import escape
def render(d):
	A='contrib';W,P=1200,24;H=P+96+20+200+20+110+P;o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',f'<style>text{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}}.l{{font-size:12px;fill:{MUTED};letter-spacing:1px}}.v{{font-size:30px;font-weight:700;fill:{TXT}}}.h{{font-size:17px;font-weight:600;fill:{TXT}}}.s{{font-size:13px;fill:{MUTED}}}</style>',f'<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>']
	def card(x,y,w,h):o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{CARD}" stroke="{LINE}"/>')
	tiles=[('PUBLIC REPOS',d['repos']),('CONTRIBUTIONS',d[A]),('FOLLOWERS',d['followers']),('YEARS ON GITHUB',d['years'])];tw=(W-2*P-48)/4
	for(i,(lab,val))in enumerate(tiles):x=P+i*(tw+16);card(x,P,tw,96);o.append(f'<text x="{x+tw/2}" y="{P+52}" text-anchor="middle" class="v">{val}</text>');o.append(f'<text x="{x+tw/2}" y="{P+78}" text-anchor="middle" class="l">{lab}</text>')
	y0=P+116;card(P,y0,W-2*P,200);o.append(f'<text x="{P+20}" y="{y0+32}" class="h">Contributions</text>');o.append(f'<text x="{W-P-20}" y="{y0+32}" text-anchor="end" class="s">in the last year</text>');o.append(f'<text x="{W-P-128}" y="{y0+32}" text-anchor="end" font-size="15" font-weight="700" fill="{TXT}">{d[A]}</text>');weeks=d['weeks'][-53:];mx=max([c for w in weeks for c in w]+[1]);cell,gap=15,5;gx=P+(W-2*P-len(weeks)*(cell+gap))/2
	for(wi,w)in enumerate(weeks):
		for(di,c)in enumerate(w):
			if c<0:continue
			lvl=0 if c==0 else min(4,1+int(3*c/mx));o.append(f'<rect x="{gx+wi*(cell+gap):.1f}" y="{y0+50+di*(cell+gap)}" width="{cell}" height="{cell}" rx="3" fill="{GREENS[lvl]}"/>')
	y1=y0+220;card(P,y1,W-2*P,110);o.append(f'<text x="{P+20}" y="{y1+32}" class="h">Tech Stack</text>');cx,cy=P+20,y1+56
	for t in STACK:cw=30+8.4*len(t);col=COLORS.get(t,GOLD);o.append(f'<rect x="{cx}" y="{cy}" width="{cw:.0f}" height="32" rx="16" fill="{BG}" stroke="{LINE}"/>');o.append(f'<circle cx="{cx+16}" cy="{cy+16}" r="4.5" fill="{col}"/>');o.append(f'<text x="{cx+27}" y="{cy+21}" font-size="14" fill="{TXT}">{escape(t)}</text>');cx+=cw+12
	o.append('</svg>');return'\n'.join(o)
if __name__=='__main__':data=json.load(open(os.environ['MOCK']))if os.environ.get('MOCK')else fetch();os.makedirs(os.path.dirname(OUT)or'.',exist_ok=True);open(OUT,'w').write(render(data));print('wrote',OUT,{k:v for(k,v)in data.items()if k!='weeks'})
