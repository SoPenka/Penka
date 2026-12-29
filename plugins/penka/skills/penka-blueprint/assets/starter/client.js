const error = document.getElementById('error');
let session;
async function request(url, options = {}) {
  const response = await fetch(url, options);
  const data = await response.json();
  if(response.status===401){stopLive();session=null;document.querySelector("#records").replaceChildren();document.querySelector("#main").hidden=true;document.querySelector("#login").hidden=false;}
  if (!response.ok) throw new Error(data.error || 'Request failed');
  return data;
}
function showError(problem) { error.textContent = problem.message; }
async function refresh() {
  const watched=session, seq=++revision;
  const rows = await request('/api/records');
  if(!watched||watched!==session||seq!==revision)return;
  watched.records=new Set(rows.map(row=>row.id));
  const list = document.getElementById('records');
  list.replaceChildren(...rows.map(row => {
    const item = document.createElement('li');
    const text = document.createElement('span');
    text.textContent = session.fields.map(key => row[key]).join(' · ');
    const edit = document.createElement('button');
    edit.type = 'button';
    edit.textContent = 'Edit';
    edit.addEventListener('click', () => {
      const form = document.getElementById('recordForm');
      for (const field of session.fields) form.elements[field].value = row[field];
      form.dataset.editId = row.id;
      form.querySelector('button').textContent = 'Update';
      form.elements[session.fields[0]].focus();
    });
    const remove = document.createElement('button');
    remove.type = 'button';
    remove.textContent = 'Delete';
    remove.addEventListener('click', async () => {
      if (!confirm('Delete this record?')) return;
      try {
        await request('/api/records/'+row.id, {method:'DELETE',headers:{'X-CSRF-Token':session.csrf}});
        await refresh();
      } catch (problem) { showError(problem); }
    });
    const action = document.createElement('button');
    action.textContent = session.action;
    const field = session.sequence?.[0];
    if (field && row[field] === session.sequence[1].at(-1)) action.disabled = true;
    action.onclick = async () => {
      let value = field ? row[field] : prompt(session.action);
      if (value === null) return;
      if (session.kind === 'store') value = Number(value);
      action.disabled = true;
      try {
        await request('/api/action', {method:'POST', headers:{'Content-Type':'application/json','X-CSRF-Token':session.csrf},
          body:JSON.stringify({id:row.id,value})});
        error.textContent = '';
        await refresh();
      } catch (problem) { showError(problem); action.disabled = false; }
    };
    const history = document.createElement('details');
    const label = document.createElement('summary');
    label.textContent = 'Recent activity ('+row.history.length+')';
    history.append(label);
    for (const event of row.history) {
      const line = document.createElement('p');
      line.textContent = Object.entries(event).map(([k,v])=>k+' '+v).join(' · ');
      history.append(line);
    }
    item.append(text); if(session.account.admin)item.append(action,edit,remove,history); activity(item,row);
    return item;
  }));
}
async function start() {
  stopLive();session=null; cart.length=0;
  document.querySelector('#devices').replaceChildren();document.querySelector('#change').reset();
  try {
    session = await request('/api/session');
    document.getElementById('login').hidden = true;
    document.getElementById('main').hidden = false;
    document.getElementById('label').textContent = session.kind.toUpperCase();
    const form = document.getElementById('recordForm');
    delete form.dataset.editId;
    form.replaceChildren(...session.fields.map(field => {
      const label = document.createElement('label');
      label.textContent = field;
      const staged = session.sequence?.[0] === field;
      const input = document.createElement(staged ? 'select':'input');
      if (staged) for (const step of session.sequence[1]) input.add(new Option(step,step));
      if (field === 'email') input.type = 'email';
      if (['stock','price'].includes(field)) { input.pattern = '[0-9]{1,9}'; input.inputMode = 'numeric'; }
      if (field === 'price') label.textContent = 'Unit price (minor units)';
      input.name = field;
      input.required = true;
      input.maxLength = 500;
      label.append(input);
      return label;
    }));
    const button = document.createElement('button');
    button.textContent = 'Add';
    form.append(button);
    form.hidden=!session.account.admin; await toolbar(); listen();
    await refresh();
  } catch { document.getElementById('login').hidden = false; document.getElementById('main').hidden = true; }
}
document.getElementById('loginForm').addEventListener('submit', async event => {
  event.preventDefault();
  try {
    await request('/api/login', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(Object.fromEntries(new FormData(event.currentTarget)))});
    document.getElementById("loginForm").reset(); error.textContent = ''; await start();
  } catch (problem) { showError(problem); }
});
document.getElementById('recordForm').addEventListener('submit', async event => {
  event.preventDefault();
  try {
    const form = event.currentTarget;
    const editing = form.dataset.editId;
    await request('/api/records'+(editing ? '/'+editing : ''), {method:editing ? 'PUT' : 'POST', headers:{'Content-Type':'application/json','X-CSRF-Token':session.csrf}, body:JSON.stringify(Object.fromEntries(new FormData(form)))});
    form.reset(); delete form.dataset.editId; form.querySelector('button').textContent='Add'; error.textContent = ''; await refresh();
  } catch (problem) { showError(problem); }
});
document.getElementById('logout').addEventListener('click', async () => {
  try { await request('/api/logout', {method:'POST', headers:{'Content-Type':'application/json','X-CSRF-Token':session.csrf}, body:'{}'}); await start(); }
  catch (problem) { showError(problem); }
});

