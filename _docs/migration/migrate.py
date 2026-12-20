import json,subprocess,os,re,html,sys,urllib.parse,datetime
from html.parser import HTMLParser
R=os.path.expanduser('~/mnt/MyWebsite/malenezi-platform/')
M=json.load(open(R+'data/manifest.json'))
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
HOLD={'82','85','N1'}
BLOCK={'p','h1','h2','h3','h4','h5','li','blockquote','pre','figcaption'}
class Conv(HTMLParser):
    def __init__(s,hmap):
        super().__init__(convert_charrefs=True); s.out=[]; s.buf=None; s.stack=[]; s.lists=[]; s.skip=0; s.imgs=[]; s.links=0; s.hmap=hmap; s.kind=None; s.quote=0; s.pre=0
    def emph(s,tag,a):
        c=(dict(a).get('class') or '')
        if tag in('strong','b') or (tag=='span' and ('font-[700]' in c or 'font-bold' in c)): return '**'
        if tag in('em','i') or (tag=='span' and 'italic' in c): return '*'
        return ''
    def handle_starttag(s,tag,a):
        d=dict(a)
        if tag in('script','style','figcaption','button','svg','iframe'): s.skip+=1; return
        if s.skip: return
        if tag=='img':
            src=d.get('src') or d.get('data-delayed-url') or ''
            if 'medium.com/_/stat' not in src and src: s.imgs.append(src)
            return
        if tag in('ul','ol'): s.flush(); s.lists.append([tag,0]); return
        if tag=='blockquote': s.flush(); s.quote+=1; s.start('p'); return
        if tag=='pre': s.flush(); s.pre+=1; s.start('pre'); return
        if tag=='hr': s.flush(); s.out.append('---'); return
        if tag=='br':
            if s.buf is not None: s.buf.append('\n' if s.pre else '  \n')
            return
        if tag in BLOCK:
            if tag=='p' and (s.kind in('li',) or s.quote) and s.buf is not None: return
            s.flush(); s.start(tag); return
        if s.buf is None: s.start('p')
        if tag=='a':
            h=d.get('href') or ''
            if 'linkedin.com/redir/redirect' in h:
                q=urllib.parse.parse_qs(urllib.parse.urlparse(h).query); h=q.get('url',[h])[0]
            h=re.sub(r'\?source=[^)\s]*$','',h)
            s.stack.append(('a',h,len(s.buf))); return
        m=s.emph(tag,a)
        s.stack.append((tag,m,len(s.buf)))
    def start(s,tag):
        s.kind=tag; s.buf=[]; s.stack=[]
        if tag=='li' and s.lists: s.lists[-1][1]+=1
    def handle_endtag(s,tag):
        if tag in('script','style','figcaption','button','svg','iframe'): s.skip=max(0,s.skip-1); return
        if s.skip: return
        if tag in('ul','ol'):
            s.flush()
            if s.lists: s.lists.pop()
            return
        if tag=='blockquote': s.flush(); s.quote=max(0,s.quote-1); return
        if tag=='pre': s.flush(); s.pre=max(0,s.pre-1); return
        if tag in BLOCK:
            if tag=='p' and (s.kind=='li' or s.quote): return
            s.flush(); return
        if s.buf is None: return
        for j in range(len(s.stack)-1,-1,-1):
            if s.stack[j][0]==tag:
                t,m,pos=s.stack.pop(j)
                inner=''.join(s.buf[pos:]); del s.buf[pos:]
                core=inner.strip()
                lead=inner[:len(inner)-len(inner.lstrip())]; trail=inner[len(inner.rstrip()):]
                if not core: s.buf.append(inner)
                elif t=='a':
                    if m and not m.startswith('#') and not m.startswith('javascript'):
                        s.links+=1; s.buf.append('%s[%s](%s)%s'%(lead,core,m,trail))
                    else: s.buf.append(inner)
                elif m and not s.pre and s.kind not in('h1','h2','h3','h4','h5'): s.buf.append('%s%s%s%s%s'%(lead,m,core,m,trail))
                else: s.buf.append(inner)
                break
    def handle_data(s,data):
        if s.skip: return
        if s.buf is None:
            if not data.strip(): return
            s.start('p')
        if s.pre: s.buf.append(data); return
        t=re.sub(r'\s+',' ',data).replace('\\','\\\\').replace('*','\\*').replace('<','&lt;').replace('>','&gt;')
        s.buf.append(t)
    def flush(s):
        if s.buf is None: return
        k=s.kind; raw=''.join(s.buf); s.buf=None
        if k=='pre':
            if raw.strip(): s.out.append('```\n'+raw.strip('\n')+'\n```')
            return
        t=re.sub(r'[ \t]+',' ',raw).strip()
        t=re.sub(r'\*\*\s*\*\*','',t)
        if not t: return
        if k in s.hmap: t=s.hmap[k]+' '+t.replace('**','')
        elif k=='li' and s.lists:
            tag,n=s.lists[-1]; ind='    '*(len(s.lists)-1)
            t=ind+('%d. '%n if tag=='ol' else '- ')+t
            if s.out and s.out[-1].startswith(('LI:')): pass
            s.out.append('LI:'+t); return
        else:
            if re.match(r'^(#|\d+[.)]\s|[-+]\s)',t): t='\\'+t
        if s.quote: t='> '+t
        s.out.append(t)
    def result(s):
        s.flush(); res=[]; prev=False
        for b in s.out:
            li=b.startswith('LI:')
            if li: b=b[3:]
            res.append(('\n' if (li and prev) else '\n\n')+b); prev=li
        return ''.join(res).strip()+'\n'
