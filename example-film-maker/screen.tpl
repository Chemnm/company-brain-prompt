<!doctype html><html lang=en><meta charset=utf-8><meta name="viewport" content="width=device-width,initial-scale=1"><title>Edit Suite • Independent filmmaker</title>
<style>
*{box-sizing:border-box}body{margin:auto;background:#101011;color:#faf9f6;font:16px Arial,sans-serif;max-width:1550px;padding:0 5vw 5vw;--hot:#ff592b}header,footer,.tools,nav{display:flex;align-items:center;gap:10px;flex-wrap:wrap}header,footer{justify-content:space-between;padding:24px 0;font:12px monospace;letter-spacing:1px}strong{font:bold 17px Arial;letter-spacing:-.6px}strong:before{content:"◢ ◢";letter-spacing:-3px;color:var(--hot);margin-right:12px}button,input,textarea{font:inherit;color:inherit;background:#232324;border:1px solid #39393a;border-radius:5px;padding:13px;min-width:0}input{flex:1}button{cursor:pointer}button:hover,a:hover{color:var(--hot)}#ask,button.active{background:var(--hot);color:#101011;font-weight:bold;border-color:transparent}nav{padding:20px 0;gap:4px}nav button{background:none;border:none;font-size:14px;padding:10px}main{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}article{padding:clamp(20px,2.6vw,44px);background:#1c1c1e;border-top:1px solid #414142;overflow-wrap:anywhere}small{color:var(--hot);font: bold 12px monospace;letter-spacing:1.5px;text-transform:uppercase}h2{font-size:clamp(30px,3.6vw,60px);letter-spacing:-.05em;margin:18px 0 10px;line-height:1}p{color:#ddd;line-height:1.45;max-width:62ch}a{font:12px monospace;color:#bababc;display:inline-block;margin:6px 13px 0 0;text-underline-offset:4px}.hero{grid-column:1/-1;background:linear-gradient(115deg,#29292b,#151516);border-top:3px solid var(--hot)}.hero h2{font-size:clamp(50px,10vw,160px);font-weight:1000;text-transform:uppercase;letter-spacing:-.075em}.hero p{font-size:clamp(18px,1.65vw,26px)}.hero:after{display:block;content:"";height:13px;margin-top:26px;background:linear-gradient(90deg,var(--hot) 4px,transparent 4px),repeating-linear-gradient(90deg,#999 0 1px,transparent 1px 2%)}textarea{width:100%;height:200px}#msg{margin:10px 0;color:#eee}footer{color:#aaa}@media(max-width:720px){main{grid-template-columns:1fr}header{font-size:10px}nav button{font-size:12px;padding:8px}.hero h2{font-size:13vw}}
</style>
<header><strong>EDIT SUITE</strong>30 DEC 2026 &nbsp; / &nbsp; OFFLINE</header>
<div class=tools><input id=q type=search aria-label="Search or ask" placeholder="Search or ask a question…"><button id=ask>Ask ↗</button></div>
<div id=msg role=status></div><textarea hidden aria-label="Question and supporting notes"></textarea>
<nav></nav><main></main><footer>INDEPENDENT FILMMAKER <span>EUR · EXCLUDING VAT · VERIFY TAX BASIS BEFORE BILLING</span></footer>
<script>
const data=DATA_HERE;
const el=s=>document.querySelector(s),q=el('#q'),box=el('textarea'),msg=el('#msg');
let section='Today';
const all=Object.entries(data).flatMap(([s,rows])=>rows.map(r=>[s,...r]));
function add(parent,tag,value){let x=document.createElement(tag);x.textContent=value;parent.append(x);return x}
for(let s in data)add(el('nav'),'button',s).onclick=()=>{section=s;q.value='';draw()}
function results(){
let terms=q.value.toLowerCase().match(/[\p{L}\d]+/gu)||[];
terms=terms.filter(t=>!('what who the for how with and about should when does did from have are our was that'.split(' ').includes(t))&& (t.length>1||terms.length===1))
return all.map(r=>[r,terms.reduce((n,t)=>n+(r[1].toLowerCase().includes(t)?4:JSON.stringify(r).toLowerCase().includes(t)?1:0),0)]).filter(x=>x[1]).sort((a,b)=>b[1]-a[1]).map(x=>x[0])}
function draw(){
box.hidden=true;msg.textContent='';let m=el('main');m.replaceChildren();
let search=q.value.trim(),rows=search?results():all.filter(r=>r[0]===section);
for(let b of el('nav').children)b.className=!search&&b.textContent===section?'active':'';
if(!rows.length)msg.textContent='No matching notes. Try a name or project.';
rows.forEach(([s,title,body,refs],i)=>{
let a=add(m,'article','');if(!i&&!search)a.className='hero';
add(a,'small',!i&&!search&&s==='Today'?'01 / Today   •   Contract deadline':String(i+1).padStart(2,'0')+' / '+s);
add(a,'h2',title);add(a,'p',body);
for(let [label,url] of refs){let link=add(a,'a','↗ '+label);link.href=url;link.target='_blank';link.rel='noopener'}
})}
q.oninput=draw;
el('#ask').onclick=async()=>{
if(!q.value.trim()){msg.textContent='Type a question above, then choose Ask to copy it with matching notes.';q.focus();return}
let rows=results().slice(0,6);if(!rows.length)return;
box.value=q.value+'\nAnswer using only these notes as evidence. Cite sources, flag uncertainty and use euros excluding VAT.\n'+rows.map(([s,t,b,r])=>s+' / '+t+' — '+b+' ['+r.map(x=>x[0]+'.md').join(', ')+']').join('\n');
box.hidden=false;box.select();let ok=false;
try{await navigator.clipboard.writeText(box.value);ok=true}catch{try{ok=document.execCommand('copy')}catch{}}
msg.textContent=ok?'Copied with matching notes. Review below before pasting into your AI.':'Copy the selected text and paste into your AI.'}
draw()
</script></html>