const cart = [];
let receipt, revision=0, stopLive=()=>{};
function listen(){
  const watched=session, status=document.createElement('small');
  const log=document.createElement('details'), summary=document.createElement('summary');
  summary.textContent='Replies since sign-in';
  log.append(summary);
  if(watched.kind==='chat')document.querySelector('#records').before(log);
  document.querySelector('#label').after(status);
  let stream,retry,watchdog,attempt=0,stopped=false,busy=false,pending=false;
  const valid=()=>!stopped && watched===session;
  function clean(){
    clearTimeout(watchdog);clearTimeout(retry);
    if(stream){stream.onmessage=stream.onerror=stream.onclose=null;stream.close();stream=null}
  }
  stopLive=()=>{stopped=true;clean();status.remove();log.remove()};
  function reconnect(){
    clean();
    if(valid())refresh().catch(e=>{if(valid())showError(e)});
    if(!valid())return;
    status.textContent=' · Reconnecting';
    retry=setTimeout(connect,Math.min(15000,400*2**Math.min(attempt++,6))+Math.random()*350);
  }
  async function sync(){
    pending=true;
    if(busy)return;
    busy=true;
    try{
      while(valid() && pending){
        pending=false;
        let more=watched.kind==='chat';
        while(valid() && more){
          const data=await request('/api/replies?after='+watched.cursor);
          if(!valid())return;
          for(const event of data.events){
            const entry=document.createElement('p');
            entry.dataset.record=event.record;
            entry.textContent=event.at+' · '+event.actor+' · '+event.reply;
            log.append(entry);
            if(log.childElementCount>101)log.children[1].remove();
            watched.cursor=event.seq;
          }
          more=data.more;
        }
        if(valid()){
          await refresh();
          if(valid() && watched.kind==='admin')await members();
          if(valid())for(const entry of log.querySelectorAll('p')){
            if(!watched.records?.has(entry.dataset.record))entry.remove();
          }
        }
      }
    }catch(e){if(valid()){showError(e);reconnect()}}
    finally{busy=false}
  }
  function connect(){
    if(!valid())return;
    const ws=watched.live && window.WebSocket && attempt%2===0;
    try{
      stream=ws?new WebSocket('ws://'+location.hostname+':'+watched.live):new EventSource('/api/events');
      watchdog=setTimeout(reconnect,8000);
      stream.onmessage=()=>{
        clearTimeout(watchdog);attempt=0;
        status.textContent=ws?' · Live / WebSocket':' · Live / SSE';
        sync();
      };
      stream.onerror=reconnect;
      if(ws)stream.onclose=reconnect;
    }catch{reconnect()}
  }
  connect();
}
async function sendTeam(body) {
  const result = await request('/api/team',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':session.csrf},body:JSON.stringify(body)});
  error.textContent = result.total != null ? 'Simulated payment · '+result.total : 'Saved';
  return result;
}
function control(label,run) {
  const b=document.createElement('button');
  b.type='button'; b.textContent=label;
  b.onclick=async()=>{b.disabled=true;try{await run()}catch(e){showError(e)}finally{b.disabled=false}};
  return b;
}
function activity(item,row) {
  const label={store:'Add to cart',crm:'Schedule follow-up',ats:'Book interview',chat:'Send message',lms:session.account.admin?'Set quiz':'Answer quiz'}[session.kind];
  if(label)item.append(control(label,async()=>{
    if(session.kind==='store'){
      const qty=Number(prompt('Units','1'));
      if(!Number.isSafeInteger(qty)||qty<1||qty>Number(row.stock))throw Error('Check quantity');
      cart.push({id:row.id,qty,price:Number(row.price)});
      receipt=crypto.randomUUID();
      await toolbar();
      return;
    }
    const value=prompt(({crm:'YYYY-MM-DD|Note',ats:'YYYY-MM-DD|Interview details',lms:session.account.admin?'Question|Answer':'Your answer'})[session.kind]||label);
    if(value){
      const command={id:row.id,value};
      const current=session;
      if(current.kind==='chat')command.request=crypto.randomUUID();
      try{await sendTeam(command)}
      catch(e){
        if(!command.request || !(e instanceof TypeError) || current!==session)throw e;
        await sendTeam(command);
      }
      if(current===session)await refresh();
    }
  }));
  for (const event of row.activity){
    const line=document.createElement('p');
    line.textContent=Object.entries(event).map(([k,v])=>k+' '+v).join(' · ');
    item.append(line);
  }
}
async function toolbar(){
  const bar=document.querySelector('#bar');
  bar.replaceChildren();
  if(session.kind==='store'){
    bar.append('Cart · '+cart.length+' lines · '+cart.reduce((s,x)=>s+x.price*x.qty,0),
      control('Clear',async()=>{cart.length=0;await toolbar()}),
      control('Simulate payment',async()=>{
        if(!cart.length)return;
        await sendTeam({cart,request:receipt});
        cart.length=0; await toolbar(); await refresh();
      }));
  }
  if(session.kind==='admin'){
    const form=document.createElement('form');
    const name=document.createElement('input'),pass=document.createElement('input');
    name.placeholder='Member username';pass.type='password';pass.autocomplete='new-password';pass.placeholder='Password · minimum 12 characters';
    name.required=pass.required=true;
    const add=document.createElement('button');add.textContent='Create member';
    form.append(name,pass,add);
    form.onsubmit=async e=>{e.preventDefault();try{await sendTeam({name:name.value,password:pass.value});await toolbar()}catch(e){showError(e)}};
    bar.append(form);
    const list=document.createElement('div');list.id='members';bar.append(list);
    await members();
  }
}

let memberRevision=0;
async function members(){
  const rev=++memberRevision,watched=session,list=document.querySelector('#members');
  const rows=await request('/api/members');
  if(rev!==memberRevision || watched!==session || !list)return;
  list.replaceChildren(...rows.map(m=>control((m.enabled?'Disable ':'Enable ')+m.name,async()=>{
    await sendTeam({name:m.name,enabled:!m.enabled});await members()
  })));
}
async function securityPost(endpoint,body={}) {
  return request('/api/'+endpoint,{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':session.csrf},body:JSON.stringify(body)});
}
async function devices(){
  const rows=await request('/api/devices');
  document.querySelector('#devices').replaceChildren(...rows.map(row=>control(
    'Revoke '+row.scope+' · '+new Date(row.seen*1000).toLocaleString()+(row.current?' (current)':''),
    async()=>{await securityPost('revoke',{device:row.device});if(row.current)location.reload();else await devices()})));
}
async function passkey(){
  if(!window.PublicKeyCredential?.parseCreationOptionsFromJSON)throw Error('Use a browser supporting WebAuthn JSON');
  const data=await securityPost('passkey/start');
  const result=data.register
    ?await navigator.credentials.create({publicKey:PublicKeyCredential.parseCreationOptionsFromJSON(data.options)})
    :await navigator.credentials.get({publicKey:PublicKeyCredential.parseRequestOptionsFromJSON(data.options)});
  await securityPost('passkey/finish',{credential:result.toJSON()});
  await start();
  error.textContent='Verified for five minutes';
}
document.querySelector('#security').append(
  control('Sessions',devices),control('Register / verify passkey',passkey),
  control('Rotate session',async()=>{await securityPost('rotate');location.reload()}),
  control('Sign out everywhere',async()=>{await securityPost('logout-all');location.reload()}));
document.querySelector('#change').onsubmit=async e=>{
  e.preventDefault();
  const form=e.currentTarget;
  try{await securityPost('password',Object.fromEntries(new FormData(form)));location.reload()}
  catch(err){showError(err)}finally{form.reset()}
};
start();