def iso(d): return datetime.datetime.strptime(d,'%B %d, %Y').strftime('%Y-%m-%d')
feed=open('raw/feed.xml',encoding='utf-8').read() if os.path.exists('raw/feed.xml') else ''
feeditems={}
for it in feed.split('<item>')[1:]:
    l=re.search(r'<link>(.*?)</link>',it).group(1).split('?')[0]
    c=re.search(r'<content:encoded><!\[CDATA\[(.*?)\]\]></content:encoded>',it,re.S)
    if c: feeditems[l.rsplit('-',1)[-1]]=c.group(1)
extra=json.load(open('raw/medium_extra.json')) if os.path.exists('raw/medium_extra.json') else {}
rep=[]
for i in M['items']:
    if not i['migration_status'].startswith('Wave 1'): continue
    if i['id'] in HOLD: rep.append((i['id'],'HELD',i['title'][:50])); continue
    body=None
    if i['original_host']=='LinkedIn':
        f='raw/%s.html'%i['id']
        if not os.path.exists(f) or os.path.getsize(f)<50000:
            subprocess.run(['curl','-sL','-m','40','-A',UA,'-H','Accept-Language: en,ar','-o',f,i['original_url']])
        s=open(f,encoding='utf-8').read()
        a=s.find('data-test-id="article-content-blocks"')
        if a<0: rep.append((i['id'],'NO CONTENT',i['title'][:50])); continue
        b=min([x for x in (s.find('social-actions',a),s.find('x-social-details',a),s.find('More articles by',a),s.find('<footer',a)) if x>0] or [len(s)]); b=s.rfind('<',a,b)
        body=s[s.find('>',a)+1:b]; hmap={'h1':'##','h2':'##','h3':'###','h4':'####','h5':'####'}
    else:
        key=i['original_url'].split('?')[0].rsplit('-',1)[-1]
        body=feeditems.get(key) or extra.get(i['id']); hmap={'h1':'##','h2':'##','h3':'##','h4':'###','h5':'####'}
        if not body: rep.append((i['id'],'NOT FETCHED (Medium)',i['title'][:50])); continue
    c=Conv(hmap); c.feed(body); md=c.result()
    md=re.sub(r'\n\n[^\n]*was originally published in[^\n]*\n?$','\n',md)
    paras=[p for p in md.split('\n\n') if p and not p.startswith(('#','>','-','```','LI'))]
    first=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',paras[0]).replace('**','').replace('*','') if paras else ''
    blocks=md.split('\n\n')
    if paras and len(first)<=300 and blocks and blocks[0]==paras[0]:
        summ=first; md='\n\n'.join(blocks[1:]); moved='lead moved to standfirst'
    else:
        import re as _re
        sent=_re.split(r'(?<=[.!?؟])\s+',first)
        summ=sent[0] if len(sent[0])<=300 else first[:240].rsplit(' ',1)[0]+'…'; moved='standfirst repeats first sentence'
    head=['---','title: '+i['title'],'slug: '+i['slug'],'language: '+i['language'],'type: '+i['type'].lower(),'theme: '+(i['theme'] or ''),
          'collection: '+(i['collection'] or ''),'evidence: practitioner-analysis','first_published: '+iso(i['first_published']),
          'original_venue: '+i['original_host'],'original_url: '+i['original_url'],'updated: ','counterpart_slug: ','research: []','merged_from: []','summary: '+summ.replace('\n',' '),'---','']
    p=R+'_content/%s/%s.md'%(i['language'],i['slug'])
    open(p,'w',encoding='utf-8').write('\n'.join(head)+'\n'+md)
    rep.append((i['id'],i['language'],i['slug'],'words',len(md.split()),'h',md.count('\n## ')+md.count('\n### '),'links',c.links,'imgs omitted',len(c.imgs),iso(i['first_published']),moved))
    json.dump(c.imgs,open('raw/%s.imgs.json'%i['id'],'w'))
for r in rep: print(r)
