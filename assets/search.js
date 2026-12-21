/* Site search. Reads the index beside the page (search/index.json, one per language) and matches in the browser.
   Nothing typed here leaves the page. */
(function(){
'use strict';
var box=document.querySelector('.search');if(!box)return;
var input=document.getElementById('q'),list=document.getElementById('search-results'),status=document.getElementById('search-status');
var root=box.getAttribute('data-root')||'',T=JSON.parse(box.getAttribute('data-text')||'{}'),docs=null,MAX=40,timer;
var AR=/[\u0600-\u06FF]/;

/* One character, folded for matching: case, Latin accents, Arabic vowel marks and letter variants. */
function fold(c){
  var d=c.normalize('NFKD').replace(/[\u0300-\u036f\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640]/g,'').toLowerCase();
  if(d==='\u0649')return '\u064a';            /* ى → ي */
  if(d==='\u0629')return '\u0647';            /* ة → ه */
  if(d==='\u0671')return '\u0627';            /* ٱ → ا */
  if(d==='\u0621')return '';                  /* ء */
  return /[\p{L}\p{N}]/u.test(d)?d:(d?' ':'');
}
function norm(s){var o='';for(var i=0;i<s.length;i++)o+=fold(s[i]);return o.replace(/\s+/g,' ').trim()}
/* Folded text with, for each folded character, its position in the original. */
function normMap(s){var o='',m=[];for(var i=0;i<s.length;i++){var f=fold(s[i]);for(var j=0;j<f.length;j++){o+=f[j];m.push(i)}}return{text:o,map:m}}
/* Arabic words are matched without the article and the one-letter particles joined to it;
   English words without a plural ending, so "vulnerability" also finds "vulnerabilities". */
function stem(tok){if(!AR.test(tok)){var e=tok.length>4?tok.replace(/(ies|y|es|s)$/,''):tok;return e.length>=4?e:tok}var s=tok.replace(/^[\u0648\u0641]?[\u0628\u0643\u0644]?\u0627\u0644/,'').replace(/^[\u0648\u0641]?\u0644\u0644/,'');return s.length>=2?s:tok}
function find(text,tok,from){            /* Arabic: anywhere in a word. Other scripts: at the start of a word. */
  if(AR.test(tok))return text.indexOf(tok,from||0);
  var i=(from||0)-1;
  while((i=text.indexOf(tok,i+1))>-1){if(i===0||text[i-1]===' ')return i}
  return -1;
}
function prepare(d){d.nt=norm(d.t);d.ns=norm((d.s||'')+' '+(d.m||''));d.nx=norm(d.x||'');return d}
function score(d,toks){
  var total=0;
  for(var i=0;i<toks.length;i++){
    var k=toks[i],s=0,p=find(d.nt,k);
    if(p>-1)s+=p===0?14:10;
    if(find(d.ns,k)>-1)s+=4;
    p=find(d.nx,k);
    if(p>-1){s+=1;var n=0;while(p>-1&&n<5){n++;p=find(d.nx,k,p+k.length)}s+=n*.3}
    if(!s)return 0;
    total+=s;
  }
  return total;
}
function el(tag,cls,text){var e=document.createElement(tag);if(cls)e.className=cls;if(text!=null)e.textContent=text;return e}
/* A passage around the first match, with the matched words marked. */
function snippet(src,toks){
  if(!src)return null;
  var nm=normMap(src),hits=[];
  toks.forEach(function(k){var p=find(nm.text,k),n=0;while(p>-1&&n<8){hits.push([nm.map[p],nm.map[p+k.length-1]+1]);n++;p=find(nm.text,k,p+k.length)}});
  if(!hits.length)return null;
  hits.sort(function(a,b){return a[0]-b[0]});
  var start=Math.max(0,hits[0][0]-70),end=Math.min(src.length,start+230);
  while(start>0&&/\S/.test(src[start-1]))start--;
  while(end<src.length&&/\S/.test(src[end]))end++;
  var p=el('p','search__snip'),at=start;p.dir='auto';
  if(start>0)p.appendChild(document.createTextNode('… '));
  hits.forEach(function(h){
    var a=h[0],b=h[1];
    while(a>0&&/[\p{L}\p{N}\p{M}]/u.test(src[a-1]))a--;      /* mark the whole word */
    while(b<src.length&&/[\p{L}\p{N}\p{M}]/u.test(src[b]))b++;
    if(a<at||b>end)return;
    p.appendChild(document.createTextNode(src.slice(at,a)));
    p.appendChild(el('mark',null,src.slice(a,b)));at=b;
  });
  p.appendChild(document.createTextNode(src.slice(at,end)+(end<src.length?' …':'')));
  return p;
}
function render(q){
  list.textContent='';
  var toks=norm(q).split(' ').filter(function(k){return k.length>1||/\d/.test(k)}).map(stem);
  if(!docs||!toks.length){status.textContent='';return}
  var found=[];
  docs.forEach(function(d){var s=score(d,toks);if(s)found.push([s,d])});
  found.sort(function(a,b){return b[0]-a[0]});
  if(!found.length){status.textContent=T.q_none+' «'+q.trim()+'»';return}
  status.textContent=found.length===1?T.q_one:found.length>MAX?T.q_capped.replace('{n}',MAX).replace('{total}',found.length):T.q_many.replace('{n}',found.length);
  found.slice(0,MAX).forEach(function(f){
    var d=f[1],li=el('li','entry'),a=el('a'),meta=[d.k];
    a.href=d.e?d.u:root+d.u;a.dir='auto';if(d.l)a.lang=d.l;
    if(d.e){a.target='_blank';a.rel='noopener'}
    a.appendChild(el('b',null,d.t));li.appendChild(a);
    var sn=snippet(d.x,toks)||snippet(d.s,toks);
    if(!sn&&d.s){sn=el('p','search__snip',d.s);sn.dir='auto'}
    if(sn)li.appendChild(sn);
    if(d.m)meta.push(d.m);
    if(d.l&&T.q_other)meta.push(T.q_other);
    li.appendChild(el('p','label',meta.join(' · ')));
    list.appendChild(li);
  });
}
function run(){render(input.value)}
input.addEventListener('input',function(){clearTimeout(timer);timer=setTimeout(run,120)});
input.form.addEventListener('submit',function(e){e.preventDefault();run()});
status.textContent=T.q_loading;
fetch('index.json').then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(data){
  docs=data.map(prepare);status.textContent='';
  var q=new URLSearchParams(location.search).get('q');
  if(q){input.value=q}
  if(input.value)run();
}).catch(function(){status.textContent=T.q_failed});
})();
