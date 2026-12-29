const $=id=>document.getElementById(id);
let state,stream,attempt=0,stopped=false,sending=false,again=false,selection='',watchdog,timer,monitor=false;
const client=crypto.randomUUID(),tabs=new BroadcastChannel('penka-board');
const registration=navigator.serviceWorker?.register('/worker.js').catch(()=>null);
const fields=new Map();
for(let row=1;row<=8;row++)for(const c of 'ABCD'){
  const key=c+row, label=document.createElement('label'),input=document.createElement('input');
  label.textContent=key;input.maxLength=256;input.dir='auto';input.id=key;
  input.onfocus=()=>{selection=key;input.dataset.base=state.cells[key]?.[1]||0;presence()};
  input.onblur=()=>{selection='';presence();draw()};
  input.onchange=()=>queue(key,input.value,Number(input.dataset.base));
  input.onkeydown=e=>{if(e.key==='Enter')input.blur()};
  fields.set(key,input);label.append(input);$('grid').append(label);
}
function stop(){
  stopped=true;clearTimeout(timer);clearTimeout(watchdog);stream?.close();
  $('workspace').hidden=true;$('login').hidden=false;$('status').textContent='نیاز به ورود دوباره';
  for(const input of fields.values())input.value='';
  $('issues').replaceChildren();$('result').textContent='';state=null;
}
let render=0;
async function draw(){
  if(!state)return;
  const id=++render, pending=await items(state.scope);
  if(!state||id!==render)return;
  $('stats').textContent='نسخه '+state.seq+' · صف '+pending.length;
  $('who').textContent=state.user+' / '+state.role;
  $('issues').replaceChildren();
  for(const [cell,input] of fields){
    const op=pending.find(x=>x.cell===cell);
    input.parentElement.toggleAttribute('data-pending',!!op);
    input.readOnly=!!op||state.role!=='write';
    if(document.activeElement!==input)input.value=op?.value??state.cells[cell]?.[0]??'';
  }
  for(const issue of pending.filter(x=>x.conflict)){
    const row=document.createElement('aside');
    row.textContent=issue.cell+' · مقدار شما «'+issue.value+'» · سرور «'+(issue.remote??'نامشخص')+'»';
    for(const keep of [false,true]){
      const button=document.createElement('button');
      button.textContent=keep?'ثبت مقدار من':'پذیرش سرور';
      button.disabled=keep&&(state.role!=='write'||!Number.isInteger(issue.rev));
      button.onclick=async()=>{
        button.disabled=true;
        if(keep)await queue(issue.cell,issue.value,issue.rev);
        await store('delete',issue.op);tabs.postMessage(state.scope);draw();
      };
      row.append(button);
    }
    $('issues').append(row);
  }
}
async function queue(cell,value,base){
  if(!state)return;
  const scope=state.scope;
  try{
    await store('put',{scope,cell,value,base,op:crypto.randomUUID(),time:Date.now()});
  }catch(e){$('status').textContent='ذخیرهٔ محلی ناموفق';throw e}
  tabs.postMessage(scope);draw();drain();
}
async function drain(){
  if(!state)return;
  if(sending){again=true;return}
  sending=true;
  const scope=state.scope;
  try{
    if(await flush(scope))tabs.postMessage(scope);
  }catch{
    $('status').textContent='در صف آفلاین';
    try{await (await registration)?.sync?.register('board:'+scope)}catch{}
    clearTimeout(timer);timer=setTimeout(drain,5000);
  }finally{sending=false;draw();if(again){again=false;drain()}}
}
async function presence(){
  if(!state)return;
  try{
    const r=await post('presence',{scope:state.scope,cell:selection,client});
    if(r.status===401)stop();
  }catch{}
}
function connect(){
  if(!state||stopped)return;
  const useSocket=window.WebSocket&&attempt%2===0;
  let active;
  function retry(){
    if(active!==stream||stopped)return;
    clearTimeout(watchdog);stream=null;active?.close();
    $('status').textContent='در حال اتصال مجدد';
    setTimeout(()=>{if(!stream)connect()},Math.min(15000,400*2**Math.min(6,attempt++))+Math.random()*200);
    presence();
  }
  const query='?after='+state.seq;
  try{
    active=stream=useSocket?new WebSocket((location.protocol==='https:'?'wss://':'ws://')+location.host+'/api/ws'+query):new EventSource('/api/events'+query);
  }catch{attempt++;setTimeout(connect,2000);return}
  watchdog=setTimeout(retry,8000);
  let initial=true;
  active.onmessage=event=>{
    if(!state||active!==stream)return;
    clearTimeout(watchdog);attempt=0;
    const msg=JSON.parse(event.data),old=state.role;
    state.role=msg.role;
    $('status').textContent=useSocket?'WebSocket · زنده':'SSE · زنده';
    for(const [seq,cell,value,rev,actor] of msg.events){
      if(seq<=state.seq)continue;
      state.seq=seq;state.cells[cell]=[value,rev];
      if(document.hidden&&actor!==state.user&&window.Notification?.permission==='granted'){
        registration?.then(reg=>reg?.showNotification('Penka',{body:'تغییر تازه‌ای ثبت شده است',tag:'board'})).catch(()=>{});
      }
    }
    $('peers').textContent=msg.peers.map(([name,key])=>name+' '+key).join(' · ');
    for(const [key,input] of fields)input.parentElement.toggleAttribute('data-peer',msg.peers.some(([name,k])=>name!==state.user&&k===key));
    if(initial||old!==state.role){initial=false;drain()}
    draw();if(monitor)metrics();
  };
  active.onerror=retry;
  if(useSocket)active.onclose=e=>{if(active===stream)e.code===1008?stop():retry()};
}
async function start(){
  const r=await fetch('/api/state',{cache:'no-store'});
  if(!r.ok)return stop();
  state=await r.json();stopped=false;
  $('workspace').hidden=false;$('login').hidden=true;$('admin').hidden=state.user!=='owner';
  draw();connect();presence();
}
$('login').onsubmit=async e=>{
  e.preventDefault();
  const r=await post('login',{key:$('code').value});$('code').value='';
  if(r.ok)await start();else $('status').textContent='ورود ناموفق';
};
tabs.onmessage=e=>{if(e.data===state?.scope)draw()};
navigator.serviceWorker?.addEventListener('message',()=>draw());
window.addEventListener('online',()=>{if(!stream)connect();drain()});
setInterval(presence,6000);
$('alerts').onclick=async()=>{$('alerts').textContent=window.Notification?await Notification.requestPermission():'پشتیبانی نمی‌شود'};
$('change').onclick=async()=>{if(!(await post('role',{scope:state.scope,actor:'editor',role:$('role').value})).ok)$('status').textContent='تغییر ناموفق'};
async function metrics(){
  const r=await fetch('/api/metrics');
  if(r.ok&&state&&monitor)$('result').textContent=JSON.stringify(await r.json(),null,2);
}
$('metrics').onclick=()=>{monitor=true;metrics()};
$('history').onclick=async()=>{
  monitor=false;const r=await fetch('/api/history?at='+encodeURIComponent($('at').value));
  if(r.ok&&state)$('result').textContent=JSON.stringify(await r.json(),null,2);
};
start().catch(()=>{$('status').textContent='سرور در دسترس نیست'});
